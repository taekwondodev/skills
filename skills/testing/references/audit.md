# Test Audit

Procedure for auditing existing tests or a [change audit](#change-audit) of tests added or modified by a diff. Optimize for confidence, not deletion count.

## Change audit

When a diff sets the scope, evaluate every added or modified test against the approved contract, [Proportion](../SKILL.md#proportion-and-tooling), and [Anti-patterns to avoid](../SKILL.md#anti-patterns-to-avoid). Give each test a verdict (`keep`, `repair`, or `delete`) using the retention bar below; any flaky test gets `repair`, never `keep`.

## Discovery (read-only)

Partition broad sweeps by production ownership. For each candidate, inspect the test, its production owner, overlapping tests, and any runner/driver consuming its output. Prefer high-confidence candidates over speculative inventories.

Record for each deletion/repair candidate:
- test name and location;
- failure mode it detects today;
- remaining stronger owner test (name and location), or why none is needed;
- any dead test-only seam unlocked by deletion.

## Retention bar

Keep tests that independently enforce a public API, protocol, config, storage, security, platform, default, release, or architecture contract, observable ordering, or a credible regression. Static or slow is not a deletion reason. A failing baseline test is a potential product bug; reproduce before removing.

## Edit shape and proof

- Apply one coherent batch per owner boundary; remove unlocked test-only seams instead of keeping dead aliases.
- **Stability check (before mutation):** Run added, modified, and repaired tests repeatedly before any mutation check so a flaky test cannot pass as a killed mutant. Use the runner's repeat, order-shuffle, parallel, or race flags when available, or a bounded repeat loop otherwise (e.g. 10 runs for fast unit/integration tests; 2-3 runs plus wait and isolation inspection for slow E2E tests). Any failure blocks `keep` even if a rerun passes; load [flaky.md](flaky.md) to diagnose and repair it.
- Run the owner and sibling suites after edits.
- **Mutation spot-check (proportional):** For high-risk contracts (persisted data, security, public API) or when uncertain whether a remaining keeper actually guards a deleted test's behavior, make one deliberate production mutation, confirm the keeper fails, and revert. Skip per-test mutation loops for obviously redundant low-risk tests.
- Report test/production changes, stability and mutation check results (including any runner limits), retained false positives, and remaining candidates.
