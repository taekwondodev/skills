# Residual-Risk Gate

Decides whether independent Adversarial review is needed based on failure reach, impact, and current evidence. A direct request for adversarial review always runs it. Mechanical triggers reported by `review_gate.py pin` always require running this gate.

## Decide

1. **List candidate failures** on changed lines (including consumer impact and any rules reported in `triggered_rules`). For each, note trigger (normal use vs crafted/crash), reach (local unit vs repo vs users/stored data/external systems), persistence, reversibility, and existing detection.
2. **Classify significance:**
   - **Significant:** normal use reaches it and its impact touches stored data, external systems, outlives the run, or needs repair beyond a code fix; OR any security breach or irreversible data loss under any trigger.
   - **Not significant:** local, reversible, or display-only failures. Do not require Adversarial review.
3. **Match against current evidence.** Evidence counts only when it exercises the changed condition and matches current code. When `docs/agents/delivery.md` registers a maintained check for covered code, verify correspondence per [formal-verification](../../formal-verification/SKILL.md#3-maintain-correspondence).
4. **Pick the cheapest closure for each significant failure:**
   - Covered by current evidence -> cite it and skip Adversarial review.
   - Open domain property (parsers, state machines, event orderings) -> require a property/exhaustive check.
   - Settled by a runnable probe -> run it if executing directly; otherwise name the exact probe as a pending limit for the coordinator.
   - Otherwise -> require [adversarial.md](adversarial.md) with explicit claims to challenge.

Skip independent Adversarial review when no failure is significant or current evidence covers all of them. Ignore diff size alone, gut feel, or unchecked tool presence. When a mechanical risk trigger fired, closing `adversarial` as `skipped` requires citing a passing test or check that covers the changed path (otherwise adversarial review or an explicit user waiver is required).

## Return and resolve

Return the `adversarial` axis under [result-contract.md](result-contract.md):
- **Skip:** `coverage: skipped`, naming who assessed it, the checked revision/diff identity, rationale, and supporting evidence (including the passing test/check citation whenever a mechanical risk trigger fired).
- **Pending:** `coverage: partial`, listing one open limit per significant failure (trigger, consequence, claim to challenge, and closure method). Missing evidence about a significant failure stays `partial`, never `skipped`.

The coordinator resolves pending claims by running named probes, adding required property checks via [selection.md](../../formal-verification/references/selection.md), or dispatching [adversarial.md](adversarial.md) with only the remaining open claims.

Completion: disposition is backed by cited evidence, and every open claim names the check or decision needed to close it.
