---
name: investigation
description: Read-only investigation of how a subsystem works, why past decisions were made, or an unknown root cause.
disable-model-invocation: true
---

# Investigation

Answer read-only questions using inspected evidence without modifying code or external state. Pick the mode that matches the question:

- **How (current behavior):** Trace the real execution path from trigger to effect; identify ownership, data flow, and boundaries from live code.
- **Why (rationale / history):** Recover why code or a decision exists using git history, PRs/issues, ADRs, and comments. Distinguish recorded rationale from inference.
- **Unknown cause:** State hypotheses, search relevant code/docs/runtime sources (verify external library versions and APIs against official docs, never memory), and run the smallest read-only probe that distinguishes hypotheses.

## Procedure

1. State the question, mode, and scope.
2. Inspect authoritative sources directly; delegate broad multi-area research to subagents with [agent-results.md](../writing-for-agents/references/agent-results.md#evidence).
3. When a material claim depends on runtime behavior, select a minimal real check per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof).
4. Separate observed facts, rejected hypotheses, and unresolved uncertainty.

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence).

Completion: every material claim cites an inspected file:line, commit, or observed output, and open uncertainty is explicit.
