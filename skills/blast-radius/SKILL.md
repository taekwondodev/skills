---
name: blast-radius
description: Trace affected callers, consumers, and contracts beyond the immediate diff.
disable-model-invocation: true
---

# Blast Radius

Identify affected callers and broken assumptions beyond the immediate diff using real repository searches and proportional checks.

## Procedure

1. Identify the changed symbol, contract, data shape, or behavior.
2. Search all callers, implementers, serializers, migrations, fixtures, docs, and external boundaries.
3. Classify each consumer by confirmed impact vs plausible risk and likely failure mode.
4. Select the smallest check against the real artifact for material runtime assumptions per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof).

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence).

Completion: every listed consumer comes from an actual search, material assumptions are verified or explicitly marked unproven, and confirmed impact is separated from plausible risk.
