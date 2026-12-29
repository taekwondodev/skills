# Working Through a Wayfinder Map

Load when resuming an existing `wayfinder:map` issue (by number or URL). Expect other sessions or parallel workers may edit the tracker concurrently.

## Procedure

1. **Read the map index** (low-resolution view; do not preload every child ticket body).
2. **Select and claim a ticket:** Use the user's named ticket, or query the live unblocked, unclaimed frontier and pick the first ticket in map order. Claim it by assigning it before doing work.
3. **Resolve the active ticket:** Respect `## Decisions so far` and prior conversation context; fetch related closed ticket bodies only when needed. Apply the ticket type's workflow (`investigation`, direct proposal or `grilling` for `wayfinder:decision` per [wayfinder](../SKILL.md), `perf`, or `Prerequisite`) without re-asking settled choices.
4. **Record resolution:** Post the answer as a comment on the ticket, close it, and append a one-line gist with a titled link to the map's `## Decisions so far`.
5. **Update the frontier and fog:**
   - Graduate newly sharp areas from `Not yet specified` into child tickets (create then wire blockers).
   - If a ticket turns out beyond the destination, close it and add a one-line reason in `## Out of scope` (not `Decisions so far`).
   - Update or close tickets invalidated by the decision.
6. **Pace by context budget:** Stop after resolving the active ticket when context is heavy or the next ticket needs a fresh session (use [handoff](../../handoff/SKILL.md) if mid-work); continue directly if the ticket was quick and the user wants to resolve another.
7. **Complete and hand off:** When all child tickets are closed and `Not yet specified` is empty, tell the user the map is complete and ready for `/project-design` (when the map settled project principles, measurable goals, or non-goals) or `/to-spec` (for a feature or subsystem spec); do not auto-publish or jump directly to `/implement` unless the resolved map is trivial enough that one ticket already is the spec.

Completion: claimed ticket is resolved (or handed off cleanly), map index and frontier are updated, and completion handoff is surfaced when no open tickets or fog remain.
