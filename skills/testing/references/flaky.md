# Flaky Test

Procedure for a test whose outcome changes across runs of unchanged code. A flaky failure is a real failure whose trigger is unknown; green reruns do not clear it.

## 1. Preserve the failure

Keep the failing output, command, and concurrent workload before rerunning.

## 2. Name the mechanism

List uncontrolled inputs the assertion touches (time, sleeps, scheduling order, shared ports/paths, concurrent load). Amplify one input at a time (repeat loop, race detector, reseed, concurrent run) until it reproduces on demand or at a measured rate. Use [Fix Root Causes](../../principles/references/verification-and-debugging.md#fix-root-causes) for the causal trace.

Completion: one sentence names the exact interleaving or uncontrolled input backed by a reproducing run (or explicitly reports it as unexplained with kept evidence).

## 3. Assign ownership and repair

- **Product bug:** the interleaving can happen in production (race, lost update, partial read). Fix the product bug.
- **Test defect:** the test assumes timing, ordering, or shared resources the product does not promise. Remove the uncontrolled input (inject clock, await observable state, isolate resources). Avoid retries, longer sleeps, or weakened tolerances.
- Fix failures owned by the current change immediately; report unrelated pre-existing failures with their mechanism and repro command.

## 4. Proof

- Re-run the amplified condition that previously failed and confirm it passes.
- For high-risk or non-obvious repairs, verify the repaired assertion catches a deliberate regression (mutate once, confirm failure, revert).
