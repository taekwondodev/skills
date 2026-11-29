---
name: architect
description: Design types, signatures, ownership, and module boundaries before writing code.
disable-model-invocation: true
---

# Architect

Before writing code for an unsettled design, trace every system the change touches and design clear types, signatures, and module boundaries where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching when workarounds repeat.

- When a shape is genuinely contested or ambiguous, sketch two structurally distinct options and record the concrete reason for selecting the winner. Skip inventing a strawman alternative when one clean shape clearly fits the codebase.
- For a large or high-stakes contested design, run [arena](../arena/SKILL.md) and adopt its synthesis.

For an agent-facing return, use the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).

Completion: the selected sketch exists as readable types and signatures (with rejected alternatives explained when compared).
