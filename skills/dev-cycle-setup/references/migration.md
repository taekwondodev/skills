# Migrating Existing Agent Rules

Load from [dev-cycle-setup](../SKILL.md) only when exploration found existing repo-global agent instruction files to merge or migrate.

## Merge and classify

1. **Deduplicate and normalize:** Merge equivalent rules into one portable `AGENTS.md` using harness-neutral wording (`AGENTS.md`, "the agent"). Leave original tool-specific instruction files untouched on disk.
2. **Surface contradictions:** Never resolve conflicting rules by filename or line order. Show both excerpts and ask one focused question per conflict.
3. **Classify and place per [audit.md](../../writing-for-agents/references/audit.md#placement):**
   - Drop zero-lift prose and smells defined in [audit.md#checks](../../writing-for-agents/references/audit.md#checks) (including boilerplate pointers to conventional `docs/agents/*` paths).
   - Propose promoting checkable invariants (Levels 1-2) to types, lints, or doc-integrity tests as confirmed follow-ups rather than installing tools or authoring plugins unprompted.
   - Route remaining rules to their single owner in `audit.md#placement` (applying [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md) and [GLOSSARY-FORMAT.md](../../domain-modeling/GLOSSARY-FORMAT.md) for migrated entries).
