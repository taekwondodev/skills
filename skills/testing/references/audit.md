# Test Audit

Procedure for auditing existing tests or a [change audit](#change-audit) of tests added or modified by a diff. Optimize for confidence, not deletion count.

## Change audit

When a diff sets the scope, evaluate every added or modified test against the approved contract and [Proportion](../SKILL.md#proportion-and-tooling). Give each test a verdict (`keep`, `repair`, or `delete`) using the retention bar below.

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
- Run the owner and sibling suites after edits.
- **Mutation spot-check (proportional):** For high-risk contracts (persisted data, security, public API) or when uncertain whether a remaining keeper actually guards a deleted test's behavior, make one deliberate production mutation, confirm the keeper fails, and revert. Skip per-test mutation loops for obviously redundant low-risk tests.
- Report test/production changes, retained false positives, and remaining candidates.
