# Refreshing Existing Agent Context

Load from [dev-cycle-setup](../SKILL.md) only when `AGENTS.md` or `docs/agents/` already exists.

## Scope boundary

Audit only the three agent-context owners: `AGENTS.md`, `docs/agents/*`, and domain docs (`GLOSSARY.md` / `GLOSSARY-MAP.md` + `docs/adr/`).

- Preserve an existing `docs/ARCHITECTURE.md` component or decision index as-is; do not scaffold one by default.
- Leave community and product files (`README.md`, `SECURITY.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `LICENSE`) untouched except to verify `#anchor` targets when `AGENTS.md` links into them.

## Audit checks

1. **Skill-contract drift:** Compare `docs/agents/*` and `AGENTS.md` against current skill paths and templates. Flag moved or renamed skill references (for example, an outdated `implement/references/delivery.md` pointer), missing canonical verification commands in `AGENTS.md`, stale `docs/agents/review-rules.json` commands, or outdated tracker/label sections.
2. **Shadow context files:** Look for non-standard files overlapping agent context (for example, `CONTEXT.md` serving as `GLOSSARY.md`, `CONVENTIONS.md`, or meta-docs like `docs/documentation.md` duplicating `writing-for-agents`). Before proposing any rename, merge, or deletion, search non-doc files (`src/`, `scripts/`, `tests/`, CI workflows) for references to that path and report any code or script dependencies.
3. **`AGENTS.md` structural health:** Check structurally (without a hard line cap) that:
   - Every pointer is conditional (`when changing X -> read Y`), not an unconditional `"read and update <doc>"` rule.
   - Every relative link and `#anchor` resolves.
   - Implementation walkthroughs and change history stay out of `AGENTS.md` per [audit.md](../../writing-for-agents/references/audit.md#placement).

## Present and confirm

Batch drift findings, proposed renames/merges/removals (with code-reference check results), and minimal diffs into `dev-cycle-setup` steps 2 and 3. Never rename, merge, or delete existing files without user confirmation.
