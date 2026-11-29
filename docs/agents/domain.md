# Domain Docs

How dev-cycle skills consume this repo's domain documentation.

## Layout

This repo uses a single-context layout: `GLOSSARY.md` at the repo root and ADRs in `docs/adr/`. If these files do not exist yet, proceed silently without flagging them; `/domain-modeling` creates them lazily when terms or qualifying decisions arise.

## Consumer rules

- Read `GLOSSARY.md` (and relevant ADRs in `docs/adr/`) when touching domain concepts.
- Use glossary terms consistently across issues, specs, tickets, and tests; avoid synonyms listed under `_Avoid_`.
- Surface contradictions against an existing ADR explicitly rather than overriding silently (for example: *Contradicts ADR-0007 (event-sourced orders). Worth reopening because...*).
