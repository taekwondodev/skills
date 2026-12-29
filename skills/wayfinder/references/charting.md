# Charting a Wayfinder Map

Load when starting Wayfinder from a loose idea.

## Procedure

1. **Pin down the destination:** Reuse the destination, inspected evidence, active project principles/goals (`AGENTS.md`, `docs/ARCHITECTURE.md` when present), and decisions already settled in the conversation. Load [grilling](../../grilling/SKILL.md) (and [project-design](../../project-design/SKILL.md), [architect](../../architect/SKILL.md), or [empirical-evaluate](../../empirical-evaluate/SKILL.md) if needed) only if the destination itself still has open user-owned ambiguity.
2. **Surface the remaining frontier breadth-first:** Fan out across unresolved areas rather than drilling deep into one branch or revisiting settled choices.
   - If no multi-session fog remains, do not create a map; hand back to [dev-cycle](../../dev-cycle/SKILL.md) or finish settling the open forks directly.
   - If open user-owned decisions remain beyond a single session, chart the map from the unresolved frontier (one ticket per sharp unsettled question).
3. **Create the map issue:** Label `wayfinder:map` with `## Destination`, `## Notes`, `## Decisions so far` (pre-populated with conversation-settled decisions and disclosed dominant technical choices per [Never Block on the Human](../../dev-cycle/SKILL.md#never-block-on-the-human), or empty if none), `## Not yet specified` (unsharp fog), and `## Out of scope`.
   - **Fog vs ticket test:** Create a `wayfinder:decision` ticket only for an unsettled user-owned choice you can state sharply now (even if blocked); keep vague areas in `Not yet specified`, and record dominant technical choices (including choices already settled by active project principles or non-goals) in `Decisions so far` rather than as HITL tickets.
4. **Create initial child tickets and wire blockers:** Publish child issues in `docs/agents/issue-tracker.md`'s wayfinding format, then wire native `blocked_by` edges in a second pass.
5. **Dispatch parallel Research tickets:** Launch isolated [investigation](../../investigation/SKILL.md) subagents (bounded to a sensible concurrency cap, e.g. up to 5 at once) for unblocked `wayfinder:research` tickets. Verify returned evidence and record findings directly as ticket resolution comments (no throwaway git branches needed for read-only research).
6. **Confirm next step:** Report the created map, any completed research tickets, and the live unblocked frontier. Proceed to resolving HITL decision tickets only when the user is ready.

Completion: map issue, initial child tickets, and blocking edges exist in the tracker, and initial unblocked research has been dispatched or resolved.
