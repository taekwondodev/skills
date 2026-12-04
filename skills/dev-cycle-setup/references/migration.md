# Migrating Existing Agent Rules

Load from [dev-cycle-setup](../SKILL.md) only when exploration found existing repo-global agent instruction files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.hermes/`, `.cursorrules`, `.github/copilot-instructions.md`).

## Merge and classify

1. **Deduplicate and normalize:** Merge equivalent operational rules into one portable `AGENTS.md` and normalize harness-specific names (`CLAUDE.md`, `GEMINI.md`, "Claude", "Cursor") to harness-neutral wording (`AGENTS.md`, "the agent"). Leave original harness files untouched on disk.
2. **Surface contradictions:** Never resolve conflicting rules by filename or line order. Show both excerpts and ask one focused question per conflict.
3. **Filter, promote, and place (3-step funnel per [audit.md](../../writing-for-agents/references/audit.md#placement)):**
   - **Delete zero-lift prose:** drop restatements of defaults, boilerplate pointers to conventional `docs/agents/*` paths, verbose trigger tables for well-named docs, and prose duplicated by active linters or project manifests.
   - **Propose promotion of checkable invariants:** identify rules enforceable by types, custom policy/AST lints, or doc-integrity tests and propose them as confirmed follow-ups instead of keeping prose checklists (never install tools or author lint plugins without user confirmation).
   - **Place remaining non-checkable rules by owner:** keep only Level 7 content in `AGENTS.md`; route task-specific procedures to `docs/agents/`, qualifying decision rationale to `docs/adr/` ([ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md)), and non-obvious domain terms to `GLOSSARY.md` ([GLOSSARY-FORMAT.md](../../domain-modeling/GLOSSARY-FORMAT.md)).
4. Ensure every pointer in the drafted `AGENTS.md` resolves to an existing or newly created target before writing.
