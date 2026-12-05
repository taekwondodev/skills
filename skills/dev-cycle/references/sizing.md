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
- A focused persisted-format or security-boundary change that still fits one clean reviewable unit and session (keep Medium execution; `code-review` handles the high-risk adversarial gate).

## Large

- A new bounded context or multi-subsystem architecture replacement that spans 2-4 vertical reviewable slices (**Large + Clear**: Alignment Brief with proposed slices -> compact spec -> slice-by-slice `implement`/review/commit on one PR, using [handoff](../../handoff/SKILL.md) at slice boundaries if context gets heavy).
- Multi-session scope with unresolved uncertainty (port, product-shape redesign): route to [wayfinder](../../wayfinder/SKILL.md) after user agreement (**Large + Fog**).

## Signals that do not raise size

- The change feels architecturally important or has a long issue discussion.
- Touching a persisted format, security boundary, or concurrency path when the edit still fits one clean reviewable unit (that raises review rigor via `code-review`, not execution size).
- A diagram, ADR, or extra verification tool could be built (extra apparatus is a separate user decision).
