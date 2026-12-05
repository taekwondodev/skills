# Sizing Examples

Reference for `Ground, size, and check clarity` in [dev-cycle](../SKILL.md). Read when the sizing table alone does not settle the size.

## Small

- Changing one error handler (retry to suspend, logged pass-through): one behavior, reversible, nothing persisted.
- Adjusting a threshold, timeout, or label in one file.
- Fixing a localized formatting or validation bug with clear expected output and no contract change.

## Medium

- Comparing two implementations of one behavior with no persisted/external contract: use [prototype](../../prototype/SKILL.md) and prove per [Proportional proof](../../principles/references/verification-and-debugging.md#proportional-proof).
- One feature touching several modules in one bounded context.
- Changing an internal contract consumed by other modules in the same repository (add [blast-radius](../../blast-radius/SKILL.md)).
- A focused high-risk boundary change (such as a persisted format, security/trust boundary, external contract, or moving work across threads, actors, or queues) that fits one reviewable unit and session.

## Large

- A new bounded context or multi-subsystem architecture replacement spanning multiple vertical reviewable slices (**Large + Clear**).
- Multi-session scope with unresolved uncertainty (port, product-shape redesign): route to [wayfinder](../../wayfinder/SKILL.md) after user agreement (**Large + Fog**).

## Signals that do not raise size to Large

- The change feels architecturally important or has a long issue discussion.
- Touching a high-risk boundary within one clean reviewable unit (routes to Medium per [dev-cycle](../SKILL.md), not Large).
- A diagram, ADR, or extra verification tool could be built (extra apparatus is a separate user decision).
