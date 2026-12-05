---
name: to-spec
description: Synthesize an agreed discussion or completed wayfinder map into a specification in the issue tracker.
disable-model-invocation: true
---

# To Spec

Synthesize already-settled context into a deterministic, low-noise specification and publish it to the issue tracker. Do not run a fresh interview; load [grilling](../grilling/SKILL.md) (and [domain-modeling](../domain-modeling/SKILL.md) for domain terms) only for genuine unresolved gaps.

Start only when the user requests a spec, approves a `to-spec` transition from `dev-cycle`, or graduates a `wayfinder` map. Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (if missing, direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Source material

- **Existing issue:** fetch its full body, comments, and labels; update it in place instead of creating a duplicate.
- **Completed `wayfinder` map:** read `Decisions so far` plus the body and resolution comment of each closed child ticket.
- Carry forward settled `architect` sketches, `investigation`/`prototype`/`blast-radius` evidence, and principles that changed actual decisions (such as [Experience First](../principles/references/automation-and-autonomy.md#experience-first) or [Migrate Callers and Converge](../principles/references/migrations-and-concurrency.md#migrate-callers-and-converge)).

## Determinism and budget

Keep specs `<=400` words excluding headings and code blocks (cut repetition and filler; never drop acceptance criteria or compatibility/rollback constraints).

- **Fixed structure only:** emit only the template sections below in order. Never add `Summary`, `Background`, `Motivation`, `Risks`, `Implementation Plan`, or `Further Notes`. Add `## User Stories` only for multi-actor product UX.
- **No filler or speculative internals:** one concrete fact per bullet or row; omit motivational framing, restatements across sections, and speculative internal helper/field names. Inline a short snippet only when a schema or state machine is clearer than prose.
- Use the project's glossary vocabulary, respect existing ADRs, and apply [ADR-FORMAT.md](../domain-modeling/ADR-FORMAT.md) before creating a separate ADR.

## Publish

Publish to the tracker via `github-cli`, replacing `needs-grilling` with `ready-for-agent` (preserving activity label or setting `parked` for new issues per `docs/agents/triage-labels.md`).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) without repeating the full spec body.

## Template

```markdown
## Problem & Outcome
- **Now:** <1 sentence stating the concrete gap or failure today.>
- **After:** <1 sentence stating the observable outcome from the user or caller perspective.>
<!-- <=60 words total; no narrative backstory. -->

## Acceptance Criteria
- AC-1: <condition or input> -> <observable, verifiable outcome>
- AC-2: <condition or input> -> <observable, verifiable outcome>
<!-- One line per AC; numbered AC-N IDs for review traceability; no implementation steps. -->

## Design & Boundaries
- <contract, invariant, compatibility/rollback rule, or non-obvious choice (`over <rejected> because <reason>` or ADR/map ref)> (anchor: `<path>`)
<!-- <=8 single-line bullets; anchors non-binding. -->

## Verification Plan
| AC / Risk | Seam | Expected check |
| --- | --- | --- |
| AC-1 | `<owner seam or module>` | <pre-implementation expected behavior/value or baseline> |
<!-- 1 row per AC or risk group (include OWASP/rollback checks when applicable); never drop an AC to fit a row count; leave test apparatus outside. -->

## Out of Scope
- <explicit exclusion>
<!-- <=4 single-line bullets; omit section if empty. -->
```

Completion: spec is published (updating the existing issue when applicable) with `ready-for-agent` label applied and verified.
