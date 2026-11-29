---
name: show-me-your-work
description: Record a concise decision and evidence log during long-running or unattended work.
disable-model-invocation: true
---

# Show Me Your Work

Keep a lightweight, reviewable decision trail for long-running, autonomous, or experiment-heavy tasks. Default to a local TSV file unless the user requests a committed or tracker artifact.

## Format

One tab-separated row per decision or experiment:

```text
id	what	why	evidence	result
```

For measurement iterations, include hypothesis, change, before, after, check status, and verdict.

## Procedure

1. Create a small local log file and append a row for each meaningful decision, hypothesis, or attempt.
2. Link bulky outputs by path, command, or URL rather than pasting raw dumps; keep secrets out.
3. Read prior rows before making dependent choices.
4. Keep local by default; commit only if the trail must outlive the session.

For an agent-facing handoff, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) returning the log path (not a replay of every row).

Completion: each row records reason, linked evidence, and observed result, clearly separating decisions from observations.
