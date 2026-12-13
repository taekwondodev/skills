---
name: architect
description: Design types, signatures, ownership, and module boundaries before writing code.
disable-model-invocation: true
---

# Architect

Before writing code for an unsettled design, trace every system the change touches and design clear types, signatures, and module boundaries where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching when workarounds repeat.

- When introducing a new multi-file subsystem or bounded context, load [Minimize Reader Load](../principles/references/scope-and-readability.md#minimize-reader-load) to evaluate physical directory boundaries and optional public entrypoints. Surface any repository build, path-resolution, or lint constraints that assume a flat layout in the design sketch (or `dev-cycle` Alignment Brief) instead of working around them with filename prefixes.
- When a shape is genuinely contested or ambiguous, sketch two structurally distinct options and record the concrete reason for selecting the winner. Skip inventing a strawman alternative when one clean shape clearly fits the codebase.
- For a large or high-stakes contested design, run [arena](../arena/SKILL.md) and adopt its synthesis.

For an agent-facing return, use the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).

Completion: the selected sketch exists as readable types and signatures (with rejected alternatives explained when compared).
