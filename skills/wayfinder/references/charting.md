# Charting a Wayfinder Map

Load when starting Wayfinder from a loose idea.

## Procedure

1. **Pin down the destination:** Use [grilling](../../grilling/SKILL.md) and [domain-modeling](../../domain-modeling/SKILL.md) (plus [architect](../../architect/SKILL.md) or [coding-standards](../../coding-standards/SKILL.md) if needed) to define what reaching the end of this map means.
2. **Surface the frontier breadth-first:** Fan out across the problem space rather than drilling deep into one branch.
   - If breadth-first grilling reveals **no multi-session fog**, do not create a map; finish settling the decisions directly in `grilling`.
   - If open decisions remain beyond a single session, pause `grilling` with its open frontier intact and chart the map from that design tree (one ticket per sharp unsettled question).
3. **Create the map issue:** Label `wayfinder:map` with `## Destination`, `## Notes`, empty `## Decisions so far`, `## Not yet specified` (unsharp fog), and `## Out of scope`.
   - **Fog vs ticket test:** Create a ticket only when you can state the question sharply now (even if blocked); keep vague areas in `Not yet specified`.
4. **Create initial child tickets and wire blockers:** Publish child issues in `docs/agents/issue-tracker.md`'s wayfinding format, then wire native `blocked_by` edges in a second pass.
5. **Dispatch parallel Research tickets:** Launch isolated [investigation](../../investigation/SKILL.md) subagents (bounded to a sensible concurrency cap, e.g. up to 5 at once) for unblocked `wayfinder:research` tickets. Verify returned evidence and record findings directly as ticket resolution comments (no throwaway git branches needed for read-only research).
6. **Confirm next step:** Report the created map, any completed research tickets, and the live unblocked frontier. Proceed to resolving HITL decision tickets only when the user is ready.

Completion: map issue, initial child tickets, and blocking edges exist in the tracker, and initial unblocked research has been dispatched or resolved.
