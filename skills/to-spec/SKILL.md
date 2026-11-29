---
name: to-spec
description: Synthesize an agreed discussion or completed wayfinder map into a specification in the issue tracker.
disable-model-invocation: true
---

# To Spec

Synthesize already-settled context into a concise specification and publish it to the issue tracker. Do not run a fresh interview; load [grilling](../grilling/SKILL.md) (and [domain-modeling](../domain-modeling/SKILL.md) for domain terms) only for genuine unresolved gaps.

Start only when the user requests a spec (directly or by approving a transition from `dev-cycle`). Verify `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist before publishing (if missing, direct the user to `/dev-cycle-setup`). Follow `writing-for-agents` prose rules.

## Source material

- **Existing issue:** fetch its full body, comments, and labels; update it in place instead of creating a duplicate.
- **Completed `wayfinder` map:** read `Decisions so far` plus the body and resolution comment of each closed child ticket.
- Carry forward settled `architect` sketches, `investigation`/`prototype`/`blast-radius` evidence, and principles that changed actual decisions (such as [Experience First](../principles/references/automation-and-autonomy.md#experience-first) or [Migrate Callers and Converge](../principles/references/migrations-and-concurrency.md#migrate-callers-and-converge)).

## Budget and grounding

Aim for ~800 words excluding headings (use section guidelines below as signals to tighten repetition, not excuses to drop acceptance criteria).

- Use the project's glossary vocabulary and respect existing ADRs.
- Include **current file-path anchors** (marked as current orientation, not binding layout) where already discovered so `implement` does not re-explore from scratch. Inline short prototype snippets only when they capture a state machine, schema, or type shape more precisely than prose.
- Apply [ADR-FORMAT.md](../domain-modeling/ADR-FORMAT.md) before creating a separate ADR.

## Publish

Publish to the tracker via `github-cli`, replacing `needs-grilling` with `ready-for-agent` (preserving activity label or setting `parked` for new issues per `docs/agents/triage-labels.md`).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery) without repeating the full spec body.

## Template

```markdown
## Problem Statement
<1 paragraph, <=80 words from the user's perspective.>

## Solution
<1 paragraph, <=120 words from the user's perspective.>

## User Stories
1. As an <actor>, I want <feature>, so that <benefit>
<!-- <=6 distinct user-visible outcomes -->

## Architecture
<!-- <=6 bullets: caller-facing operations, owning components, boundaries, current file-path anchors, and rationale for selected shape -->

## Implementation Decisions
<!-- <=8 bullets: interfaces, schemas, contracts, settled dependencies (use coding-standards if unresolved), technical constraints -->

## Testing Decisions
<!-- <=6 bullets per testing skill: behavior-owning seams, pre-implementation expected behavior/values, prior art, OWASP security checks if applicable; leave apparatus outside -->

## Out of Scope
<!-- <=5 bullets -->

## Further Notes
<!-- <=80 words; omit if empty -->
```

Completion: spec is published (updating the existing issue when applicable) with `ready-for-agent` label applied and verified.
