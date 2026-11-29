# Residual-Risk Gate

Decides whether independent Adversarial review is needed based on failure reach, impact, and current evidence. A direct request for adversarial review always runs it.

## Decide

1. **List candidate failures** on changed lines (including consumer impact). For each, note trigger (normal use vs crafted/crash), reach (local unit vs repo vs users/stored data/external systems), persistence, reversibility, and existing detection.
2. **Classify significance:**
   - **Significant:** normal use reaches it and its impact touches stored data, external systems, outlives the run, or needs repair beyond a code fix; OR any security breach or irreversible data loss under any trigger.
   - **Not significant:** local, reversible, or display-only failures. Do not require Adversarial review.
3. **Match against current evidence** (including maintained verification in `docs/agents/delivery.md`). Evidence counts only when it exercises the changed condition and corresponds to current code per [formal-verification](../../formal-verification/SKILL.md#3-maintain-correspondence).
4. **Pick the cheapest closure for each significant failure:**
   - Covered by current evidence -> cite it and skip Adversarial review.
   - Open domain property (parsers, state machines, event orderings) -> require a property/exhaustive check.
   - Settled by a runnable probe -> run the probe and record its output.
   - Otherwise -> require [adversarial.md](adversarial.md) with explicit claims to challenge.

Skip independent Adversarial review when no failure is significant or current evidence covers all of them. Ignore diff size alone, gut feel, or unchecked tool presence.

### Key edge cases
- **Crafted permissions bypass:** significant despite non-normal trigger; requires evidence covering that path.
- **External file format change:** probe named importers if runnable; otherwise run independent adversarial inspection.
- **Stale passing proof from prior code:** treat as unverified until correspondence is confirmed.

## Return and resolve

Return the `adversarial` axis under [result-contract.md](result-contract.md):
- **Skip:** `coverage: skipped`, naming who assessed it, the checked revision/diff identity, rationale, and supporting evidence.
- **Pending:** `coverage: partial`, listing one open limit per significant failure (trigger, consequence, claim to challenge, and closure method). Missing evidence about a significant failure stays `partial`, never `skipped`.

The coordinator resolves pending claims by running named probes, adding required property checks via [selection.md](../../formal-verification/references/selection.md), or dispatching [adversarial.md](adversarial.md) with only the remaining open claims.

Completion: disposition is backed by cited evidence, and every open claim names the check or decision needed to close it.
