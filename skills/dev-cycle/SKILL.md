---
name: dev-cycle
description: Route development tasks by size and mode through planning, implementation, verification, and delivery.
---

# Dev Cycle

Default entrypoint for development work. Size the task, select the current mode, and load only the single procedure needed for the next step. A planned route is not a preload list.

## Context and reuse

Stay active across turns for the current task until reset by a new task request. A direct skill invocation overrides the current step without changing task scope.

- Reuse skill instructions, grounded evidence, and approved artifacts already in context while unchanged.
- Load principles selectively through [principles](../principles/SKILL.md) only when a concrete decision needs one; report only principles that changed an actual choice.
- Most phase workflows below are user-invoked skills (`disable-model-invocation: true`) that you load directly by relative path when selected.

## Size before routing

Default to **small** and move up only on evidence. Read [sizing.md](references/sizing.md) when uncertain.

| Size | Signals | Route and proof |
|---|---|---|
| **Small** | one behavior, few files, reversible, no persisted format or external contract change | Fast path: reproduce, state expected line per `testing`, add regression test, implement, run relevant suite/build, inline `code-review` |
| **Medium** | feature or fix across modules, or repository-internal contract | [grilling](../grilling/SKILL.md) on open decisions -> checkpoint -> [to-spec](../to-spec/SKILL.md) -> [implement](../implement/SKILL.md) -> independent `code-review` |
| **Large** | new bounded context, persisted format, security boundary, or multi-session scope | Confirm size with user -> [wayfinder](../wayfinder/SKILL.md) -> approved spec and implementation route |

Bound verification effort to failure cost per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof).

## Select the current mode

| Mode | Load and run |
|---|---|
| **Investigation (`how` / `why` / unknown cause)** | [investigation](../investigation/SKILL.md); return cited evidence without unsolicited edits. |
| **Diagnostics (live symptom or trace/profile)** | [forensics](../forensics/SKILL.md). |
| **Feature** | Follow the sized route. Use [to-tickets](../to-tickets/SKILL.md) only when an approved spec splits into multiple independent slices. |
| **Bug fix** | Reproduce, trace root cause ([verification-and-debugging.md](../principles/references/verification-and-debugging.md)), add regression test, fix, review. |
| **Refactoring** | Pin behavior, run [blast-radius](../blast-radius/SKILL.md) if consumer impact is uncertain, subtract dead weight, migrate callers, verify equivalence. |
| **Performance / metric tuning** | [perf](../perf/SKILL.md). |
| **Architecture / design fork** | [architect](../architect/SKILL.md) for unsettled boundaries; [prototype](../prototype/SKILL.md) or [arena](../arena/SKILL.md) when comparing distinct options; [domain-modeling](../domain-modeling/SKILL.md) for glossary/ADRs. |
| **Large / multi-session work** | [wayfinder](../wayfinder/SKILL.md) for decision maps; [handoff](../handoff/SKILL.md) and [session-pickup](../session-pickup/SKILL.md) at context boundaries; [show-me-your-work](../show-me-your-work/SKILL.md) for unattended runs. |

Load `github-cli` before GitHub operations.

## Decisions, delegation, and delivery

- Proceed on observable facts and reversible preparation; pause for human-owned decisions (product behavior, scope, public contracts, persisted formats, security boundaries, irreversible external actions) per [Never Block on the Human](../principles/references/automation-and-autonomy.md#never-block-on-the-human).
- Preserve the human checkpoint after `grilling` before creating specs or writing code. `architect` proceeds without an automatic checkpoint unless requested (still bounded by approved scope/contracts).
- Keep one coordinator responsible for synthesis, external writes, and final verification. Delegate independent research or reviews with explicit scope, accessible paths, write boundaries, and completion criteria. Use isolated worktrees for concurrent writers.
- Before implementation or delivery, resolve route and branch state via [delivery.md](references/delivery.md) (skip for trivial local-only edits when branch/route is already clear). [commit](../commit/SKILL.md) owns commits and direct delivery; [pr](../pr/SKILL.md) owns PR publication and landing.
- For agent-facing returns, follow [agent-results.md](../writing-for-agents/references/agent-results.md) without wrapping in duplicate prose.

Completion: the requested result is verified against real artifacts, user-owned decisions are settled, changed files are accounted for, and remaining risks are explicit.
