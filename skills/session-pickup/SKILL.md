---
name: session-pickup
description: Resume prior development work after reconciling its handoff with live repository state.
disable-model-invocation: true
---

# Session Pickup

Resume work from a prior handoff, issue, branch, or transcript. Trust live repository state over stale summaries.

## Procedure

1. **Locate and read the primary continuation artifact** (typically `HANDOFF.md`, referenced issue, or named transcript). Read only additional artifacts listed in `required_inputs` or directly relevant to the next action.
2. **Verify the working copy:** Confirm you are in the workspace holding the prior work (including uncommitted/untracked files); if it lives in another path/worktree, switch or report the required recovery before editing. Inspect `git status --short --branch`, relevant diffs, and recent commits.
3. **Reconcile and confirm:** Compare handoff claims against live state, flag any stale evidence or contradictions, confirm the task identity and authorization limits, and load the owning skill or `dev-cycle` to execute `next_action`.

For an agent-facing recovery return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) (if continuing immediately into the next phase, return that phase's result instead).

Completion: live repo state is reconciled with the handoff, stale claims are flagged, and no prior step is assumed done without evidence.
