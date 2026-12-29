from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "skills" / "code-review" / "scripts" / "review_gate.py"


class ReviewGateTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.repo = self.root / "repo"
        self.state_dir = self.root / "state"
        self.repo.mkdir()
        self._git("init", "-b", "main")
        self._git("config", "user.email", "test@example.com")
        self._git("config", "user.name", "Test User")
        (self.repo / "src").mkdir()
        (self.repo / "src" / "app.py").write_text("def greet():\n    return 'hi'\n", encoding="utf-8")
        self._git("add", ".")
        self._git("commit", "-m", "init")

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def _git(self, *args: str) -> str:
        proc = subprocess.run(["git", *args], cwd=self.repo, capture_output=True, text=True, check=True)
        return proc.stdout

    def _run(self, *args: str, stdin_text: str | None = None) -> subprocess.CompletedProcess[str]:
        env = {**os.environ, "CODE_REVIEW_STATE_DIR": str(self.state_dir)}
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            cwd=self.repo,
            env=env,
            input=stdin_text,
            capture_output=True,
            text=True,
        )

    def test_pin_rejects_empty_diff_and_invalid_base(self) -> None:
        empty = self._run("pin", "--base", "main")
        self.assertNotEqual(empty.returncode, 0)
        self.assertIn("Empty diff", empty.stderr)

        bad = self._run("pin", "--base", "does-not-exist")
        self.assertNotEqual(bad.returncode, 0)

    def test_tree_hash_survives_commit_and_breaks_on_post_review_edit(self) -> None:
        (self.repo / "src" / "app.py").write_text("def greet():\n    return 'hello'\n", encoding="utf-8")
        (self.repo / "src" / "extra.py").write_text("VALUE = 1\n", encoding="utf-8")

        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        self.assertTrue(manifest["mechanical_triggers_clear"])
        self.assertNotIn("fast_path_eligible", manifest)
        self.assertNotIn("inline_review_gate", manifest)
        self.assertEqual(manifest["required_axes"], ["standards", "spec"])

        review_md = (
            "### standards\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "- **Findings:** none\n\n"
            "### spec\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "- **Findings:** none\n"
        )
        verified = self._run("verify", "--input", "-", stdin_text=review_md)
        self.assertEqual(verified.returncode, 0, verified.stdout + verified.stderr)

        # Committing the exact reviewed tree (including previously untracked file) keeps tree_hash valid
        self._git("add", ".")
        self._git("commit", "-m", "reviewed change")
        verified_after_commit = self._run("verify", "--input", "-", stdin_text=review_md)
        self.assertEqual(verified_after_commit.returncode, 0, verified_after_commit.stdout + verified_after_commit.stderr)

        # Editing 1 byte after review invalidates tree_hash
        (self.repo / "src" / "extra.py").write_text("VALUE = 2\n", encoding="utf-8")
        stale = self._run("verify", "--input", "-", stdin_text=review_md)
        self.assertEqual(stale.returncode, 1)
        self.assertIn("Tree changed since pin", "\n".join(json.loads(stale.stdout)["errors"]))

    def test_risk_triggers_and_repo_overrides(self) -> None:
        (self.repo / "src" / "auth").mkdir()
        (self.repo / "src" / "auth" / "login.py").write_text("import threading\nLOCK = threading.Lock()\n", encoding="utf-8")
        (self.repo / "docs").mkdir()
        (self.repo / "docs" / "notes.md").write_text("Mentioning Mutex and eval() in docs only.\n", encoding="utf-8")

        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        rules = {item["rule"] for item in manifest["triggered_rules"]}
        self.assertIn("security_path", rules)
        self.assertIn("concurrency_pattern", rules)
        self.assertNotIn("dangerous_exec_pattern", rules)  # doc-only .md must not trigger diff pattern
        self.assertFalse(manifest["mechanical_triggers_clear"])
        self.assertEqual(manifest["required_axes"], ["standards", "spec", "adversarial"])

        # Repo override ignores security_path and concurrency_pattern, adds custom billing rule
        (self.repo / "docs" / "agents").mkdir(parents=True)
        (self.repo / "docs" / "agents" / "review-rules.json").write_text(
            json.dumps(
                {
                    "ignore_rules": ["security_path", "concurrency_pattern"],
                    "add_path_rules": [{"id": "billing_rule", "pattern": r"billing\.py$"}],
                }
            ),
            encoding="utf-8",
        )
        (self.repo / "src" / "billing.py").write_text("CHARGE = 10\n", encoding="utf-8")
        pinned2 = self._run("pin", "--base", "main")
        manifest2 = json.loads(pinned2.stdout)
        rules2 = {item["rule"] for item in manifest2["triggered_rules"]}
        self.assertEqual(rules2, {"billing_rule"})

    def test_persisted_format_path_and_diff_triggers(self) -> None:
        # Tracked diff mentioning a .jsonl store triggers persisted_format_pattern; docs do not
        (self.repo / "src" / "app.py").write_text(
            "def greet():\n    return 'deliveries.jsonl'\n",
            encoding="utf-8",
        )
        (self.repo / "docs").mkdir(exist_ok=True)
        (self.repo / "docs" / "ops.md").write_text(
            "Backups copy deliveries.jsonl and sqlite3.connect examples.\n",
            encoding="utf-8",
        )
        (self.repo / "docs" / "checkpoint.md").write_text("Checkpoint notes.\n", encoding="utf-8")
        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        self.assertFalse(manifest["mechanical_triggers_clear"])
        self.assertIn("adversarial", manifest["required_axes"])
        self.assertEqual(
            manifest["triggered_rules"],
            [{"rule": "persisted_format_pattern", "kind": "diff", "match": "src/app.py"}],
        )

        # Persisted file extension and single-file persistence module trigger persisted_schema_path
        (self.repo / "data").mkdir()
        (self.repo / "data" / "deliveries.jsonl").write_text('{"id": 1}\n', encoding="utf-8")
        (self.repo / "src" / "persistence.py").write_text("VERSION = 1\n", encoding="utf-8")
        pinned2 = self._run("pin", "--base", "main")
        self.assertEqual(pinned2.returncode, 0, pinned2.stderr)
        manifest2 = json.loads(pinned2.stdout)
        rules2 = {(item["rule"], item["match"]) for item in manifest2["triggered_rules"]}
        self.assertIn(("persisted_schema_path", "data/deliveries.jsonl"), rules2)
        self.assertIn(("persisted_schema_path", "src/persistence.py"), rules2)
        self.assertNotIn(("persisted_schema_path", "docs/checkpoint.md"), rules2)

    def test_layer0_checks_run_cache_and_fail(self) -> None:
        counter = self.root / "counter.txt"
        cmd = f"{sys.executable} -c \"from pathlib import Path; p=Path('{counter}'); p.write_text(str(int(p.read_text())+1 if p.exists() else 1))\""
        (self.repo / "src" / "app.py").write_text("def greet():\n    return 'v2'\n", encoding="utf-8")

        p1 = self._run("pin", "--base", "main", "--check", cmd)
        self.assertEqual(p1.returncode, 0, p1.stderr)
        m1 = json.loads(p1.stdout)
        self.assertEqual(m1["layer0_status"], "pass")
        self.assertFalse(m1["layer0_checks"][0]["cached"])
        self.assertEqual(counter.read_text(), "1")

        # Same tree_hash reuses cached check without re-executing
        p2 = self._run("pin", "--base", "main", "--check", cmd)
        m2 = json.loads(p2.stdout)
        self.assertTrue(m2["layer0_checks"][0]["cached"])
        self.assertEqual(counter.read_text(), "1")

        # Failing Layer 0 check exits 2
        fail = self._run("pin", "--base", "main", "--check", f"{sys.executable} -c 'import sys; sys.exit(1)'")
        self.assertEqual(fail.returncode, 2)
        self.assertEqual(json.loads(fail.stdout)["layer0_status"], "fail")

    def test_verify_enforces_downgrade_blockers_anchors_and_ac_matrix(self) -> None:
        (self.repo / "src" / "auth").mkdir()
        (self.repo / "src" / "auth" / "token.py").write_text("def check(exp, now):\n    return exp > now\n", encoding="utf-8")
        (self.repo / "tests").mkdir()
        (self.repo / "tests" / "test_token.py").write_text("def test_expired():\n    assert True\n", encoding="utf-8")
        spec_file = self.root / "spec.md"
        spec_file.write_text("- AC-1: Reject expired tokens\n- AC-2: Accept valid tokens\n", encoding="utf-8")

        self.assertEqual(self._run("pin", "--base", "main").returncode, 0)

        # 1. Fails when adversarial skipped without citing test, testing missing, AC-2 missing, bad line anchor, and blocking finding
        bad_review = (
            "### standards\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "- **Findings:**\n"
            "  - [hard] `src/auth/token.py:99` -> Fake out-of-range line | **Evidence:** test | **Action:** fix\n\n"
            "### spec\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "| AC-1 | verified | `src/auth/token.py:2` |\n"
            "- **Findings:** none\n\n"
            "### adversarial\n"
            "- **Coverage:** skipped\n"
            "- **Limits:** Looks fine to me.\n"
            "- **Findings:** none\n"
        )
        res_bad = self._run("verify", "--input", "-", "--spec", str(spec_file), stdin_text=bad_review)
        self.assertEqual(res_bad.returncode, 1)
        errs = "\n".join(json.loads(res_bad.stdout)["errors"])
        self.assertIn("Missing required axis section: testing", errs)
        self.assertIn("blocking finding", errs)
        self.assertIn("out of range", errs)
        self.assertIn("AC-2", errs)
        self.assertIn("passing test/check", errs)

        # 2. Passes when all ACs anchored, testing complete, zero blockers, and adversarial skip cites real passing test
        good_review = (
            "### standards\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "- **Findings:** none\n\n"
            "### spec\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "| AC-1 | verified | `src/auth/token.py:2` | `tests/test_token.py:1` |\n"
            "| AC-2 | verified | `src/auth/token.py:2` | `tests/test_token.py:2` |\n"
            "- **Findings:** none\n\n"
            "### testing\n"
            "- **Coverage:** complete\n"
            "- **Limits:** none\n"
            "- **Findings:** none\n\n"
            "### adversarial\n"
            "- **Coverage:** skipped\n"
            "- **Limits:** Covered by passing `tests/test_token.py:1` exercising expired token path.\n"
            "- **Findings:** none\n"
        )
        res_good = self._run("verify", "--input", "-", "--spec", str(spec_file), stdin_text=good_review)
        self.assertEqual(res_good.returncode, 0, res_good.stdout)

    def test_design_mode_and_fix_diff(self) -> None:
        doc = self.repo / "design.md"
        doc.write_text("# Design\nInitial draft\n", encoding="utf-8")
        p_design = self._run("pin", "--mode", "design", "--target", "design.md")
        self.assertEqual(p_design.returncode, 0, p_design.stderr)
        design_manifest = json.loads(p_design.stdout)
        self.assertEqual(design_manifest["mode"], "design")
        self.assertNotIn("inline_review_gate", design_manifest)

        # Test fix-diff on uncommitted edits (both previously changed and newly touched file)
        (self.repo / "src" / "app.py").write_text("def greet():\n    return 'v1'\n", encoding="utf-8")
        self.assertEqual(self._run("pin", "--base", "main").returncode, 0)

        (self.repo / "src" / "app.py").write_text("def greet():\n    return 'v1-fixed'\n", encoding="utf-8")
        (self.repo / "src" / "new_fix.py").write_text("FIXED = True\n", encoding="utf-8")
        fdiff = self._run("fix-diff")
        self.assertEqual(fdiff.returncode, 0, fdiff.stderr)
        self.assertIn("-    return 'v1'", fdiff.stdout)
        self.assertIn("+    return 'v1-fixed'", fdiff.stdout)
        self.assertIn("+FIXED = True", fdiff.stdout)

    def test_waiver_and_closing_pass(self) -> None:
        (self.repo / "src" / "auth").mkdir()
        (self.repo / "src" / "auth" / "guard.py").write_text("ALLOW = True\n", encoding="utf-8")
        self.assertEqual(self._run("pin", "--base", "main").returncode, 0)

        # User waiver allows skipping mechanically triggered adversarial axis
        waived_review = (
            "### standards\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### spec\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### adversarial\n- **Coverage:** skipped\n- **Limits:** User waived for prototype.\n- **Findings:** none\n"
        )
        res = self._run("verify", "--input", "-", "--waiver", "adversarial:user approved prototype", stdin_text=waived_review)
        self.assertEqual(res.returncode, 0, res.stdout)

        # Fix edit invalidates pinned tree_hash until re-pinned for closing pass
        (self.repo / "src" / "auth" / "guard.py").write_text("ALLOW = False\n", encoding="utf-8")
        closing_md = (
            "### standards\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### rule-proposals\n"
            "- `ruff` (`S603`) in `pyproject.toml` -> flag untrusted subprocess shell execution\n"
        )
        stale_close = self._run("verify", "--input", "-", "--closing-pass", stdin_text=closing_md)
        self.assertEqual(stale_close.returncode, 1)
        self.assertIn("Tree changed since pin", "\n".join(json.loads(stale_close.stdout)["errors"]))

        self.assertEqual(self._run("pin", "--base", "main").returncode, 0)
        res_close = self._run("verify", "--input", "-", "--closing-pass", stdin_text=closing_md)
        self.assertEqual(res_close.returncode, 0, res_close.stdout)

    def test_testing_axis_required_only_when_test_files_change(self) -> None:
        # Doc file inside tests/ does not trigger testing axis
        (self.repo / "tests").mkdir()
        (self.repo / "tests" / "README.md").write_text("# Test notes\n", encoding="utf-8")
        pinned_doc = self._run("pin", "--base", "main")
        self.assertEqual(pinned_doc.returncode, 0, pinned_doc.stderr)
        m_doc = json.loads(pinned_doc.stdout)
        self.assertEqual(m_doc["changed_test_files"], [])
        self.assertEqual(m_doc["changed_doc_files"], ["tests/README.md"])
        self.assertEqual(m_doc["required_axes"], ["standards", "spec"])
        self.assertTrue(m_doc["mechanical_triggers_clear"])

        # Adding a test file requires testing axis while preserving mechanical_triggers_clear when no risk triggers fired
        (self.repo / "tests" / "app-check.ts").write_text("assert(true)\n", encoding="utf-8")
        pinned_test = self._run("pin", "--base", "main")
        self.assertEqual(pinned_test.returncode, 0, pinned_test.stderr)
        m_test = json.loads(pinned_test.stdout)
        self.assertEqual(m_test["changed_test_files"], ["tests/app-check.ts"])
        self.assertEqual(m_test["required_axes"], ["standards", "spec", "testing"])
        self.assertTrue(m_test["mechanical_triggers_clear"])

        # Skipping testing without waiver fails
        skipped_md = (
            "### standards\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### spec\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### testing\n- **Coverage:** skipped\n- **Limits:** Too busy.\n- **Findings:** none\n"
        )
        res_skip = self._run("verify", "--input", "-", stdin_text=skipped_md)
        self.assertEqual(res_skip.returncode, 1)
        self.assertIn("Axis `testing` cannot be skipped", "\n".join(json.loads(res_skip.stdout)["errors"]))

        # [hard] finding in testing blocks; [smell] passes
        hard_md = (
            "### standards\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### spec\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### testing\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:**\n"
            "  - [hard] `tests/app-check.ts:1` -> Assertion-free tautology | **Evidence:** asserts literal true | **Action:** assert greet()\n"
        )
        res_hard = self._run("verify", "--input", "-", stdin_text=hard_md)
        self.assertEqual(res_hard.returncode, 1)
        self.assertIn("Unresolved blocking finding in `testing`", "\n".join(json.loads(res_hard.stdout)["errors"]))

        smell_md = (
            "### standards\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### spec\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:** none\n\n"
            "### testing\n- **Coverage:** complete\n- **Limits:** none\n- **Findings:**\n"
            "  - [smell] `tests/app-check.ts:1` -> Duplicate fixture | **Evidence:** overlaps existing suite\n"
        )
        res_smell = self._run("verify", "--input", "-", stdin_text=smell_md)
        self.assertEqual(res_smell.returncode, 0, res_smell.stdout)

    def test_changed_doc_files_and_layer0_checks(self) -> None:
        (self.repo / "docs" / "agents").mkdir(parents=True)
        (self.repo / "docs" / "agents" / "delivery.md").write_text(
            "# Delivery policy\n\n- Default mode: direct.\n- Remote CI: none.\n",
            encoding="utf-8",
        )
        (self.repo / "docs" / "agents" / "review-rules.json").write_text(
            json.dumps({"checks": [f"{sys.executable} -c 'print(1)'"], "ignore_paths": ["docs/ignored.md"]}),
            encoding="utf-8",
        )
        (self.repo / "docs" / "guide.markdown").write_text("# Guide\n", encoding="utf-8")
        (self.repo / "docs" / "ignored.md").write_text("# Ignored\n", encoding="utf-8")
        (self.repo / "docs" / "notes.txt").write_text("plain text\n", encoding="utf-8")
        (self.repo / "docs" / "readme.rst").write_text("rest text\n", encoding="utf-8")

        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        self.assertEqual(
            manifest["changed_doc_files"],
            ["docs/agents/delivery.md", "docs/guide.markdown"],
        )
        self.assertTrue(manifest["mechanical_triggers_clear"])
        self.assertEqual(manifest["required_axes"], ["standards", "spec"])
        self.assertEqual(manifest["layer0_status"], "pass")

    def test_refined_triggers_and_test_file_exclusion(self) -> None:
        # Commit an initial test file so tracked diff edits to test files are exercised too
        (self.repo / "tests" / "auth").mkdir(parents=True)
        (self.repo / "tests" / "auth" / "tracked-check.ts").write_text("export const ok = true\n", encoding="utf-8")
        self._git("add", "tests/auth/tracked-check.ts")
        self._git("commit", "-m", "add tracked test")

        # Tracked + untracked test files, lockfiles, and method .exec()/.eval() calls must not fire risk triggers
        (self.repo / "tests" / "auth" / "tracked-check.ts").write_text(
            "import { DatabaseSync } from 'node:sqlite'\n"
            "export const db = new DatabaseSync('tracked.sqlite')\n",
            encoding="utf-8",
        )
        (self.repo / "tests" / "auth" / "recovery-check.ts").write_text(
            "import { DatabaseSync } from 'node:sqlite'\n"
            "const db = new DatabaseSync('state.sqlite')\n"
            "const lock = new SharedArrayBuffer(4)\n"
            "eval('1')\n",
            encoding="utf-8",
        )
        (self.repo / "package-lock.json").write_text('{"lockfileVersion": 3}\n', encoding="utf-8")
        (self.repo / "src" / "regex.ts").write_text(
            "export const cut = (text: string) => /foo/.exec(text)\n"
            "export const other = (obj: { eval: (s: string) => unknown }) => obj.eval('x')\n",
            encoding="utf-8",
        )

        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        self.assertEqual(manifest["triggered_rules"], [])
        self.assertTrue(manifest["mechanical_triggers_clear"])
        self.assertEqual(
            manifest["changed_test_files"],
            ["tests/auth/recovery-check.ts", "tests/auth/tracked-check.ts"],
        )
        self.assertEqual(manifest["required_axes"], ["standards", "spec", "testing"])

        # Production code using node:sqlite/DatabaseSync, better-sqlite3, worker_threads/SharedArrayBuffer, or exec/eval triggers
        (self.repo / "src" / "store.ts").write_text(
            "import { DatabaseSync } from 'node:sqlite'\n"
            "export const open = (p: string) => new DatabaseSync(p)\n",
            encoding="utf-8",
        )
        (self.repo / "src" / "legacy-db.ts").write_text(
            "import Database from 'better-sqlite3'\nexport const d = Database\n",
            encoding="utf-8",
        )
        (self.repo / "src" / "worker.ts").write_text(
            "import { Worker } from 'node:worker_threads'\n"
            "export const buf = new SharedArrayBuffer(16)\n"
            "export const w = Worker\n",
            encoding="utf-8",
        )
        (self.repo / "src" / "runner.py").write_text(
            "def run(code):\n    exec('print(1)')\n",
            encoding="utf-8",
        )
        (self.repo / "src" / "shell.ts").write_text(
            "import * as child_process from 'node:child_process'\n"
            "export const sh = (cmd: string) => child_process.exec(cmd)\n",
            encoding="utf-8",
        )

        pinned2 = self._run("pin", "--base", "main")
        self.assertEqual(pinned2.returncode, 0, pinned2.stderr)
        manifest2 = json.loads(pinned2.stdout)
        rules2 = {(item["rule"], item["match"]) for item in manifest2["triggered_rules"]}
        self.assertEqual(
            rules2,
            {
                ("persisted_format_pattern", "src/store.ts"),
                ("persisted_format_pattern", "src/legacy-db.ts"),
                ("concurrency_pattern", "src/worker.ts"),
                ("dangerous_exec_pattern", "src/runner.py"),
                ("dangerous_exec_pattern", "src/shell.ts"),
            },
        )
        self.assertFalse(manifest2["mechanical_triggers_clear"])
        self.assertEqual(manifest2["required_axes"], ["standards", "spec", "testing", "adversarial"])

    def test_critical_paths_glob_matching_without_forcing_adversarial(self) -> None:
        (self.repo / "docs" / "agents").mkdir(parents=True)
        (self.repo / "docs" / "agents" / "review-rules.json").write_text(
            json.dumps(
                {
                    "critical_paths": [
                        "main.go",
                        ".config.json",
                        "internal/live/**",
                        "**/budget.py",
                        "src/*.ts",
                    ],
                    "ignore_paths": ["internal/live/ignored.go"],
                }
            ),
            encoding="utf-8",
        )
        (self.repo / "main.go").write_text("package main\n", encoding="utf-8")
        (self.repo / ".config.json").write_text("{}\n", encoding="utf-8")
        (self.repo / "internal" / "live" / "sub").mkdir(parents=True)
        (self.repo / "internal" / "live" / "run.go").write_text("package live\n", encoding="utf-8")
        (self.repo / "internal" / "live" / "sub" / "frame.go").write_text("package sub\n", encoding="utf-8")
        (self.repo / "internal" / "live" / "ignored.go").write_text("package live\n", encoding="utf-8")
        (self.repo / "internal" / "live2").mkdir(parents=True)
        (self.repo / "internal" / "live2" / "other.go").write_text("package live2\n", encoding="utf-8")
        (self.repo / "scripts").mkdir(parents=True)
        (self.repo / "scripts" / "budget.py").write_text("LIMIT = 10\n", encoding="utf-8")
        (self.repo / "src" / "entry.ts").write_text("export const x = 1\n", encoding="utf-8")
        (self.repo / "src" / "nested").mkdir(parents=True)
        (self.repo / "src" / "nested" / "deep.ts").write_text("export const y = 2\n", encoding="utf-8")

        pinned = self._run("pin", "--base", "main")
        self.assertEqual(pinned.returncode, 0, pinned.stderr)
        manifest = json.loads(pinned.stdout)
        self.assertEqual(
            manifest["critical_path_files"],
            [
                ".config.json",
                "internal/live/run.go",
                "internal/live/sub/frame.go",
                "main.go",
                "scripts/budget.py",
                "src/entry.ts",
            ],
        )
        self.assertTrue(manifest["mechanical_triggers_clear"])
        self.assertEqual(manifest["required_axes"], ["standards", "spec"])

        # Non-list or non-string critical_paths entries fail cleanly
        (self.repo / "docs" / "agents" / "review-rules.json").write_text(
            json.dumps({"critical_paths": "main.go"}),
            encoding="utf-8",
        )
        bad = self._run("pin", "--base", "main")
        self.assertEqual(bad.returncode, 1)
        self.assertIn("critical_paths", bad.stderr)

        (self.repo / "docs" / "agents" / "review-rules.json").write_text(
            json.dumps({"critical_paths": ["main.go", 123]}),
            encoding="utf-8",
        )
        bad_elem = self._run("pin", "--base", "main")
        self.assertEqual(bad_elem.returncode, 1)
        self.assertIn("critical_paths", bad_elem.stderr)


if __name__ == "__main__":
    unittest.main()
