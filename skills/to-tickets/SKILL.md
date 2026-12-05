---
name: to-tickets
description: Split an approved specification into tracer-bullet implementation tickets with dependencies.
disable-model-invocation: true
---

# To Tickets

Decompose a complete, approved spec into the fewest useful vertical **tracer-bullet tickets** with real blocking edges. Start only when requested (directly or via approved transition from `dev-cycle`), and confirm the breakdown with the user before publishing (unless already approved in a `dev-cycle` Alignment Brief).

Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (otherwise direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Scope conservation

Completing all tickets must deliver the approved spec, neither less nor more. Every criterion must trace to the spec; present newly discovered prerequisites separately for approval.

## Process

1. **Read the approved spec** completely (fetch full issue body/comments if referenced). If only a loose discussion exists, stop and hand off to [to-spec](../to-spec/SKILL.md).
2. **Check one-slice threshold:** If the spec is cleanly implementable as one coherent slice, report that splitting adds no value and stop without creating tickets.
3. **Draft vertical slices:**
   - Each slice delivers an independently verifiable end-to-end path across its touched components, carrying its share of the spec's Verification Plan.
   - Add real `blocked_by` edges only when a ticket genuinely requires another ticket's concrete output (not merely preferred order).
   - Include discovered **current file-path anchors** (marked non-binding) so `implement` avoids redundant exploration, plus short prototype type/schema snippets when clearer than prose.
4. **Confirm breakdown:** If the user already approved the slice breakdown in a `dev-cycle` Alignment Brief, proceed directly to step 5; otherwise present numbered tickets showing Title, Scope, Blocked by, What it delivers, and Why separate, and adjust until approved.
5. **Verify coverage and publish:** Check bidirectional traceability with the spec, then publish in dependency order (blockers first) via `github-cli` using native sub-issues and blocking dependencies per `docs/agents/issue-tracker.md`. Apply `ready-for-agent` and default activity labels; preserve the parent spec untouched aside from sub-issue links. Do not duplicate native `blocked_by` edges in the ticket body (include `Blocked by: #<n>` at the top only when the tracker lacks native blocking).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) listing each published ticket and its blockers (or the one-slice no-op reason).

## Ticket template

```markdown
## Parent
<Parent spec or map issue reference; omit if none>

## Scope & Anchors
<End-to-end user-visible behavior this slice delivers + affected components and non-binding current file anchors>

## Acceptance Criteria
- AC-1: <observable, verifiable behavior tracing to the spec>
- AC-2: <observable, verifiable behavior tracing to the spec>
```

Completion: all approved tickets are published with native parent/blocking links and `ready-for-agent` labels, and immediately unblocked tickets are reported.
