from __future__ import annotations

import json
import re
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
ALLOWED_REVIEW_RULE_KEYS = {
    "checks",
    "critical_paths",
    "ignore_rules",
    "ignore_paths",
    "add_path_rules",
    "add_diff_rules",
}

MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)
INLINE_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def strip_fenced_code(text: str) -> str:
    return FENCE_RE.sub("", text)


def heading_slug(heading: str) -> str:
    cleaned = INLINE_LINK_RE.sub(r"\1", heading.strip())
    cleaned = cleaned.replace("`", "")
    cleaned = re.sub(r"\*\*|__|[*~]", "", cleaned)
    cleaned = re.sub(r"(?<!\w)_|_(?!\w)", "", cleaned)
    cleaned = cleaned.lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    return cleaned.strip().replace(" ", "-")


def extract_heading_anchors(text: str) -> set[str]:
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for match in HEADING_RE.finditer(strip_fenced_code(text)):
        base = heading_slug(match.group(1))
        if not base:
            continue
        seen = counts.get(base, 0)
        counts[base] = seen + 1
        anchors.add(base if seen == 0 else f"{base}-{seen}")
    return anchors


def find_broken_markdown_links(md_files: list[Path], repo_root: Path) -> list[str]:
    broken: list[str] = []
    anchor_cache: dict[Path, set[str]] = {}
    for md in md_files:
        body = strip_fenced_code(md.read_text(encoding="utf-8"))
        for match in MD_LINK_RE.finditer(body):
            raw_target = match.group(1)
            if raw_target.startswith(("http://", "https://", "mailto:")):
                continue
            rel_path, has_hash, raw_fragment = raw_target.partition("#")
            target = md.resolve() if not rel_path else (md.parent / rel_path).resolve()
            if not target.exists():
                broken.append(f"{md.relative_to(repo_root)} -> {raw_target} (missing target)")
                continue
            if has_hash and raw_fragment and target.suffix.lower() in {".md", ".markdown"}:
                if target not in anchor_cache:
                    anchor_cache[target] = extract_heading_anchors(target.read_text(encoding="utf-8"))
                fragment = unquote(raw_fragment).lower()
                if fragment not in anchor_cache[target]:
                    broken.append(f"{md.relative_to(repo_root)} -> {raw_target} (missing anchor #{fragment})")
    return broken


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}
    meta: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return meta
        if ":" in line:
            key, val = line.split(":", 1)
            meta[key.strip()] = val.strip()
    return {}


class SkillsHygieneTests(unittest.TestCase):
    def test_skill_frontmatter_matches_directory(self) -> None:
        skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
        self.assertTrue(skill_dirs, "Expected at least one skill directory.")
        for sdir in skill_dirs:
            skill_md = sdir / "SKILL.md"
            self.assertTrue(skill_md.is_file(), f"Missing SKILL.md in {sdir.relative_to(REPO_ROOT)}")
            meta = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            self.assertEqual(
                meta.get("name"),
                sdir.name,
                f"Frontmatter name mismatch in {skill_md.relative_to(REPO_ROOT)}",
            )
            self.assertTrue(
                meta.get("description"),
                f"Missing description in {skill_md.relative_to(REPO_ROOT)}",
            )

    def test_relative_markdown_links_resolve(self) -> None:
        md_files = [
            REPO_ROOT / "AGENTS.md",
            REPO_ROOT / "README.md",
            *sorted(SKILLS_DIR.rglob("*.md")),
            *sorted((REPO_ROOT / "docs").rglob("*.md")),
        ]
        broken = find_broken_markdown_links(md_files, REPO_ROOT)
        self.assertEqual(broken, [], f"Broken relative links or anchors:\n" + "\n".join(broken))

    def test_markdown_link_and_anchor_validation_fixtures(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            target = root / "target.md"
            target.write_text(
                "# Guide & Rules\n\n"
                "## `Check` One\n\n"
                "## review_gate\n\n"
                "## Repeat\n\n"
                "## Repeat\n\n"
                "```markdown\n"
                "## Fenced Heading\n"
                "```\n",
                encoding="utf-8",
            )
            valid = root / "valid.md"
            valid.write_text(
                "# Valid Doc\n\n"
                "- [self](#valid-doc)\n"
                "- [punct](target.md#guide--rules)\n"
                "- [code](target.md#check-one)\n"
                "- [snake](target.md#review_gate)\n"
                "- [dup](target.md#repeat-1)\n"
                "- [ext](https://example.com#ignored)\n"
                "```markdown\n"
                "[ignored](missing.md#nope)\n"
                "```\n",
                encoding="utf-8",
            )
            self.assertEqual(find_broken_markdown_links([valid, target], root), [])

            invalid = root / "invalid.md"
            invalid.write_text(
                "# Invalid Doc\n\n"
                "- [bad-self](#does-not-exist)\n"
                "- [bad-cross](target.md#fenced-heading)\n"
                "- [bad-file](missing.md#anything)\n",
                encoding="utf-8",
            )
            broken = find_broken_markdown_links([invalid], root)
            self.assertEqual(len(broken), 3, broken)
            self.assertTrue(any("#does-not-exist" in item for item in broken))
            self.assertTrue(any("#fenced-heading" in item for item in broken))
            self.assertTrue(any("missing.md#anything" in item for item in broken))

    def test_no_em_dashes_in_agent_docs(self) -> None:
        md_files = [
            REPO_ROOT / "AGENTS.md",
            *sorted(SKILLS_DIR.rglob("*.md")),
            *sorted((REPO_ROOT / "docs" / "agents").glob("*.md")),
        ]
        offenders = [
            str(md.relative_to(REPO_ROOT))
            for md in md_files
            if "\u2014" in md.read_text(encoding="utf-8")
        ]
        self.assertEqual(offenders, [], f"Em-dash found in: {offenders}")

    def test_review_rules_json_valid(self) -> None:
        rules_path = REPO_ROOT / "docs" / "agents" / "review-rules.json"
        self.assertTrue(rules_path.is_file(), "Missing docs/agents/review-rules.json")
        data = json.loads(rules_path.read_text(encoding="utf-8"))
        self.assertIsInstance(data, dict)
        unknown = set(data.keys()) - ALLOWED_REVIEW_RULE_KEYS
        self.assertEqual(unknown, set(), f"Unknown keys in review-rules.json: {unknown}")
        checks = data.get("checks", [])
        self.assertIsInstance(checks, list)
        self.assertTrue(all(isinstance(c, str) and c.strip() for c in checks))

    def test_readme_catalog_covers_all_skills(self) -> None:
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        missing = [
            sdir.name
            for sdir in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
            if f"skills/{sdir.name}/SKILL.md" not in readme
        ]
        self.assertEqual(missing, [], f"Skills missing from README.md: {missing}")


if __name__ == "__main__":
    unittest.main()
