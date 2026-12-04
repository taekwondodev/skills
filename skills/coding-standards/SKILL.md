---
name: coding-standards
description: Resolve coding-policy, dependency, or external API choices from verified evidence.
disable-model-invocation: true
---

# Coding Standards and Dependencies

Resolve an explicit coding-policy, dependency, or API choice from existing project conventions, toolchain, approved behavior, and security/compatibility constraints.

## Coding policy

Identify the concrete problem a rule solves and distinguish binding project requirements from design heuristics. Load only the relevant reference from [principles](../principles/SKILL.md):
- Types, boundaries, and security defaults: [types-and-boundaries.md](../principles/references/types-and-boundaries.md)
- Readability, subtraction, and style vs runtime cost: [scope-and-readability.md](../principles/references/scope-and-readability.md)
- Internal API replacement and migrations: [migrations-and-concurrency.md](../principles/references/migrations-and-concurrency.md)
- Mechanical enforcement and tooling: [automation-and-autonomy.md](../principles/references/automation-and-autonomy.md)

Encode approved checkable rules in executable types, lint/policy rules, or tests and delete superseded prose checklists; keep a single prose owner only for rules that require judgment.

## Dependencies and APIs

Prefer the standard library or an existing dependency unless a new one delivers a substantial capability, performance, or complexity win.

Use [investigation](../investigation/SKILL.md) for current versions, official docs, maintenance health, security advisories, and license compatibility. Compare viable options against constraints (including migration and runtime cost), recommend one option, and escalate policy, dependency, compatibility, or security changes for user approval before adopting.

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence). A recommendation is not authorization to change project policy or dependencies.

Completion: the recommended choice, verified evidence, tradeoffs, owner, and required approvals are explicit.
