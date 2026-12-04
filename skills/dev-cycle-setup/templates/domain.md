# Domain Docs

How dev-cycle skills consume this repo's domain documentation.

## Layout

- **Single-context (default):** `GLOSSARY.md` at the repo root and ADRs in `docs/adr/`.
- **Multi-context (monorepos with `GLOSSARY-MAP.md`):** root `GLOSSARY-MAP.md` pointing to per-context `GLOSSARY.md` files, with system-wide ADRs in `docs/adr/` and context ADRs in `src/<context>/docs/adr/`.

If these files do not exist yet, proceed silently without flagging them; `/domain-modeling` creates them lazily when terms or qualifying decisions arise.

## Consumer rules

- Read `GLOSSARY.md` (or relevant contexts from `GLOSSARY-MAP.md`) and relevant ADRs when touching domain concepts.
- Use glossary terms consistently for non-obvious domain distinctions across issues, specs, tickets, and tests; avoid synonyms listed under `_Avoid_`.
- Surface contradictions against an existing ADR explicitly rather than overriding silently (for example: *Contradicts ADR-0007 (event-sourced orders). Worth reopening because...*).
