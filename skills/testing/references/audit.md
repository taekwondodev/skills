# Test Audit

Procedure for a [change audit](#change-audit) of added or modified tests during `code-review`, or a [suite sweep](#suite-sweep) of an existing test suite. Optimize for confidence, not deletion count.

## Change audit

Invoked by `code-review`'s `testing` axis whenever test files are added or modified. Audit every added or modified test against the approved contract, [Proportion](../SKILL.md#proportion-and-tooling), and [Anti-patterns to avoid](../SKILL.md#anti-patterns-to-avoid), mapping findings to `code-review` severity:

- **`hard` (blocking):**
  - Invalid proof (`Assertion-free / overpromising`, `Tautological`, `Wrong negative control`, `Self-graded`, `Behavior-implementing mock` per [Anti-patterns to avoid](../SKILL.md#anti-patterns-to-avoid)).
  - Unreliability (`Flaky`, or any failure under the stability check below).
  - Production leakage (test-only flags, branches, or hooks affecting production runtime).
- **`smell` (fix in the reviewed diff or dismiss with a concrete reason):**
  - `Implementation-coupled`, `Duplicate owner`, unlocked `Test-only seam`, or disproportionate test inflation per [Proportion](../SKILL.md#proportion-and-tooling).

Apply [Verification](#verification) below to the added or modified test targets before closing.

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

Keep tests that independently enforce a public API, protocol, config, storage, security, platform, default, release, architecture, or repo-invariant policy/doc-integrity contract, observable ordering, or a credible regression. Static or slow is not a deletion reason. A failing baseline test is a potential product bug; reproduce before removing.

### Edit shape

Apply one coherent batch per owner boundary, removing unlocked test-only seams instead of keeping dead aliases. Run the owner and sibling suites after edits, then apply [Verification](#verification) below and report test/production changes, check results (including runner limits), retained false positives, and remaining candidates.

## Verification

- **Stability check (always before any mutation check):** Re-run added, modified, or repaired test targets using the runner's repeat, order-shuffle, parallel, or race flags when available, or a bounded repeat loop otherwise: 3-5 runs (change audit) or 10 runs (suite sweep) for fast unit/integration tests; 2-3 runs plus wait and isolation inspection (noting any runtime limit) for slow E2E/TUI tests. Any failure blocks `keep` and is `hard` in `code-review` even if a rerun passes; load [flaky.md](flaky.md) to diagnose and repair.
- **Mutation spot-check (proportional):** For high-risk contracts (persisted data, security, public API) or when uncertain whether an assertion or remaining keeper catches a regression, make one deliberate production mutation, confirm failure, and revert. Skip per-test mutation loops for obviously redundant low-risk tests.
