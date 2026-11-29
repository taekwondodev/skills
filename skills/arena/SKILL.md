---
name: arena
description: Compare independent candidate solutions in parallel and synthesize the strongest shape.
disable-model-invocation: true
---

# Arena

Use for genuinely contested architecture or implementation choices where independent exploration beats single-thread design. Skip for deterministic mechanical edits or straightforward changes.

## Procedure

1. Define the decision, constraints, caller surface, verification criteria, and write boundaries.
2. Pick the candidate count (at least 2 structurally distinct approaches).
3. Launch one subagent per candidate in parallel, each with the same grounded context, isolated write worktrees (if writing code), and the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).
4. Inspect each candidate's actual artifacts directly (never trust self-reports).
5. Compare candidates on behavior, domain fit, ownership, public surface, reader load, invalid states, security, complexity, migration risk, and verification cost.
6. Choose one base and graft only justified parts from others; never average incompatible designs.

If independent delegation is unavailable, report that limit explicitly instead of pretending same-context alternatives are independent.

For an agent-facing return, use the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).

Completion: the selected base, any grafts, and concrete rejection reasons for other candidates are recorded without unintended repository changes.
