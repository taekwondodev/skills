# Closing Pass

Each unit gets one full review and, if fixes for blockers change the reviewed artifact, one closing pass checking only the original blockers and the fix diff. Units reviewed inline close inline. Smell-only edits with zero original blockers close inline once affected checks pass, unless the edit alters behavior or contracts or triggers [risk-gate.md](risk-gate.md). New behavior starts a new unit.

## Assign

After applying fixes to an uncommitted working tree, run `python3 <skill-dir>/scripts/review_gate.py fix-diff` to compute the exact diff from the pinned reviewed snapshot to the fixed tree (falling back to modified hunks/files if no snapshot was saved). Then re-run `python3 <skill-dir>/scripts/review_gate.py pin` to refresh `tree_hash` and Layer 0 checks on the fixed revision.

Give the closing reviewer the original blocking findings, the fix diff, and paths to this file and [result-contract.md](result-contract.md). Record the pass state in the task record or handoff so resumed sessions do not restart from scratch.

## Verify

- **Spec / Adversarial:** closed when the recorded trigger/case no longer produces the defect.
- **Standards / Testing:** closed when the cited rule holds on the cited hunk and any repaired test passes its stability check.
- Admit new findings only on lines touched by the fix that meet the [blocking threshold](result-contract.md#blocking-threshold). Note any issue spotted in untouched code as a nonblocking limit.
- Run [risk-gate.md](risk-gate.md) only for risks introduced by the fix itself.
- Return only the checked axes per [result-contract.md](result-contract.md), omitting closed findings.

Validate the closing-pass return with `python3 <skill-dir>/scripts/review_gate.py verify --input <file-or-stdin> --closing-pass` so `/tmp/code-review/<repo-id>/receipt.json` updates to the fixed `tree_hash`.

## After the pass and recurrence

- Another review pass on the same unit requires an explicit user request. Prove any post-pass fix with a before/after check. If a blocker remains unresolved, present the remaining limit and recommend: fix further, accept, or revert.
- **Repeated counterexample:** if a second blocking counterexample hits the same property, stop patching single cases. Choose a structural fix or generated/exhaustive check per [testing](../../testing/SKILL.md#proportion-and-tooling) and retain confirmed counterexamples as regressions.
- **Repeated mechanical violation:** if the same mechanical violation recurs, add it to `### rule-proposals` per [result-contract.md](result-contract.md#format) and surface all proposals as optional follow-ups after the pass closes (never inside the fix diff).

Completion: every blocker is closed with verified evidence or decided by the user, and the final verified revision is recorded in `receipt.json`.
