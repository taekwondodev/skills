# Migrations, Verification Units, and Concurrency

## Migrate Callers and Converge

When replacing an internal API or executing a planned rewrite where no external callers depend on backward compatibility, converge directly on the target architecture instead of preserving throwaway compatibility layers.

- Inventory callers, migrate them, and delete the legacy API in the same refactor wave.
- Treat temporary adapters as exceptional and time-boxed, never default architecture.
- Update tests to assert the new contract and delete tests that only pin pre-refactor internals.
- **Reconciliation with incremental checks:** For planned multi-phase migrations with explicit phase boundaries, scoped, reversible intermediate breakage is acceptable inside a phase as long as actively touched areas keep high-signal checks and full static plus runtime verification runs at completion.

## Sequence Verifiable Units

Outside a planned multi-phase migration that explicitly allows intermediate breakage, order multi-step work into small units that each end in a checkable state.

- Bracket manual sweeps: known-good state, one logical unit, run the check, then advance.
- **Deterministic tool sweeps may batch:** When a deterministic codemod or formatter applies uniform mechanical edits, apply the batch and verify once rather than running N serial build loops.
- Order commits and PRs so the sequence proves itself: failing test then fix, subtraction then reshape, baseline then treatment.

## Make Operations Idempotent

Design state-changing commands, lifecycle steps, and processing loops to converge to the same end state across crashes, restarts, and retries.

- Derive each step from live state, not from what a prior run intended to do: inspect current state, compute the delta, apply only the difference.
- Make every intermediate artifact (locks, temp files, partial records, claimed jobs) recognizable as stale from durable evidence. Write to a temp path and rename atomically into place.
- **Test:** What happens if this runs twice, or crashes at any step? Add reconciliation wherever the outcome depends on leftover state.

## Separate Before Serializing Shared State

When concurrent actors might write to the same file, branch, key, or state object, eliminate sharing first.

- Give each actor its own file, key, branch, or directory and merge only on read. Two workers updating different fields of one `state.json` is still shared mutation.
- Serialize structurally (single writer, lockfile, atomic CAS, sequential phase) only when a single shared write target is a real invariant. Prose instructions are not concurrency control.
