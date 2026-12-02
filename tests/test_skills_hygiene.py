from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = REPO_ROOT / "skills"
ALLOWED_REVIEW_RULE_KEYS = {
    "checks",
    "ignore_rules",
    "ignore_paths",
    "add_path_rules",
    "add_diff_rules",
}

MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)\s]+)\)")
FENCE_RE = re.compile(r"```.*?```", re.DOTALL)


def strip_fenced_code(text: str) -> str:
    return FENCE_RE.sub("", text)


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
        broken: list[str] = []
        for md in md_files:
            body = strip_fenced_code(md.read_text(encoding="utf-8"))
            for match in MD_LINK_RE.finditer(body):
                raw_target = match.group(1)
                if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                rel_path = raw_target.split("#", 1)[0]
                if not rel_path:
                    continue
                target = (md.parent / rel_path).resolve()
                if not target.exists():
                    broken.append(f"{md.relative_to(REPO_ROOT)} -> {raw_target}")
        self.assertEqual(broken, [], f"Broken relative links:\n" + "\n".join(broken))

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
