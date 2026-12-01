# Sizing Examples

Reference for `Ground, size, and check clarity` in [dev-cycle](../SKILL.md). Read when the sizing table alone does not settle the size.

## Small

- Changing one error handler (retry to suspend, logged pass-through): one behavior, reversible, nothing persisted.
- Moving work between internal threads, actors, or queues with no external consumer (apply [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md) before writing an ADR).
- Adjusting a threshold, timeout, or label in one file.

## Medium

- Comparing two implementations of one behavior with no persisted/external contract: use [prototype](../../prototype/SKILL.md) and prove per [Proportional proof](../../principles/references/verification-and-debugging.md#proportional-proof).
- One feature touching several modules in one bounded context.
- Changing an internal contract consumed by other modules in the same repository (add [blast-radius](../../blast-radius/SKILL.md)).

## Large

- A new bounded context or persisted format/schema change.
- A security or trust boundary (permissions, signing, sandbox).
- Multi-session scope by construction (port, product-shape redesign): route to [wayfinder](../../wayfinder/SKILL.md) after user agreement.

## Signals that do not raise size

- The change feels architecturally important or has a long issue discussion.
- A diagram, ADR, or extra verification tool could be built (extra apparatus is a separate user decision).
