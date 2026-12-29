# Refreshing Existing Agent Context

Load from [dev-cycle-setup](../SKILL.md) only when `AGENTS.md` or `docs/agents/` already exists.

## Scope

Audit strict-scope agent and technical docs per [audit.md#scope](../../writing-for-agents/references/audit.md#scope) without scaffolding optional docs (such as `docs/ARCHITECTURE.md`) by default. Leave `README.md` and community files untouched except to verify `#anchor` targets linked from `AGENTS.md`.

## Audit checks

1. **Skill-contract drift:** Compare `docs/agents/*` and `AGENTS.md` against current skill paths, templates, `docs/agents/review-rules.json`, tests/CI, and default branches. Flag outdated pointers, stale commands, outdated tracker/label sections, incomplete ADR indexes, or missing link/ADR doc-integrity checks when `docs/` or `docs/adr/` exists.
2. **Shadow context files:** Look for non-standard files overlapping agent context (for example, an alternate glossary or repo-local doc-governance guide). Before proposing any rename, merge, or deletion, search non-doc files (`src/`, `scripts/`, `tests/`, CI) for references to that path and report any code dependencies.
3. **Structural health:** Audit `AGENTS.md` and existing docs structurally (no hard line cap) against [audit.md#placement](../../writing-for-agents/references/audit.md#placement) and [audit.md#checks](../../writing-for-agents/references/audit.md#checks), also flagging boilerplate subsections that merely repeat conventional `docs/agents/*` paths or default layouts and stale `critical_paths` globs in `docs/agents/review-rules.json`.

## Present and confirm

Batch drift findings, proposed renames/merges/removals (with code-reference results), and minimal diffs into `dev-cycle-setup` steps 2 and 3. Never rename, merge, or delete existing files without user confirmation.
