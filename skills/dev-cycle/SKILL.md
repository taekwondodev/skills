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

Gather the read-only evidence needed to understand the task before sizing or editing (inspect relevant code, reproduce a bug, or measure a performance baseline).

Size from grounded evidence rather than from the initial prompt alone. Default to **small** when grounded evidence fits the small signals; read [sizing.md](references/sizing.md) when uncertain.

| Size | Signals | Route and proof |
|---|---|---|
| **Small** | one behavior, few files, reversible, no persisted format or external contract change, no non-obvious design choice | Fast path: reproduce, state expected line per `testing`, add regression test, implement, run relevant suite/build, inline `code-review` |
| **Medium** | feature or fix across modules, repository-internal contract, or non-obvious design choice | Clarity gate -> [to-spec](../to-spec/SKILL.md) -> [implement](../implement/SKILL.md) -> independent `code-review` |
| **Large** | new bounded context, persisted format, security boundary, or multi-session scope | Confirm size with user -> Clarity gate or [wayfinder](../wayfinder/SKILL.md) -> approved spec and implementation route |

Separate clarity from size using [Never Block on the Human](../principles/references/automation-and-autonomy.md#never-block-on-the-human):

- **Clear or 1-2 open forks (default for Medium/Large, or Small with an open fork):** Do not load `grilling`. Present a concise **Alignment Brief** before publishing a spec or writing code:
  - **Size and scope:** classified size and affected area
  - **Settled:** choices already made by the user in this conversation
  - **Proposed choices:** technical or architectural choices you selected and why (decide and disclose)
  - **Open forks:** remaining user-owned tradeoffs (omit if none)
  - **Next step:** ask for one confirmation to proceed with `to-spec` and `implement` (or `to-spec` only when the user wants spec-only or multi-session planning)
- **Genuine fog (3+ interdependent open user-owned decisions):** Escalate to [grilling](../grilling/SKILL.md) (or [wayfinder](../wayfinder/SKILL.md) if multi-session). Skip `grilling` whenever prior discussion already settled the direction.

Bound verification effort to failure cost per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof).

## Select the current mode

| Mode | Load and run |
|---|---|
| **Investigation (`how` / `why` / unknown cause)** | [investigation](../investigation/SKILL.md); return cited evidence without unsolicited edits. |
| **Diagnostics (live symptom or trace/profile)** | [forensics](../forensics/SKILL.md). |
| **Feature** | Ground first, then follow the sized route. Use [to-tickets](../to-tickets/SKILL.md) only when an approved spec splits into multiple independent slices. |
| **Bug fix** | Reproduce and trace root cause ([verification-and-debugging.md](../principles/references/verification-and-debugging.md)), then follow the sized route (add regression test, fix, review). |
| **Refactoring** | Pin behavior, run [blast-radius](../blast-radius/SKILL.md) if consumer impact is uncertain, subtract dead weight, migrate callers, verify equivalence. |
| **Performance / metric tuning** | [perf](../perf/SKILL.md); apply the sized route if the chosen change is Medium or Large. |
| **Architecture / design fork** | [architect](../architect/SKILL.md) for unsettled boundaries; [prototype](../prototype/SKILL.md) or [arena](../arena/SKILL.md) when comparing distinct options; [domain-modeling](../domain-modeling/SKILL.md) for glossary/ADRs. |
| **Large / multi-session work** | [wayfinder](../wayfinder/SKILL.md) for decision maps; [handoff](../handoff/SKILL.md) and [session-pickup](../session-pickup/SKILL.md) at context boundaries; [show-me-your-work](../show-me-your-work/SKILL.md) for unattended runs. |

Load `github-cli` before GitHub operations.

## Decisions, delegation, and delivery

- Classify choices per [Never Block on the Human](../principles/references/automation-and-autonomy.md#never-block-on-the-human). For Medium and Large work, pause at the Alignment Brief (or at the `grilling` confirmation when escalated) before publishing specs or writing code. Once the user approves the proposed transition, proceed through the approved steps (`to-spec` and `implement`) without adding an extra checkpoint between them. `architect` proceeds without an automatic checkpoint unless requested (still bounded by approved scope/contracts).
- Keep one coordinator responsible for synthesis, external writes, and final verification. Delegate independent research or reviews with explicit scope, accessible paths, write boundaries, and completion criteria. Use isolated worktrees for concurrent writers.
- Before implementation or delivery, resolve route and branch state via [delivery.md](references/delivery.md) (skip for trivial local-only edits when branch/route is already clear). [commit](../commit/SKILL.md) owns commits and direct delivery; [pr](../pr/SKILL.md) owns PR publication and landing.
- For agent-facing returns, follow [agent-results.md](../writing-for-agents/references/agent-results.md) without wrapping in duplicate prose.

Completion: the requested result is verified against real artifacts, user-owned decisions are settled, changed files are accounted for, and remaining risks are explicit.
