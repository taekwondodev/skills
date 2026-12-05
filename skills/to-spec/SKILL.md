---
name: to-spec
description: Synthesize an agreed discussion or completed wayfinder map into a specification in the issue tracker.
disable-model-invocation: true
---

# To Spec

Synthesize already-settled context into a concise specification and publish it to the issue tracker. Do not run a fresh interview; load [grilling](../grilling/SKILL.md) (and [domain-modeling](../domain-modeling/SKILL.md) for domain terms) only for genuine unresolved gaps.

Start only when the user requests a spec, approves a spec-only pause (cross-session or quota boundary), or approves a Large transition from `dev-cycle`. Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (if missing, direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Source material

- **Existing issue:** fetch its full body, comments, and labels; update it in place instead of creating a duplicate.
- **Completed `wayfinder` map:** read `Decisions so far` plus the body and resolution comment of each closed child ticket.
- Carry forward settled `architect` sketches, `investigation`/`prototype`/`blast-radius` evidence, and principles that changed actual decisions (such as [Experience First](../principles/references/automation-and-autonomy.md#experience-first) or [Migrate Callers and Converge](../principles/references/migrations-and-concurrency.md#migrate-callers-and-converge)).

## Budget and grounding

Aim for ~500 words excluding headings (use section limits below to cut repetition, never to drop acceptance criteria).

- Use the project's glossary vocabulary and respect existing ADRs.
- Describe observable contracts, invariants, and boundaries; do not pre-name speculative internal helpers or fields that belong to implementation.
- Include **current file-path anchors** (marked as current orientation, not binding layout) where already discovered so `implement` does not re-explore from scratch. Inline short prototype snippets only when they capture a state machine, schema, or type shape more precisely than prose.
- Apply [ADR-FORMAT.md](../domain-modeling/ADR-FORMAT.md) before creating a separate ADR.

## Publish

Publish to the tracker via `github-cli`, replacing `needs-grilling` with `ready-for-agent` (preserving activity label or setting `parked` for new issues per `docs/agents/triage-labels.md`).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) without repeating the full spec body.

## Template

```markdown
## Problem & Outcome
<1 paragraph, <=120 words from the user or caller perspective.>

## Acceptance Criteria
- AC-1: <observable, verifiable behavior>
- AC-2: <observable, verifiable behavior>
<!-- Numbered AC-N IDs wire into code-review's review_gate.py --ac check. Add an optional ## User Stories section only for multi-actor product UX. -->

## Design & Boundaries
<!-- <=8 bullets: caller-facing operations, contracts, schemas, invariants, owning components, non-binding current file-path anchors, and rationale for selected shape. Omit speculative internal helper names. -->

## Verification Plan
<!-- <=6 bullets per testing skill: behavior-owning seams, pre-implementation expected behavior/values, baselines, OWASP checks if applicable; leave test apparatus outside. -->

## Out of Scope
<!-- <=5 bullets -->

## Further Notes
<!-- <=60 words; omit if empty -->
```

Completion: spec is published (updating the existing issue when applicable) with `ready-for-agent` label applied and verified.
