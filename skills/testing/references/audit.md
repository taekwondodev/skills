# Test Audit

Procedure for a [change audit](#change-audit) of added or modified tests during `code-review`, or a [suite sweep](#suite-sweep) of an existing test suite. Optimize for confidence, not deletion count.

## Change audit

Invoked by `code-review`'s `testing` axis whenever test files are added or modified. Always audit every added or modified test against the approved contract, [Proportion](../SKILL.md#proportion-and-tooling), and [Anti-patterns to avoid](../SKILL.md#anti-patterns-to-avoid).

### Checks and severity

Classify findings for `code-review` (`testing` axis):

- **`hard` (blocking):**
  - **Fake or invalid proof:** assertion-free or overpromising test, tautological expectation (recomputed using the code under test), wrong negative control, self-graded expectation contradicting the pre-implementation contract, or behavior-implementing mock fabricating the unit's core logic.
  - **Flaky or unreliable:** uncontrolled wall-clock sleeps, ordering assumptions, shared mutable ports or paths, or any failure under repeated or shuffled execution.
  - **Production leakage:** test-only flags, branches, or hooks affecting production runtime behavior.
- **`smell` (fix in the reviewed diff or dismiss with a concrete reason):**
  - **Implementation coupling:** mocking internal collaborators, calling private internals, or brittle assertions tied to implementation shape.
  - **Proportion and duplication:** duplicate owner test (already covered by an existing boundary fixture), one-test-per-branch inflation where a table or property test fits, or a script/harness over-tested past a smoke check.
  - **Dead test-only seam:** leftover test-only export or helper unlocked by a refactor or deletion.

### Verification

- **Stability check (always on added or modified tests, bounded by speed):** re-run only the added or modified test targets before closing (3-5 runs or runner repeat/shuffle/race flags for fast unit/integration tests; 2 runs or wait/isolation inspection with explicit limit for slow E2E/TUI tests). Any intermittent failure is `hard`; load [flaky.md](flaky.md) to diagnose and repair.
- **Mutation spot-check (proportional):** make one deliberate production mutation only on high-risk contracts (security, persistence, public API) or when an assertion's failure power is uncertain, confirm failure, and revert.

## Suite sweep

Explicit sweep of an existing test suite invoked via `/testing`. Give each candidate a verdict (`keep`, `repair`, or `delete`); any flaky test gets `repair`, never `keep`.

### Discovery (read-only)

Partition broad sweeps by production ownership. For each candidate, inspect the test, its production owner, overlapping tests, and any runner/driver consuming its output. Prefer high-confidence candidates over speculative inventories.

Record for each deletion/repair candidate:
- test name and location;
- failure mode it detects today;
- remaining stronger owner test (name and location), or why none is needed;
- any dead test-only seam unlocked by deletion.

### Retention bar

Keep tests that independently enforce a public API, protocol, config, storage, security, platform, default, release, or architecture contract, observable ordering, or a credible regression. Static or slow is not a deletion reason. A failing baseline test is a potential product bug; reproduce before removing.

### Edit shape and proof

- Apply one coherent batch per owner boundary; remove unlocked test-only seams instead of keeping dead aliases.
- **Stability check (before mutation):** Run added, modified, and repaired tests repeatedly before any mutation check so a flaky test cannot pass as a killed mutant. Use the runner's repeat, order-shuffle, parallel, or race flags when available, or a bounded repeat loop otherwise (e.g. 10 runs for fast unit/integration tests; 2-3 runs plus wait and isolation inspection for slow E2E tests). Any failure blocks `keep` even if a rerun passes; load [flaky.md](flaky.md) to diagnose and repair it.
- Run the owner and sibling suites after edits.
- **Mutation spot-check (proportional):** For high-risk contracts (persisted data, security, public API) or when uncertain whether a remaining keeper actually guards a deleted test's behavior, make one deliberate production mutation, confirm the keeper fails, and revert. Skip per-test mutation loops for obviously redundant low-risk tests.
- Report test/production changes, stability and mutation check results (including any runner limits), retained false positives, and remaining candidates.
