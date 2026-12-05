#!/usr/bin/env python3
"""Deterministic preflight, gate validator, and receipt checker for code-review."""

from __future__ import annotations

import argparse
import difflib
import fnmatch
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

BUILT_IN_PATH_RULES: list[tuple[str, str]] = [
    ("security_path", r"(^|/)(auth|security|crypto|permissions|rbac|acl|oauth|sandbox)(/|$)"),
    (
        "persisted_schema_path",
        r"(^|/)(migrations|schema|persistence)(/|$)|(^|/)(persistence|wal|checkpoint)\.(?!md$|markdown$|txt$|rst$)[^/]+$|\.(sql|prisma|proto|avsc|jsonl|ndjson|sqlite|sqlite3|db)$",
    ),
    ("external_contract_path", r"(^|/)(openapi|swagger)\.[^/]+$|\.(graphql|gql)$"),
    (
        "dependency_lockfile_path",
        r"(^|/)(package-lock\.json|pnpm-lock\.yaml|yarn\.lock|Cargo\.lock|poetry\.lock|uv\.lock|go\.sum|Gemfile\.lock)$",
    ),
    ("ci_workflow_path", r"(^|/)\.github/workflows/|\.gitlab-ci\.ya?ml$|(^|/)Dockerfile(\.[^/]+)?$"),
]

BUILT_IN_DIFF_RULES: list[tuple[str, str]] = [
    (
        "concurrency_pattern",
        r"\b(Mutex|RwLock|Semaphore|Atomic\w+|pthread_|std::sync|threading\.Lock|asyncio\.Lock|synchronized|volatile)\b",
    ),
    (
        "dangerous_exec_pattern",
        r"\b(eval\s*\(|exec\s*\(|subprocess\.Popen|os\.system|child_process\.exec|unsafe\s*\{|DROP\s+TABLE|ALTER\s+TABLE)\b",
    ),
    (
        "persisted_format_pattern",
        r"\.(jsonl|ndjson|sqlite|sqlite3)\b|\b(sqlite3\.connect|from\s+sqlite3\s+import|pickle\.(load|loads|dump|dumps)|shelve\.open)\b",
    ),
]

DOC_EXTENSIONS = {".md", ".markdown", ".txt", ".rst"}
MARKDOWN_EXTENSIONS = {".md", ".markdown"}

TEST_PATH_RE = re.compile(
    r"(^|/)(tests?|__tests__|specs?)/|(^|/)test_[^/]+$|(\.|_|-)(test|spec|check)\.[^/]+$",
    re.IGNORECASE,
)

ALLOWED_CLASSES: dict[str, set[str]] = {
    "standards": {"hard", "smell"},
    "spec": {"missing", "partial", "unrequested", "incorrect"},
    "testing": {"hard", "smell"},
    "adversarial": {"act_on", "consider", "noted", "dismissed"},
}

BLOCKING_CLASSES: dict[str, set[str]] = {
    "standards": {"hard"},
    "spec": {"missing", "partial", "unrequested", "incorrect"},
    "testing": {"hard"},
    "adversarial": {"act_on"},
}

VALID_COVERAGES = {"complete", "partial", "unavailable", "skipped"}
MAX_SNAPSHOT_BYTES = 5 * 1024 * 1024

ANCHOR_RE = re.compile(
    r"(?<![A-Za-z0-9_:/.-])`?([A-Za-z0-9_.\-]+(?:/[A-Za-z0-9_.\-]+)*\.[A-Za-z][A-Za-z0-9_]{0,10}):(\d+)`?"
)
AC_ID_RE = re.compile(r"\bAC-\d+\b")


class GateError(RuntimeError):
    """Expected operational or validation error."""


def run_git(repo: Path, args: list[str], *, binary: bool = False) -> bytes | str:
    proc = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=not binary,
    )
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace") if binary else proc.stderr
        raise GateError(f"git {' '.join(args)} failed: {err.strip()}")
    return proc.stdout


def resolve_repo_root(repo: Path, mode: str) -> Path:
    if mode == "design":
        try:
            top = str(run_git(repo, ["rev-parse", "--show-toplevel"])).strip()
            return Path(top).resolve()
        except GateError:
            return repo.resolve()
    top = str(run_git(repo, ["rev-parse", "--show-toplevel"])).strip()
    return Path(top).resolve()


def state_dir_for(repo_root: Path) -> Path:
    base = Path(os.environ.get("CODE_REVIEW_STATE_DIR", "/tmp/code-review"))
    repo_id = hashlib.sha256(str(repo_root).encode("utf-8")).hexdigest()[:16]
    return base / repo_id


def resolve_default_base(repo_root: Path) -> str:
    for candidate in ("origin/HEAD", "main", "master"):
        try:
            run_git(repo_root, ["rev-parse", "--verify", candidate])
            return candidate
        except GateError:
            continue
    raise GateError("Could not resolve default base ref; pass --base <ref> explicitly.")


def resolve_base_sha(repo_root: Path, base_ref: str) -> str:
    run_git(repo_root, ["rev-parse", "--verify", base_ref])
    return str(run_git(repo_root, ["merge-base", base_ref, "HEAD"])).strip()


def compute_diff_state(repo_root: Path, base_sha: str) -> dict[str, Any]:
    diff_text = str(run_git(repo_root, ["diff", "--no-ext-diff", base_sha]))
    name_status = str(run_git(repo_root, ["diff", "--name-status", "--no-ext-diff", base_sha]))
    numstat = str(run_git(repo_root, ["diff", "--numstat", "--no-ext-diff", base_sha]))
    untracked_raw = str(run_git(repo_root, ["ls-files", "--others", "--exclude-standard"]))
    untracked = sorted(p for p in untracked_raw.splitlines() if p.strip())

    changed_files: list[str] = []
    for line in name_status.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            if parts[0].startswith(("R", "C")) and len(parts) >= 3:
                changed_files.append(parts[1])
                changed_files.append(parts[2])
            else:
                changed_files.append(parts[-1])
    changed_files = sorted(set(changed_files))

    insertions = 0
    deletions = 0
    for line in numstat.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            if parts[0].isdigit():
                insertions += int(parts[0])
            if parts[1].isdigit():
                deletions += int(parts[1])

    all_touched = sorted(set(changed_files) | set(untracked))
    hasher = hashlib.sha256()
    hasher.update(f"mode=diff\nbase={base_sha}\n".encode("utf-8"))
    for rel in all_touched:
        full = repo_root / rel
        if full.is_symlink():
            target = os.readlink(full).encode("utf-8", "surrogateescape")
            hasher.update(f"\0symlink:{rel}\0{len(target)}\0".encode("utf-8"))
            hasher.update(target)
        elif full.is_file():
            raw = full.read_bytes()
            mode = "exec" if os.access(full, os.X_OK) else "file"
            hasher.update(f"\0{mode}:{rel}\0{len(raw)}\0".encode("utf-8"))
            hasher.update(raw)
        else:
            hasher.update(f"\0deleted:{rel}\0".encode("utf-8"))

    for rel in untracked:
        full = repo_root / rel
        if full.is_file():
            raw = full.read_bytes()
            insertions += raw.count(b"\n") + (1 if raw and not raw.endswith(b"\n") else 0)

    return {
        "tree_hash": hasher.hexdigest(),
        "diff_text": diff_text,
        "changed_files": changed_files,
        "untracked_files": untracked,
        "insertions": insertions,
        "deletions": deletions,
    }


def compute_design_state(repo_root: Path, targets: list[str]) -> dict[str, Any]:
    if not targets:
        raise GateError("Design mode requires at least one --target <path>.")
    resolved: list[str] = []
    hasher = hashlib.sha256()
    hasher.update(b"mode=design\n")
    for raw_target in sorted(set(targets)):
        candidate = Path(raw_target)
        full = candidate.resolve() if candidate.is_absolute() else (repo_root / candidate).resolve()
        if not full.is_file():
            raise GateError(f"Design target does not exist: {raw_target}")
        try:
            rel = str(full.relative_to(repo_root))
        except ValueError:
            rel = str(full)
        content = full.read_bytes()
        hasher.update(f"\0target:{rel}\0{len(content)}\0".encode("utf-8"))
        hasher.update(content)
        resolved.append(rel)
    return {"tree_hash": hasher.hexdigest(), "targets": resolved}


def load_rules_config(repo_root: Path, rules_path: str | None) -> dict[str, Any]:
    path = Path(rules_path) if rules_path else (repo_root / "docs" / "agents" / "review-rules.json")
    if not path.is_file():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise GateError(f"Invalid JSON in {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise GateError(f"Rules file {path} must contain a JSON object.")
    return data


def read_delivery_note(repo_root: Path) -> str | None:
    delivery = repo_root / "docs" / "agents" / "delivery.md"
    if not delivery.is_file():
        return None
    for line in delivery.read_text(encoding="utf-8").splitlines():
        if "required verification:" in line.lower():
            _, _, value = line.partition(":")
            return line.strip() if value.strip() else None
    return None


def is_ignored_path(rel_path: str, ignore_globs: list[str]) -> bool:
    return any(fnmatch.fnmatch(rel_path, pattern) for pattern in ignore_globs)


def detect_doc_files(all_touched: list[str], rules_cfg: dict[str, Any]) -> list[str]:
    ignore_paths = list(rules_cfg.get("ignore_paths", []))
    matched: list[str] = []
    for rel in all_touched:
        if is_ignored_path(rel, ignore_paths):
            continue
        if Path(rel).suffix.lower() in MARKDOWN_EXTENSIONS:
            matched.append(rel)
    return matched


def detect_test_files(all_touched: list[str], rules_cfg: dict[str, Any]) -> list[str]:
    ignore_paths = list(rules_cfg.get("ignore_paths", []))
    matched: list[str] = []
    for rel in all_touched:
        if is_ignored_path(rel, ignore_paths):
            continue
        if Path(rel).suffix.lower() in DOC_EXTENSIONS:
            continue
        if TEST_PATH_RE.search(rel):
            matched.append(rel)
    return matched


def evaluate_risk_triggers(
    repo_root: Path,
    changed_files: list[str],
    untracked_files: list[str],
    diff_text: str,
    rules_cfg: dict[str, Any],
) -> list[dict[str, str]]:
    ignore_rules = set(rules_cfg.get("ignore_rules", []))
    ignore_paths = list(rules_cfg.get("ignore_paths", []))

    path_rules = [(rid, pat) for rid, pat in BUILT_IN_PATH_RULES if rid not in ignore_rules]
    for item in rules_cfg.get("add_path_rules", []):
        path_rules.append((str(item["id"]), str(item["pattern"])))

    diff_rules = [(rid, pat) for rid, pat in BUILT_IN_DIFF_RULES if rid not in ignore_rules]
    for item in rules_cfg.get("add_diff_rules", []):
        diff_rules.append((str(item["id"]), str(item["pattern"])))

    triggered: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()

    all_files = sorted(set(changed_files) | set(untracked_files))
    for rel in all_files:
        if is_ignored_path(rel, ignore_paths):
            continue
        for rid, pat in path_rules:
            if re.search(pat, rel, re.IGNORECASE):
                key = (rid, rel)
                if key not in seen:
                    seen.add(key)
                    triggered.append({"rule": rid, "kind": "path", "match": rel})

    current_file: str | None = None
    for line in diff_text.splitlines():
        if line.startswith("+++ b/"):
            current_file = line[6:].strip()
            continue
        if line.startswith("+++ "):
            current_file = None
            continue
        if not current_file or is_ignored_path(current_file, ignore_paths):
            continue
        if Path(current_file).suffix.lower() in DOC_EXTENSIONS:
            continue
        if line.startswith("+") and not line.startswith("+++"):
            content = line[1:]
            for rid, pat in diff_rules:
                if re.search(pat, content):
                    key = (rid, current_file)
                    if key not in seen:
                        seen.add(key)
                        triggered.append({"rule": rid, "kind": "diff", "match": current_file})

    for rel in untracked_files:
        if is_ignored_path(rel, ignore_paths) or Path(rel).suffix.lower() in DOC_EXTENSIONS:
            continue
        full = repo_root / rel
        if not full.is_file():
            continue
        text = full.read_text(encoding="utf-8", errors="ignore")
        for rid, pat in diff_rules:
            if re.search(pat, text):
                key = (rid, rel)
                if key not in seen:
                    seen.add(key)
                    triggered.append({"rule": rid, "kind": "diff", "match": rel})

    return triggered


def save_snapshot(repo_root: Path, state_dir: Path, files: list[str]) -> bool:
    snap_dir = state_dir / "snapshot"
    if snap_dir.exists():
        shutil.rmtree(snap_dir)
    snap_dir.mkdir(parents=True, exist_ok=True)
    total = 0
    saved_files: list[str] = []
    for rel in files:
        src = repo_root / rel
        if not src.is_file():
            continue
        size = src.stat().st_size
        if total + size > MAX_SNAPSHOT_BYTES:
            return False
        dst = snap_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        total += size
        saved_files.append(rel)
    (state_dir / "snapshot-files.json").write_text(json.dumps(saved_files, indent=2), encoding="utf-8")
    return True


def run_layer0_checks(
    repo_root: Path,
    state_dir: Path,
    tree_hash: str,
    commands: list[str],
    skip_checks: bool,
) -> tuple[str, list[dict[str, Any]]]:
    if skip_checks:
        return "skipped", []
    if not commands:
        return "none_configured", []

    cache_path = state_dir / "checks-cache.json"
    cache: dict[str, Any] = {}
    if cache_path.is_file():
        try:
            cache = json.loads(cache_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            cache = {}

    cache_key = hashlib.sha256(json.dumps(commands).encode("utf-8")).hexdigest()[:16]
    cached_entry = cache.get(tree_hash, {}).get(cache_key)
    if isinstance(cached_entry, list):
        reused = [{**item, "cached": True} for item in cached_entry]
        status = "pass" if all(item.get("passed") for item in reused) else "fail"
        return status, reused

    results: list[dict[str, Any]] = []
    for cmd in commands:
        start = time.monotonic()
        proc = subprocess.run(cmd, shell=True, cwd=repo_root, capture_output=True, text=True)
        duration_ms = int((time.monotonic() - start) * 1000)
        combined = (proc.stdout + ("\n" + proc.stderr if proc.stderr else "")).strip()
        tail_lines = combined.splitlines()[-20:]
        results.append(
            {
                "command": cmd,
                "exit_code": proc.returncode,
                "passed": proc.returncode == 0,
                "duration_ms": duration_ms,
                "cached": False,
                "output_tail": "\n".join(tail_lines),
            }
        )

    cache.setdefault(tree_hash, {})[cache_key] = results
    cache_path.write_text(json.dumps(cache, indent=2), encoding="utf-8")
    status = "pass" if all(item["passed"] for item in results) else "fail"
    return status, results


def cmd_pin(args: argparse.Namespace) -> int:
    repo = Path(args.repo).resolve()
    repo_root = resolve_repo_root(repo, args.mode)
    sdir = state_dir_for(repo_root)
    sdir.mkdir(parents=True, exist_ok=True)
    rules_cfg = load_rules_config(repo_root, args.rules)

    configured_checks = [str(c) for c in rules_cfg.get("checks", [])]
    for c in args.check or []:
        if c not in configured_checks:
            configured_checks.append(c)

    if args.mode == "design":
        design = compute_design_state(repo_root, args.target or [])
        manifest: dict[str, Any] = {
            "mode": "design",
            "repo_root": str(repo_root),
            "targets": design["targets"],
            "tree_hash": design["tree_hash"],
            "triggered_rules": [],
            "required_axes": ["standards", "spec"],
            "mechanical_triggers_clear": True,
            "inline_review_gate": "Design review: run independent review for Medium, Large, or high-risk changes.",
            "layer0_status": "none_configured",
            "layer0_checks": [],
            "delivery_note": read_delivery_note(repo_root),
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        (sdir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
        print(json.dumps(manifest, indent=2))
        return 0

    base_ref = args.base or resolve_default_base(repo_root)
    base_sha = resolve_base_sha(repo_root, base_ref)
    head_sha = str(run_git(repo_root, ["rev-parse", "HEAD"])).strip()
    diff_state = compute_diff_state(repo_root, base_sha)

    if not diff_state["changed_files"] and not diff_state["untracked_files"]:
        raise GateError(f"Empty diff against base {base_ref} ({base_sha[:8]}).")

    triggered = evaluate_risk_triggers(
        repo_root,
        diff_state["changed_files"],
        diff_state["untracked_files"],
        diff_state["diff_text"],
        rules_cfg,
    )

    all_touched = sorted(set(diff_state["changed_files"]) | set(diff_state["untracked_files"]))
    snapshot_saved = save_snapshot(repo_root, sdir, all_touched)
    layer0_status, layer0_checks = run_layer0_checks(
        repo_root,
        sdir,
        diff_state["tree_hash"],
        configured_checks,
        args.no_checks,
    )

    changed_test_files = detect_test_files(all_touched, rules_cfg)
    changed_doc_files = detect_doc_files(all_touched, rules_cfg)
    risk_triggered = len(triggered) > 0
    required_axes = ["standards", "spec"]
    if changed_test_files:
        required_axes.append("testing")
    if risk_triggered:
        required_axes.append("adversarial")

    manifest = {
        "mode": "diff",
        "repo_root": str(repo_root),
        "base_ref": base_ref,
        "base_sha": base_sha,
        "head_sha": head_sha,
        "tree_hash": diff_state["tree_hash"],
        "diff_command": f"git diff {base_sha}",
        "changed_files": diff_state["changed_files"],
        "untracked_files": diff_state["untracked_files"],
        "changed_test_files": changed_test_files,
        "changed_doc_files": changed_doc_files,
        "diff_stat": {
            "files": len(all_touched),
            "insertions": diff_state["insertions"],
            "deletions": diff_state["deletions"],
        },
        "triggered_rules": triggered,
        "required_axes": required_axes,
        "mechanical_triggers_clear": not risk_triggered,
        "inline_review_gate": (
            "Inline allowed only on Small low-risk fast path (no persisted format, security/trust boundary, external contract, or concurrency)."
            if not risk_triggered
            else "Inline forbidden: mechanical risk triggers fired; run independent review with adversarial axis."
        ),
        "snapshot_saved": snapshot_saved,
        "layer0_status": layer0_status,
        "layer0_checks": layer0_checks,
        "delivery_note": read_delivery_note(repo_root),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    (sdir / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(json.dumps(manifest, indent=2))
    return 2 if layer0_status == "fail" else 0


def parse_review_markdown(text: str) -> dict[str, dict[str, Any]]:
    sections: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines():
        heading = re.match(r"^#{2,4}\s+(standards|spec|testing|adversarial)\s*$", line.strip(), re.IGNORECASE)
        if heading:
            current = heading.group(1).lower()
            sections[current] = []
            continue
        if re.match(r"^#{1,4}\s+", line.strip()):
            current = None
            continue
        if current is not None:
            sections[current].append(line)

    parsed: dict[str, dict[str, Any]] = {}
    for axis, lines in sections.items():
        coverage: str | None = None
        limits: str | None = None
        findings: list[dict[str, str]] = []
        ac_rows: dict[str, dict[str, str]] = {}

        for raw in lines:
            stripped = raw.strip()
            cov_m = re.match(r"^[-*]?\s*\*{0,2}Coverage:\*{0,2}\s*`?([A-Za-z_]+)`?", stripped, re.IGNORECASE)
            if cov_m:
                coverage = cov_m.group(1).lower()
                continue
            lim_m = re.match(r"^[-*]?\s*\*{0,2}Limits:\*{0,2}\s*(.+)$", stripped, re.IGNORECASE)
            if lim_m:
                limits = lim_m.group(1).strip()
                continue
            find_m = re.match(r"^[-*]\s*\[([A-Za-z_]+)\]\s*(.+)$", stripped)
            if find_m:
                findings.append({"class": find_m.group(1).lower(), "raw": find_m.group(2).strip()})
                continue
            if axis == "spec" and AC_ID_RE.search(stripped):
                # Support markdown table: | AC-1 | verified | src/a.py:10 | tests/t.py:5 |
                if stripped.startswith("|") and "---" not in stripped:
                    cells = [c.strip() for c in stripped.strip("|").split("|")]
                    if cells and AC_ID_RE.fullmatch(cells[0]):
                        ac_id = cells[0]
                        status = cells[1].lower() if len(cells) > 1 else ""
                        evidence = " | ".join(cells[2:]) if len(cells) > 2 else ""
                        ac_rows[ac_id] = {"status": status, "evidence": evidence, "raw": stripped}
                else:
                    ac_m = re.match(r"^[-*]?\s*`?(AC-\d+)`?\s*(?:->|:)\s*([A-Za-z_]+)\s*(?:\||-)?\s*(.*)$", stripped)
                    if ac_m:
                        ac_rows[ac_m.group(1)] = {
                            "status": ac_m.group(2).lower(),
                            "evidence": ac_m.group(3).strip(),
                            "raw": stripped,
                        }

        parsed[axis] = {
            "coverage": coverage,
            "limits": limits,
            "findings": findings,
            "ac_rows": ac_rows,
            "raw_text": "\n".join(lines),
        }
    return parsed


def verify_anchors(repo_root: Path, text: str) -> list[str]:
    errors: list[str] = []
    line_cache: dict[Path, int] = {}
    for match in ANCHOR_RE.finditer(text):
        rel_path, line_str = match.group(1), match.group(2)
        if rel_path.startswith(("http", "https")):
            continue
        line_no = int(line_str)
        target = (repo_root / rel_path).resolve()
        try:
            target.relative_to(repo_root)
        except ValueError:
            errors.append(f"Anchor escapes repository root: {rel_path}:{line_no}")
            continue
        if not target.is_file():
            errors.append(f"Cited file does not exist: {rel_path}:{line_no}")
            continue
        if target not in line_cache:
            line_cache[target] = len(target.read_text(encoding="utf-8", errors="replace").splitlines())
        if line_no < 1 or line_no > max(1, line_cache[target]):
            errors.append(f"Cited line out of range ({line_cache[target]} lines): {rel_path}:{line_no}")
    return errors


def parse_waivers(raw_waivers: list[str]) -> dict[str, str]:
    waivers: dict[str, str] = {}
    for item in raw_waivers:
        if ":" not in item:
            raise GateError(f"Invalid --waiver format '{item}'; expected <axis>:<reason>.")
        axis, reason = item.split(":", 1)
        axis = axis.strip().lower()
        reason = reason.strip()
        if axis not in ALLOWED_CLASSES or not reason:
            raise GateError(
                f"Invalid --waiver '{item}'; axis must be standards|spec|testing|adversarial with a reason."
            )
        waivers[axis] = reason
    return waivers


def extract_expected_acs(spec_path: str | None, explicit_acs: list[str]) -> list[str]:
    found: list[str] = []
    if spec_path:
        path = Path(spec_path)
        if not path.is_file():
            raise GateError(f"Spec file not found: {spec_path}")
        for ac in AC_ID_RE.findall(path.read_text(encoding="utf-8")):
            if ac not in found:
                found.append(ac)
    for ac in explicit_acs:
        if not AC_ID_RE.fullmatch(ac):
            raise GateError(f"Invalid AC identifier '{ac}'; expected format AC-<number>.")
        if ac not in found:
            found.append(ac)
    return found


def has_test_citation(limits: str, repo_root: Path) -> bool:
    if not limits or limits.lower() == "none":
        return False
    # Accept either an existing path/anchor or an explicit backticked test/check citation
    if ANCHOR_RE.search(limits):
        return True
    if "`" in limits and re.search(r"\b(test|spec|check|pytest|jest|vitest|cargo|go test|layer0)\b", limits, re.I):
        return True
    for token in re.findall(r"[A-Za-z0-9_./\-]+\.[A-Za-z0-9_]+", limits):
        if (repo_root / token).is_file():
            return True
    return False


def live_tree_hash(repo_root: Path, manifest: dict[str, Any]) -> str:
    if manifest["mode"] == "design":
        return compute_design_state(repo_root, manifest["targets"])["tree_hash"]
    return compute_diff_state(repo_root, manifest["base_sha"])["tree_hash"]


def cmd_verify(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(Path(args.repo).resolve(), "design")
    sdir = state_dir_for(repo_root)
    manifest_path = sdir / "manifest.json"
    if not manifest_path.is_file():
        raise GateError("No manifest found; run `review_gate.py pin` first.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    if args.input == "-":
        review_text = sys.stdin.read()
    else:
        in_path = Path(args.input)
        if not in_path.is_file():
            raise GateError(f"Review input file not found: {args.input}")
        review_text = in_path.read_text(encoding="utf-8")

    waivers = parse_waivers(args.waiver or [])
    expected_acs = extract_expected_acs(args.spec, args.ac or [])
    errors: list[str] = []

    current_hash = live_tree_hash(repo_root, manifest)
    if current_hash != manifest["tree_hash"]:
        errors.append("Tree changed since pin; re-run `review_gate.py pin` and re-review.")

    if manifest.get("layer0_status") == "fail":
        errors.append("Layer 0 mechanical checks failed; fix checks and re-run `pin`.")

    parsed = parse_review_markdown(review_text)
    if not parsed:
        errors.append("No valid review axis sections (`### standards`, `### spec`, `### testing`, `### adversarial`) found.")

    required_axes = list(parsed.keys()) if args.closing_pass else list(manifest.get("required_axes", ["standards", "spec"]))
    for axis in required_axes:
        if axis not in parsed and axis not in waivers:
            errors.append(f"Missing required axis section: {axis}")

    for axis, data in parsed.items():
        cov = data["coverage"]
        limits = data["limits"] or ""
        if cov not in VALID_COVERAGES:
            errors.append(f"Axis `{axis}` missing valid Coverage (got: {cov}).")
        elif cov in {"partial", "unavailable"} and axis not in waivers:
            errors.append(f"Axis `{axis}` coverage is `{cov}` without user waiver.")
        elif cov == "skipped":
            if not limits or limits.lower() == "none":
                errors.append(f"Axis `{axis}` is `skipped` without a rationale in Limits.")
            elif axis in {"standards", "testing"} and axis not in waivers:
                errors.append(f"Axis `{axis}` cannot be skipped without user waiver.")
            elif axis == "adversarial" and manifest.get("triggered_rules") and axis not in waivers:
                if not has_test_citation(limits, repo_root):
                    errors.append(
                        "Mechanical risk trigger fired; `adversarial` may be `skipped` only by citing a passing test/check covering the changed path (or providing a user waiver)."
                    )
        if cov != "complete" and (not limits or limits.lower() == "none"):
            errors.append(f"Axis `{axis}` has non-complete coverage `{cov}` and must state non-empty Limits.")

        for finding in data["findings"]:
            fcls = finding["class"]
            if fcls not in ALLOWED_CLASSES[axis]:
                errors.append(f"Invalid finding class `[{fcls}]` in axis `{axis}`.")
            elif fcls in BLOCKING_CLASSES[axis] and axis not in waivers:
                errors.append(f"Unresolved blocking finding in `{axis}`: [{fcls}] {finding['raw'][:80]}")

        errors.extend(verify_anchors(repo_root, data["raw_text"]))

    if expected_acs and not args.closing_pass:
        spec_data = parsed.get("spec")
        if not spec_data:
            errors.append("Spec traceability requested but `spec` section is missing.")
        else:
            ac_rows = spec_data["ac_rows"]
            for ac_id in expected_acs:
                if ac_id not in ac_rows:
                    errors.append(f"Missing spec traceability row for {ac_id}.")
                    continue
                row = ac_rows[ac_id]
                if row["status"] != "verified" and "spec" not in waivers:
                    errors.append(f"{ac_id} status is `{row['status']}` (expected `verified`).")
                if not ANCHOR_RE.search(row["evidence"]):
                    errors.append(f"{ac_id} row must cite at least one `path:line` anchor.")

    receipt = {
        "status": "pass" if not errors else "fail",
        "mode": manifest["mode"],
        "repo_root": str(repo_root),
        "base_sha": manifest.get("base_sha"),
        "tree_hash": current_hash,
        "closing_pass": bool(args.closing_pass),
        "axes": {k: {"coverage": v["coverage"], "findings_count": len(v["findings"])} for k, v in parsed.items()},
        "waivers": waivers,
        "expected_acs": expected_acs,
        "errors": errors,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }
    (sdir / "receipt.json").write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    print(json.dumps(receipt, indent=2))
    return 0 if receipt["status"] == "pass" else 1


def cmd_check_receipt(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(Path(args.repo).resolve(), "design")
    sdir = state_dir_for(repo_root)
    manifest_path = sdir / "manifest.json"
    receipt_path = sdir / "receipt.json"
    if not manifest_path.is_file() or not receipt_path.is_file():
        print("FAIL: no review receipt found for this repository; run code-review first.", file=sys.stderr)
        return 1
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    if receipt.get("status") != "pass":
        print(f"FAIL: latest review receipt did not pass ({len(receipt.get('errors', []))} errors).", file=sys.stderr)
        return 1
    current_hash = live_tree_hash(repo_root, manifest)
    if current_hash != receipt.get("tree_hash"):
        print("FAIL: working tree changed after review; re-run `pin` and closing pass.", file=sys.stderr)
        return 1
    print(f"PASS: verified receipt matches tree_hash {current_hash[:12]}")
    return 0


def cmd_fix_diff(args: argparse.Namespace) -> int:
    repo_root = resolve_repo_root(Path(args.repo).resolve(), "diff")
    sdir = state_dir_for(repo_root)
    manifest_path = sdir / "manifest.json"
    snap_list_path = sdir / "snapshot-files.json"
    if not manifest_path.is_file() or not snap_list_path.is_file():
        raise GateError("No saved reviewed snapshot found; run `review_gate.py pin` before editing.")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    snap_dir = sdir / "snapshot"
    old_files = set(json.loads(snap_list_path.read_text(encoding="utf-8")))
    live = compute_diff_state(repo_root, manifest["base_sha"])
    new_files = set(live["changed_files"]) | set(live["untracked_files"])

    chunks: list[str] = []
    base_sha = manifest["base_sha"]
    for rel in sorted(old_files | new_files):
        old_path = snap_dir / rel
        new_path = repo_root / rel
        if rel in old_files:
            old_lines = old_path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True) if old_path.is_file() else []
        else:
            try:
                old_text = str(run_git(repo_root, ["show", f"{base_sha}:{rel}"]))
                old_lines = old_text.splitlines(keepends=True)
            except GateError:
                old_lines = []
        new_lines = new_path.read_text(encoding="utf-8", errors="replace").splitlines(keepends=True) if new_path.is_file() else []
        if old_lines == new_lines:
            continue
        diff = difflib.unified_diff(old_lines, new_lines, fromfile=f"reviewed/{rel}", tofile=f"fixed/{rel}")
        chunks.append("".join(diff))

    output = "".join(chunks)
    if not output:
        print("No changes since reviewed snapshot.")
        return 0
    print(output, end="")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="review_gate.py", description="Deterministic preflight and gate validator for code-review.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_pin = sub.add_parser("pin", help="Pin review scope, tree hash, risk triggers, snapshot, and Layer 0 checks.")
    p_pin.add_argument("--repo", default=".", help="Repository directory (default: .)")
    p_pin.add_argument("--base", default=None, help="Base git ref (default: origin/HEAD, main, or master)")
    p_pin.add_argument("--mode", choices=("diff", "design"), default="diff")
    p_pin.add_argument("--target", action="append", help="Target file path (repeatable, required in design mode)")
    p_pin.add_argument("--check", action="append", help="Layer 0 check command to run and cache per tree_hash")
    p_pin.add_argument("--rules", default=None, help="Optional path to review-rules.json")
    p_pin.add_argument("--no-checks", action="store_true", help="Skip executing Layer 0 checks")
    p_pin.set_defaults(func=cmd_pin)

    p_verify = sub.add_parser("verify", help="Validate review markdown against manifest and write receipt.")
    p_verify.add_argument("--repo", default=".", help="Repository directory (default: .)")
    p_verify.add_argument("--input", required=True, help="Path to review markdown file or '-' for stdin")
    p_verify.add_argument("--spec", default=None, help="Optional spec file containing numbered AC-N items")
    p_verify.add_argument("--ac", action="append", help="Explicit required AC ID (e.g. AC-1)")
    p_verify.add_argument("--waiver", action="append", help="Explicit user waiver in <axis>:<reason> form")
    p_verify.add_argument("--closing-pass", action="store_true", help="Validate a closing-pass return")
    p_verify.set_defaults(func=cmd_verify)

    p_check = sub.add_parser("check-receipt", help="Verify passing review receipt matches current working tree.")
    p_check.add_argument("--repo", default=".", help="Repository directory (default: .)")
    p_check.set_defaults(func=cmd_check_receipt)

    p_fix = sub.add_parser("fix-diff", help="Show unified diff from pinned reviewed snapshot to current working tree.")
    p_fix.add_argument("--repo", default=".", help="Repository directory (default: .)")
    p_fix.set_defaults(func=cmd_fix_diff)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        return int(args.func(args))
    except GateError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
