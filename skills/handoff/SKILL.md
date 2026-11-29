---
name: handoff
description: Save an execution checkpoint (or safely pause work) with next action, state, and evidence for a fresh session.
disable-model-invocation: true
---

# Handoff and Safe Pause

Write a self-contained checkpoint so a fresh session can resume without the prior conversation. Also covers safely pausing mid-task before leaving or hitting a context limit.

## 1. Recover continuation boundary

Identify the task, current phase, approved scope, authorization limits, next concrete action, and final acceptance source. If pausing mid-task, record any running background processes or temporary artifacts the next session must find or stop, and leave external systems unchanged unless an external update was explicitly requested.

## 2. Inspect relevant state

Read any existing handoff before replacing it. For a Git repo, check `git status --short --branch`, `git rev-parse HEAD`, and `git diff --stat HEAD`. Gather only verification results and task state that affect continuation.

## 3. Write the checkpoint

Write to the agreed path or `HANDOFF.md` at the repo root using compact Markdown (`field: value` bullets; redact all secrets/keys/PII):

- **Resume (required):** `task`, `workspace` (absolute path), `snapshot` (timestamp with timezone, branch, HEAD, dirty state), `phase`, `authorization` (granted permissions and pending approval gates), `next_action`, `required_inputs` (exact files/skills to load including `session-pickup`), `done_when` (completion for the next action), `stop_when` (safety/approval blockers).
- **Retained context (optional):** Non-obvious rationale, failed approaches, active background processes/temp artifacts, or blockers not visible from live files.
- **Evidence and gaps (required):** Checks run (command, result, covered revision) vs required checks not yet run.
- **Remaining work (required):** Remaining obligations in dependency order plus the overall task completion criterion.
- **Sources (optional):** Conditional later inputs (e.g., `show-me-your-work` log).

## 4. Verify consumer usability

Re-read the written checkpoint to confirm a fresh agent can locate the workspace, next action, authorization, required inputs, and gaps without prior chat context.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery). At the human boundary, confirm the file path briefly.

Completion: the checkpoint exists, passes the fresh-reader check, and leaves external systems untouched unless authorized.
