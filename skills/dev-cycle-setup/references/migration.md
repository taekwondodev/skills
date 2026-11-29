# Migrating Existing Agent Rules

Load from [dev-cycle-setup](../SKILL.md) only when exploration found existing repo-global agent instruction files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.hermes/`, `.cursorrules`, `.github/copilot-instructions.md`).

## Merge and classify

1. **Deduplicate and normalize:** Merge equivalent operational rules into one portable `AGENTS.md` and normalize harness-specific names (`CLAUDE.md`, `GEMINI.md`, "Claude", "Cursor") to harness-neutral wording (`AGENTS.md`, "the agent"). Leave original harness files untouched on disk.
2. **Surface contradictions:** Never resolve conflicting rules by filename or line order. Show both excerpts and ask one focused question per conflict.
3. **Place content by type:**
   - **Repository-wide operational rules:** keep concise in `AGENTS.md`.
   - **Task-specific procedures:** place behind conditional pointers in `docs/agents/`.
   - **Architectural decision rationale:** apply [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md) necessity and placement gates before creating or updating an ADR.
   - **Project-specific domain terms:** place in `GLOSSARY.md` following [GLOSSARY-FORMAT.md](../../domain-modeling/GLOSSARY-FORMAT.md).
4. Ensure every pointer in the drafted `AGENTS.md` resolves to an existing or newly created target before writing.
