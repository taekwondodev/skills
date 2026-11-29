---
name: prototype
description: Build a small disposable experiment to settle a technical or behavioral fork empirically.
disable-model-invocation: true
---

# Prototype

Build a small disposable experiment when running real code resolves a technical or UX fork faster than discussion. A prototype supplies evidence; it does not settle product scope or silently ship as production code. (For parallel independent architecture comparisons, use [arena](../arena/SKILL.md).)

## Procedure

1. State the question and the concrete observation that will distinguish options.
2. Define the smallest useful input, output, and check.
3. Build minimal disposable code (distinct implementations if comparing technical approaches).
4. Run the same check across options and record behavior, complexity, failure modes, and measurements.
5. Keep prototype code isolated/disposable unless the user explicitly asks to retain it.

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence).

Completion: what was learned, what stays open, and any retained prototype paths are explicitly stated.
