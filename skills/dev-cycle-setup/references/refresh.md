# Refreshing Existing Agent Context

Load from [dev-cycle-setup](../SKILL.md) only when `AGENTS.md` or `docs/agents/` already exists.

## Scope boundary

Audit the agent-context owners (`AGENTS.md`, `docs/agents/*`, and domain docs `GLOSSARY.md` / `GLOSSARY-MAP.md` + `docs/adr/`), plus any existing architecture or decision index (such as `docs/ARCHITECTURE.md`) and technical `docs/*.md` without scaffolding them by default.

- Leave community and product files (`README.md`, `SECURITY.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`) untouched except to verify `#anchor` targets when `AGENTS.md` links into them.

## Audit checks

1. **Skill-contract drift:** Compare `docs/agents/*` and `AGENTS.md` against current skill paths and templates. Flag broken or outdated skill/reference pointers (such as moved or renamed skill references), stale `docs/agents/review-rules.json` commands, new tests/CI, changed default branches, or outdated tracker/label sections. Check standard project manifests and `docs/agents/review-rules.json` before flagging missing verification commands in `AGENTS.md`. When `docs/` or `docs/adr/` exists, also check ADR-index completeness (if a decision index exists) and whether a relative-link / ADR-index doc-integrity check is wired.
2. **Shadow context files:** Look for non-standard files overlapping agent context (such as an alternate root glossary file duplicating `GLOSSARY.md`, or a repo-local doc-governance file duplicating `writing-for-agents`). Before proposing any rename, merge, or deletion, search non-doc files (`src/`, `scripts/`, `tests/`, CI workflows) for references to that path and report any code or script dependencies.
3. **`AGENTS.md` and doc structural health:** Audit structurally (without a hard line cap) against [audit.md](../../writing-for-agents/references/audit.md#checks) and [audit.md#placement](../../writing-for-agents/references/audit.md#placement):
   - Accept compact reference maps (reserving conditional triggers for counter-default traps); flag verbose trigger tables and boilerplate subsections repeating conventional `docs/agents/*` paths or default layouts.
   - Flag any link/anchor, placement, or smell defect defined in `audit.md` while preserving high-lift subsystem ownership maps and decision indexes.

## Present and confirm

Batch drift findings, proposed renames/merges/removals (with code-reference check results), and minimal diffs into `dev-cycle-setup` steps 2 and 3. Never rename, merge, or delete existing files without user confirmation.
