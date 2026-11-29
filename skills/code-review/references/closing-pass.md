# Closing Pass

Each unit gets one full review and, if fixes change the reviewed artifact, one closing pass checking only the original blockers and the fix diff. Units reviewed inline close inline. New behavior starts a new unit.

## Assign

Give the closing reviewer the original blocking findings, the diff from reviewed snapshot to fixed snapshot, this file, and [result-contract.md](result-contract.md). Record the pass state in the task record or handoff so resumed sessions do not restart from scratch.

## Verify

- **Spec / Adversarial:** closed when the recorded trigger/case no longer produces the defect.
- **Standards:** closed when the cited rule holds on the cited hunk.
- Admit new findings only on lines touched by the fix that meet the [blocking threshold](result-contract.md#blocking-threshold). Note any issue spotted in untouched code as a nonblocking limit.
- Run [risk-gate.md](risk-gate.md) only for risks introduced by the fix itself.
- Return only the checked axes per [result-contract.md](result-contract.md), omitting closed findings.

## After the pass and repeated counterexamples

- Another review pass on the same unit requires an explicit user request. Prove any post-pass fix with a before/after check. If a blocker remains unresolved, present the remaining limit and recommend: fix further, accept, or revert.
- **Repeated counterexample:** if a second blocking counterexample hits the same property, stop patching single cases. Choose a structural fix or generated/exhaustive check via [selection.md](../../formal-verification/references/selection.md) and retain confirmed counterexamples as regressions.

Completion: every blocker is closed with verified evidence or decided by the user, and the final verified revision is recorded.
