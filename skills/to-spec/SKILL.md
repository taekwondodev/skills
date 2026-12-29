---
name: to-spec
description: Synthesize an agreed discussion or completed wayfinder map into a specification in the issue tracker.
disable-model-invocation: true
---

# To Spec

Synthesize already-settled context into an unambiguous specification and publish it to the issue tracker. Do not run a fresh interview; load [grilling](../grilling/SKILL.md) (and [project-design](../project-design/SKILL.md) for project principles or domain terms) only for genuine unresolved gaps.

Start only when the user requests a spec, approves a `to-spec` transition from `dev-cycle`, or graduates a `wayfinder` map. Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (if missing, direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Source material

- **Existing issue:** fetch its full body, comments, and labels; update it in place instead of creating a duplicate.
- **Completed `wayfinder` map:** read `Decisions so far` plus the body and resolution comment of each closed child ticket.
- Carry forward settled `architect` sketches, `investigation`/`empirical-evaluate`/`blast-radius` evidence, and principles that changed actual decisions (such as [Experience First](../principles/references/tooling-and-experience.md#experience-first) or [Migrate Callers and Converge](../principles/references/migrations-and-concurrency.md#migrate-callers-and-converge)).

## Content rules

Write the smallest specification that leaves an implementer and reviewer with zero guesswork. Every line must change implementation, verification, or review; preserve essential boundaries regardless of length.

- **Behavior over internals:** specify observable behavior, invariants, compatibility/rollback constraints, and non-obvious tradeoffs (`over <rejected> because <reason>` or ADR/map ref). Omit backstory, motivation filler, restatements across sections, and speculative internal helper or field names.
- **Adaptive structure:** start from the default template below and omit empty sections. Add a focused section or snippet (schema, state transitions, migration order) only when it clarifies a boundary better than prose.
- **Domain alignment:** use the project's glossary vocabulary, respect active project principles, goals, and ADRs, and apply [ADR-FORMAT.md](../project-design/ADR-FORMAT.md) before creating a separate ADR.

## Publish

Publish to the tracker via `github-cli`, replacing `needs-grilling` with `ready-for-agent` (preserving activity label or setting `parked` for new issues per `docs/agents/triage-labels.md`).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) without repeating the full spec body.

## Default template

```markdown
## Problem & Outcome
- **Now:** <concrete gap or failure today>
- **After:** <observable outcome from the user or caller perspective>

## Acceptance Criteria
- AC-1: <condition or input> -> <observable, verifiable outcome>
- AC-2: <condition or input> -> <observable, verifiable outcome>
<!-- Numbered AC-N IDs for ticket and review traceability; atomic, verifiable behavior without implementation steps. -->

## Design & Boundaries
- <contract, invariant, compatibility/rollback rule, or non-obvious choice> (anchor: `<path>`)
<!-- Anchors are non-binding. -->

## Verification Plan
| AC / Risk | Seam | Expected check |
| --- | --- | --- |
| AC-1 | `<owner seam or module>` | <pre-implementation expected behavior/value or baseline> |
<!-- Cover every AC and relevant risk (such as OWASP or rollback checks); leave test apparatus outside. -->

## Out of Scope
- <explicit exclusion>
```

Completion: spec is published (updating the existing issue when applicable) with `ready-for-agent` label applied and verified.
