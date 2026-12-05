---
name: testing
description: Testing strategy, expected-value sourcing, test boundaries, flaky test diagnosis, and test suite audits.
---

# Testing

Design proportional tests from pre-implementation expectations and keep test suites fast, deterministic, and decoupled from internals.

## Scope and boundaries

- Unit-test owned behavior and invariants in the modules or types that implement them.
- Exercise transport, persistence, and framework wiring through the relevant integration boundary; avoid isolated tests that only mirror forwarding or framework behavior.
- Choose tests by responsibility, not naming patterns. Never add an architectural layer solely to satisfy a test category.

## Where expected values come from

Derive expected values from an artifact written **before** implementation:

- the spec's Verification Plan;
- the ticket's or approved Alignment Brief's acceptance criteria (`AC-1..AC-N`);
- for a small change with neither, the **expected line**: one or two sentences stating observed behavior before and required behavior after, taken from the user's request or confirmed before coding. Ask only when required behavior is missing or ambiguous.

## Proportion and tooling

- Bug fix: one regression test that fails on the reproduction and passes after the fix.
- Feature: one test per specified behavior, not one per branch.
- Open-domain invariants (parsers, state machines, serialization, event orderings): prefer property, fuzz, or bounded exhaustive tests on the real implementation over piling up single-case examples, and keep uncovered bounds explicit. Running on the existing test runner is normal test work; adding a new test dependency or verifier requires user approval.
- Test code larger than the code it covers is a signal to check whether the behavior list is inflated or tests are coupled to internals.
- Throwaway scripts and harnesses that do not ship with the product get at most a single fixture smoke test. Permanent repo-invariant enforcement tools (custom policy/AST lints, doc-integrity checks) earn focused positive and negative fixture coverage.

## File structure and coverage

- Keep tests out of production builds using the project's test target convention (no inline bottom-of-file tests).
- Add security tests (OWASP surfaces) only when the change touches exposed input, untrusted data, persisted data, or a permission boundary.

## Anti-patterns to avoid

- **Implementation-coupled:** mocks internal collaborators, calls private methods, or breaks on behavior-preserving refactors.
- **Tautological:** recomputes expected values using the code under test.
- **Self-graded:** invents expected values after seeing the implementation instead of from a pre-implementation artifact.
- **Duplicate owner:** duplicates an existing boundary contract without catching a distinct risk (transport, lifecycle). Extend the owner's fixture first.
- **Test-only seam:** adds exports, flags, or hooks used only by tests.
- **Assertion-free / overpromising:** awaits behavior without asserting the claimed outcome.
- **Wrong negative control:** passes because an earlier guard rejected or an impossible state was constructed.
- **Behavior-implementing mock:** the fake supplies the ordering or result the unit under test should produce.
- **Flaky:** depends on uncontrolled wall-clock time, fixed sleeps, scheduling order, shared ports/paths, or cross-suite load. Control the input (inject clock, wait on observable state, isolate resources).

## Further guidance

- Diagnosing a flaky test: load [flaky.md](references/flaky.md).
- Auditing or pruning existing/changed tests: load [audit.md](references/audit.md).

Completion: tests prove the pre-implementation expectation at the right boundary, pass reliably, and avoid the anti-patterns above.
