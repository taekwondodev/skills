---
name: forensics
description: Diagnose live runtime symptoms or supplied profiles, traces, heap snapshots, and spindumps.
disable-model-invocation: true
---

# Forensics

Diagnose runtime defects (leaks, CPU spin, stalls, scheduling bugs) from real runtime signals or supplied artifacts.

## Entry mode

- **Live symptom:** Capture the matching live signal on the real surface with minimal instrumentation.
- **Supplied artifact:** Analyze the provided profile, trace, heap snapshot, or spindump directly instead of substituting a fresh run; transform large datasets into a queryable summary before deep reading, and compare paired captures when available.

## Procedure

1. Isolate the smoking gun: hot frames, retainer chain, blocked thread, or unexpected event loop.
2. Confirm the mechanism with a focused check when practical.
3. Map the finding to exact source file, symbol, and line.
4. State whether the mechanism is confirmed or the strongest artifact-supported hypothesis.
5. **Scope boundary:** If the user only asked for diagnosis, return the diagnosis without editing code. If the user asked to diagnose and fix, proceed directly into the appropriate fix path without requiring a second request.

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence).

Completion: the artifact or captured signal, reduced finding, source mapping, and confidence level are recorded.
