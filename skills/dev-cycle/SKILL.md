---
name: dev-cycle
description: Route development tasks by size and mode through planning, implementation, verification, and delivery.
---

# Dev Cycle

Default entrypoint for development work. Ground the task, size it, select the current mode, and load only the single procedure needed for the next step. A planned route is not a preload list.

## Context and reuse

Stay active across turns for the current task until reset by a new task request. A direct skill invocation overrides the current step without changing task scope.

- Reuse skill instructions, grounded evidence, settled user decisions, and approved artifacts already in context while unchanged.
- Load principles selectively through [principles](../principles/SKILL.md) only when a concrete decision needs one; report only principles that changed an actual choice.
- Most phase workflows below are user-invoked skills (`disable-model-invocation: true`) that you load directly by relative path when selected.

## Ground, size, and check clarity

Gather the read-only evidence needed to understand the task before sizing or editing (inspect relevant code, project principles/goals in `AGENTS.md` and `docs/ARCHITECTURE.md` when present, reproduce a bug, or measure a performance baseline).

For a new feature, refactor, or unsettled design ask outside trivial Small bug fixes, check it against active project principles, measurable goals, and non-goals. When the ask adds scope/complexity outside established patterns, touches a non-goal, or relies on unproven assumptions about project goals, load [empirical-evaluate](../empirical-evaluate/SKILL.md) before drafting an Alignment Brief. Do not proceed past an unresolved `Challenge` against a non-goal or complexity budget; surface it so the user can drop, reshape, or intentionally revise the principle via [project-design](../project-design/SKILL.md).

Route by **execution span**, **risk**, and **clarity** from grounded evidence rather than from the initial prompt alone.

High-risk boundaries are **persisted formats, security/trust boundaries, external contracts, and concurrency**. They never take the Small fast path and never inflate execution span to Large on their own. Architectural importance, a long issue discussion, or optional apparatus (diagrams, ADRs, extra tools) also do not raise size to Large.

| Route | Qualifying criteria | Procedure |
|---|---|---|
| **Small (fast path)** | **All must hold:** one behavior, few files, reversible, zero high-risk boundaries, no non-obvious design choice, and no open user-owned fork | No pause required: reproduce, state expected line per [testing](../testing/SKILL.md), add regression test, implement, run relevant suite/build, load [code-review](../code-review/SKILL.md) |
| **Medium** | Fits one clean reviewable unit and single session (multi-module change, internal contract, non-obvious design choice, or focused high-risk boundary) | Alignment Brief -> [implement](../implement/SKILL.md) -> independent [code-review](../code-review/SKILL.md) |
| **Large** | Exceeds one clean reviewable unit or one context window (multi-subsystem refactor, new bounded context, or multi-session scope) | Confirm size -> **Large + Fog:** [wayfinder](../wayfinder/SKILL.md) -> [to-spec](../to-spec/SKILL.md); **Large + Clear:** Alignment Brief -> [implement](../implement/SKILL.md) (sliced on one PR) |

Same-session Medium and Large + Clear runs execute from the approved Alignment Brief without a tracker spec. Load [to-spec](../to-spec/SKILL.md) only when pausing before implementation, handing off across sessions, graduating [wayfinder](../wayfinder/SKILL.md), splitting into separate tickets/PRs via [to-tickets](../to-tickets/SKILL.md), or requested.

Separate clarity from span using [Never Block on the Human](#never-block-on-the-human):

- **Clear or 1-2 open forks (Medium and Large + Clear):** Do not load `grilling`. Present a concise **Alignment Brief** before publishing specs or writing code:
  - **Size and scope:** route (`Medium` or `Large`) and affected area
  - **Settled:** choices already made by the user in this conversation
  - **Proposed choices:** technical or architectural choices you selected and why (decide and disclose, including compatibility and rollback for high-risk boundaries)
  - **Acceptance criteria and slices:** numbered `AC-1..AC-N`; for Large, 2-4 vertical slices with a named exit check per [Sequence Verifiable Units](../principles/references/migrations-and-concurrency.md#sequence-verifiable-units) (or scoped migration check converging on the final slice per [Migrate Callers and Converge](../principles/references/migrations-and-concurrency.md#migrate-callers-and-converge))
  - **Open forks:** remaining user-owned tradeoffs (omit if none)
  - **Next step:** ask for one confirmation before editing or publishing (disclosing `local-only` slice commits for Large)
- **Genuine fog (3+ interdependent open user-owned decisions):** Escalate to [grilling](../grilling/SKILL.md) (or [wayfinder](../wayfinder/SKILL.md) if multi-session). Skip `grilling` whenever prior discussion already settled the direction.

Bound verification effort to failure cost per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof).

## Select the current mode

| Mode | Load and run |
|---|---|
| **Investigation (`how` / `why` / unknown cause)** | [investigation](../investigation/SKILL.md); return cited evidence without unsolicited edits. |
| **Diagnostics (live symptom or trace/profile)** | [forensics](../forensics/SKILL.md). |
| **Feature** | Ground first, then follow the sized route. Use [to-tickets](../to-tickets/SKILL.md) only when an approved Large spec needs separate tickets/PRs or parallel workers. |
| **Bug fix** | Reproduce and trace root cause ([verification-and-debugging.md](../principles/references/verification-and-debugging.md)), then follow the sized route (add regression test, fix, review). |
| **Refactoring** | Pin behavior, run [blast-radius](../blast-radius/SKILL.md) if consumer impact is uncertain, subtract dead weight, migrate callers, verify equivalence. |
| **Performance / metric tuning** | [perf](../perf/SKILL.md); apply the sized route if the chosen change is Medium or Large. |
| **Idea / proposal evaluation** | [empirical-evaluate](../empirical-evaluate/SKILL.md) to test a new ask, idea, or design fork against project principles, measurable goals, and empirical evidence. |
| **Architecture / design fork** | [architect](../architect/SKILL.md) for unsettled boundaries; [empirical-evaluate](../empirical-evaluate/SKILL.md) or [arena](../arena/SKILL.md) when testing or comparing distinct options; [project-design](../project-design/SKILL.md) for project principles, measurable goals, glossary, and ADRs. |
| **Large / multi-session work** | [wayfinder](../wayfinder/SKILL.md) for decision maps; [handoff](../handoff/SKILL.md) and [session-pickup](../session-pickup/SKILL.md) at context boundaries; [show-me-your-work](../show-me-your-work/SKILL.md) for unattended runs. |

Load `github-cli` before GitHub operations.

## Never Block on the Human

Classify every apparent choice by dominance and reversibility rather than by topic label alone:

- **Act autonomously:** Observable facts (inspect code, docs, tracker, or runtime), reversible local preparation, and obvious local implementation details.
- **Decide and disclose:** Technical, architectural, or internal-contract choices where one option clearly dominates for simplicity, codebase fit, or performance. Pick the dominant option and state what you chose and why at the next checkpoint instead of inventing strawman alternatives.
- **Ask the user:** Genuine product, UX, or scope tradeoffs without a dominant winner, and high-cost or hard-to-reverse boundaries (persisted formats, public contracts, security policy, irreversible external actions) that are not already settled. Reversibility is not authorization to decide a genuine user-owned tradeoff.

## Checkpoints, delegation, and delivery

- Outside the Small fast path, pause at the Alignment Brief (or at the `grilling` confirmation when escalated) before publishing specs or writing code unless the user already approved an Alignment Brief, spec, or ticket for this exact scope; existing repo docs and urgency phrases (such as "fix it now" or "take it from here") do not waive this pause. Once the user approves the proposed transition, proceed through the approved steps (`implement`, or `to-spec` and `implement` when a spec was requested) without adding an extra checkpoint between them. `architect` proceeds without an automatic checkpoint unless requested (still bounded by approved scope/contracts).
- Keep one coordinator responsible for synthesis, external writes, and final verification. Delegate independent research or reviews with explicit scope, accessible paths, write boundaries, and completion criteria. Use isolated worktrees for concurrent writers.
- Before implementation or delivery, resolve route and branch state via [delivery.md](references/delivery.md) (skip for trivial local-only edits when branch/route is already clear). [commit](../commit/SKILL.md) owns commits and direct delivery; load [pr](../pr/SKILL.md) for every PR creation, update, or landing.
- For agent-facing returns, follow [agent-results.md](../writing-for-agents/references/agent-results.md) without wrapping in duplicate prose.

Completion: the requested result is verified against real artifacts, user-owned decisions are settled, changed files are accounted for, and remaining risks are explicit.
