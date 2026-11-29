# Closing Pass

Each unit gets one full review and, if fixes for blockers change the reviewed artifact, one closing pass checking only the original blockers and the fix diff. Units reviewed inline close inline. Smell-only edits with zero original blockers close inline once affected checks pass, unless the edit alters behavior or contracts or triggers [risk-gate.md](risk-gate.md). New behavior starts a new unit.

## Assign

Before applying fixes to an uncommitted working tree, capture the reviewed snapshot (for example, a `git stash create` tree SHA or saved patch) so the fix-only diff is computable; if unavailable, pass the modified hunks and files explicitly.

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
