# Refreshing Existing Agent Context

Load from [dev-cycle-setup](../SKILL.md) only when `AGENTS.md` or `docs/agents/` already exists.

## Scope boundary

Audit only the three agent-context owners: `AGENTS.md`, `docs/agents/*`, and domain docs (`GLOSSARY.md` / `GLOSSARY-MAP.md` + `docs/adr/`).

- Preserve any existing architecture or decision index (such as `docs/ARCHITECTURE.md`) without scaffolding one by default.
- Leave community and product files (`README.md`, `SECURITY.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`) untouched except to verify `#anchor` targets when `AGENTS.md` links into them.

## Audit checks

1. **Skill-contract drift:** Compare `docs/agents/*` and `AGENTS.md` against current skill paths and templates. Flag broken or outdated skill/reference pointers (such as moved or renamed skill references), missing canonical verification commands in `AGENTS.md`, stale `docs/agents/review-rules.json` commands, new tests/CI, changed default branches, or outdated tracker/label sections.
2. **Shadow context files:** Look for non-standard files overlapping agent context (such as an alternate root glossary file duplicating `GLOSSARY.md`, or a repo-local doc-governance file duplicating `writing-for-agents`). Before proposing any rename, merge, or deletion, search non-doc files (`src/`, `scripts/`, `tests/`, CI workflows) for references to that path and report any code or script dependencies.
3. **`AGENTS.md` structural health:** Check structurally (without a hard line cap) that:
   - Every pointer is conditional (`when changing X -> read Y`), not an unconditional `"read and update <doc>"` rule.
   - Every relative link and `#anchor` resolves.
   - Implementation walkthroughs and change history stay out of `AGENTS.md` per [audit.md](../../writing-for-agents/references/audit.md#placement).

## Present and confirm

Batch drift findings, proposed renames/merges/removals (with code-reference check results), and minimal diffs into `dev-cycle-setup` steps 2 and 3. Never rename, merge, or delete existing files without user confirmation.
