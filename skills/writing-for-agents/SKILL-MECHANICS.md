# Skill Mechanics

Skill-specific rules for [writing-for-agents](SKILL.md): isolation, invocation tiers, and splitting.

## Isolation

A skill must stay interpretable in a fresh invocation from its own text plus the explicit inputs it names.

- Link to another skill or reference only as an actionable dependency: state when to load it and what it provides.
- Keep policy provenance out of the skill. Remove references that only explain where a rule originated.
- Keep owned behavior local; when another skill owns a procedure, link to it instead of restating it.
- Continuity skills (`handoff`, `session-pickup`) must state how to retrieve prior artifacts and reconcile them with live state.

## Invocation tiers

Balance permanent system-prompt cost against discovery:

1. **Always-loaded core (model-invoked):** Omit `disable-model-invocation`. Its `description` stays in every prompt, so reserve this tier for the small core that agents must autonomously discover even outside a router (e.g., `dev-cycle`, `testing`, `code-review`, `github-cli`, `writing-for-agents`). Write concise trigger branches without synonym padding.
2. **User-invoked workflows (`disable-model-invocation: true`):** Zero permanent prompt cost. Users invoke them directly by name, and routers or other skills still load them directly by relative file path when a branch needs them. Use a crisp one-line human-facing `description`.
3. **Plain references (not skills):** Shared policies, thematic principles, checklists, and output templates live under `references/` of their owning skill rather than occupying top-level skill slots.

Default new skills to `disable-model-invocation: true` unless autonomous discovery outside the router genuinely justifies permanent prompt overhead on every turn and subagent.

## Splitting

Split a skill into `SKILL.md` plus `references/*.md` when distinct phases or optional branches would bloat the entrypoint (e.g., charting vs working, opening vs landing, audit vs routine use). Split into a separate top-level skill only when users invoke it independently by name or it owns a distinct domain boundary.
