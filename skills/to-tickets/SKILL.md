---
name: to-tickets
description: Split an approved specification into tracer-bullet implementation tickets with dependencies.
disable-model-invocation: true
---

# To Tickets

Decompose a complete, approved spec into the fewest useful vertical **tracer-bullet tickets** with real blocking edges. Start only when requested (directly or via approved transition from `dev-cycle`).

Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (otherwise direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Scope conservation

Completing all tickets must deliver the approved spec, neither less nor more. Every criterion must trace to the spec; present newly discovered prerequisites separately for approval.

## Process

1. **Read the approved spec** completely (fetch full issue body/comments if referenced). If only a loose discussion exists, stop and hand off to [to-spec](../to-spec/SKILL.md).
2. **Check one-slice threshold:** If the spec is cleanly implementable as one coherent slice, report that splitting adds no value and stop without creating tickets.
3. **Draft vertical slices:**
   - Each slice delivers an independently verifiable end-to-end path across its touched components, carrying its share of the spec's Verification Plan and a concrete exit check per [Sequence Verifiable Units](../principles/references/migrations-and-concurrency.md#sequence-verifiable-units).
   - Add real `blocked_by` edges only when a ticket genuinely requires another ticket's concrete output (not merely preferred order).
   - Keep tickets `<=200` words each excluding headings and code blocks: emit only the template sections below (never add `Background`, `Context`, `Implementation Plan`, `Notes`, or `Blocked by`), reuse the parent spec's exact `AC-<k>` IDs directly without restating parent spec prose, and omit speculative internal helper/field names.
4. **Confirm breakdown:** If the user already approved the slice breakdown in a `dev-cycle` Alignment Brief, proceed directly to step 5; otherwise present numbered tickets showing Title, Delivers, Blocked by, Exit check, and Why separate, and adjust until approved.
5. **Verify coverage and publish:** Check bidirectional traceability with the spec, then publish in dependency order (blockers first) via `github-cli` using native sub-issues and blocking dependencies per `docs/agents/issue-tracker.md` without duplicating blockers in the ticket body. Apply `ready-for-agent` and default activity labels; preserve the parent spec untouched aside from sub-issue links.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) listing each published ticket and its blockers (or the one-slice no-op reason).

## Ticket template

```markdown
## Parent
#<spec-or-map-id>
<!-- Omit section if none. -->

## Scope
- **Delivers:** <1 sentence stating the observable end-to-end behavior of this slice.>
- **Anchors (non-binding):** `<path>`, `<path>`
<!-- Optional: inline a short schema/interface snippet here only when this slice defines a shared boundary for downstream/parallel tickets. -->

## Acceptance Criteria
- AC-<k>: <single-line observable, verifiable behavior matching parent spec AC-<k>>
- AC-<m>: <single-line observable, verifiable behavior matching parent spec AC-<m>>

## Exit Check
- <verification seam or command and expected outcome: full suite green, or scoped migration check>
```

Completion: all approved tickets are published with native parent/blocking links and `ready-for-agent` labels, and immediately unblocked tickets are reported.
