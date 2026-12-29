---
name: wayfinder
description: Map large, multi-session uncertain projects as decision tickets in the issue tracker and resolve them incrementally.
disable-model-invocation: true
---

# Wayfinder

Plan work that genuinely exceeds one session and still has unresolved uncertainty ("fog of war") by charting a **shared map** (`wayfinder:map` issue) with child **decision tickets**, then resolving them until the route is clear enough to hand off to [to-spec](../to-spec/SKILL.md) (or [project-design](../project-design/SKILL.md) for project principles, goals, or non-goals).

Wayfinder is planning by default (the only action-oriented exception is `Prerequisite`). Follow `writing-for-agents` prose rules, refer to maps and tickets by their title (with links embedded, never bare numbers), and use the tracker in `docs/agents/issue-tracker.md` (if missing, direct the user to `/dev-cycle-setup`).

## Modes

- **Chart a new map** (loose idea): load [charting.md](references/charting.md).
- **Work an existing map** (map issue URL/number): load [working.md](references/working.md).

## Map and ticket structure

- **Map issue (`wayfinder:map`):** An index, not a store. Never list open tickets in its body (query live children instead). Sections: `## Destination`, `## Notes` (compact bullet index of baselines, thresholds, artifact/ADR pointers, and specialist triggers), `## Decisions so far` (one-line gist + link per resolved ticket, plus pre-charted settled choices and disclosed technical choices), `## Not yet specified` (fog of war), `## Out of scope`.
- **Child tickets:** Short `## Question` body, one type label below, plus state labels from `docs/agents/triage-labels.md`. Wire dependencies using native issue blocking so the frontier (open, unblocked, unclaimed children) stays queryable. Claim by assigning before starting; record the answer in a resolution comment when closing.

## Ticket types

- **Research (`wayfinder:research`, AFK):** Factual investigation answered by a subagent running [investigation](../investigation/SKILL.md) (read-only; post findings in the ticket comment or linked artifact without creating throwaway git branches).
- **Decision (`wayfinder:decision`, HITL):** Unsettled user-owned choice per [Never Block on the Human](../dev-cycle/SKILL.md#never-block-on-the-human) (never for already-settled choices or dominant technical options). Settle with a concise proposal or direct question when 1-2 forks remain; load [grilling](../grilling/SKILL.md) only for multi-branch fog, plus [project-design](../project-design/SKILL.md), [architect](../architect/SKILL.md), or [empirical-evaluate](../empirical-evaluate/SKILL.md) when needed.
- **Prerequisite (`wayfinder:prerequisite`, HITL or AFK):** Concrete unblocking action required before a decision can be made (AFK restricted to non-code chores; any code change is HITL).

## Continuity and context hygiene

- Keep the map low-resolution; fetch individual ticket bodies only for the active decision or directly referenced evidence.
- Use [handoff](../handoff/SKILL.md) / [session-pickup](../session-pickup/SKILL.md) at session boundaries and [show-me-your-work](../show-me-your-work/SKILL.md) for long/unattended runs.
- For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).
