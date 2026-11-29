---
name: domain-modeling
description: Sharpen project domain terminology in GLOSSARY.md and record architectural decisions (ADRs).
disable-model-invocation: true
---

# Domain Modeling

Actively sharpen domain terminology, challenge overloaded terms, and record settled glossary entries and ADRs. (Merely reading `GLOSSARY.md` for vocabulary needs no skill.) Follow `writing-for-agents` prose rules when authoring entries.

## Layout

1. If `docs/agents/domain.md` exists, use the layout it specifies (single-context: root `GLOSSARY.md` + `docs/adr/`; multi-context: root `GLOSSARY-MAP.md` pointing to per-context files).
2. Otherwise infer from existing files: `GLOSSARY-MAP.md` -> multi-context; otherwise single-context.
3. Create `GLOSSARY.md` or `docs/adr/` lazily only when writing the first entry.

## Procedure

- **Challenge conflicts and fuzzy terms:** Call out terms that clash with `GLOSSARY.md` or overload two distinct concepts, and settle one canonical term.
- **Cross-reference code:** Check whether existing code agrees with stated domain rules; surface mismatches explicitly. Use [architect](../architect/SKILL.md) only if module ownership is genuinely unsettled.
- **Update `GLOSSARY.md` inline:** Follow [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md). Keep implementation details, specs, and scratch notes out of the glossary.
- **Write ADRs sparingly:** Apply the placement and necessity gate in [ADR-FORMAT.md](ADR-FORMAT.md) before creating or updating an ADR.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).

Completion: settled terms or ADRs are written in the repo's layout (or a justified no-op is reported), with unresolved domain questions kept explicit.
