# Skills

My collection of agent skills, organized in a 3-layer architecture to keep permanent system-prompt overhead minimal:

1. **Always-loaded core (5 skills):** Auto-discovered on every turn (`dev-cycle`, `testing`, `code-review`, `github-cli`, `writing-for-agents`).
2. **User-invoked workflows (25 skills, `disable-model-invocation: true`):** Zero permanent prompt cost; invoked directly by `/name` or loaded by relative path from `dev-cycle`.
3. **Plain references:** Thematic engineering principles, checklists, delivery rules, and shared output contracts loaded strictly on demand.

This repository is licensed under the [MIT License](LICENSE). See [NOTICE.md](NOTICE.md) for upstream attributions.

## Always-loaded core

| Skill | Description |
| --- | --- |
| [dev-cycle](skills/dev-cycle/SKILL.md) | Route development tasks by size and mode through planning, implementation, verification, and delivery. |
| [testing](skills/testing/SKILL.md) | Testing strategy, expected-value sourcing, test boundaries, flaky test diagnosis, and test suite audits. |
| [code-review](skills/code-review/SKILL.md) | Review diffs and designs for standards, spec fidelity, and adversarial risks without repeating verified checks. |
| [github-cli](skills/github-cli/SKILL.md) | Perform GitHub operations with `gh-axi` (falling back to `gh` when unavailable). |
| [writing-for-agents](skills/writing-for-agents/SKILL.md) | Write or audit agent-facing documents, skills, project instructions, ADRs, specs, tickets, and briefs. |

## Planning, setup, and architecture

| Skill | Description |
| --- | --- |
| [dev-cycle-setup](skills/dev-cycle-setup/SKILL.md) | Configure portable `AGENTS.md`, issue tracker, triage labels, delivery policy, and domain docs. |
| [capture-issue](skills/capture-issue/SKILL.md) | Record an idea or bug quickly as a parked issue without expanding its scope. |
| [grilling](skills/grilling/SKILL.md) | Resolve open decisions through evidence, investigation, and a structured design tree. |
| [to-spec](skills/to-spec/SKILL.md) | Synthesize an agreed discussion or completed wayfinder map into a specification in the issue tracker. |
| [to-tickets](skills/to-tickets/SKILL.md) | Split an approved specification into tracer-bullet implementation tickets with dependencies. |
| [wayfinder](skills/wayfinder/SKILL.md) | Map large, multi-session uncertain projects as decision tickets and resolve them incrementally. |
| [architect](skills/architect/SKILL.md) | Design types, signatures, ownership, and module boundaries before writing code. |
| [domain-modeling](skills/domain-modeling/SKILL.md) | Sharpen project domain terminology in `GLOSSARY.md` and record architectural decisions (ADRs). |
| [arena](skills/arena/SKILL.md) | Compare independent candidate solutions in parallel and synthesize the strongest shape. |
| [prototype](skills/prototype/SKILL.md) | Build a small disposable experiment to settle a technical or behavioral fork empirically. |

## Implementation, verification, and delivery

| Skill | Description |
| --- | --- |
| [implement](skills/implement/SKILL.md) | Implement an approved spec, ticket, or small change with tests and review. |
| [coding-standards](skills/coding-standards/SKILL.md) | Resolve coding-policy, dependency, or external API choices from verified evidence. |
| [formal-verification](skills/formal-verification/SKILL.md) | Build or maintain a formal check or model for a selected property and proof scope. |
| [blast-radius](skills/blast-radius/SKILL.md) | Trace affected callers, consumers, and contracts beyond the immediate diff. |
| [commit](skills/commit/SKILL.md) | Create scoped commits and perform authorized direct delivery. |
| [pr](skills/pr/SKILL.md) | Create, update, or land pull requests with concise visual explanations. |
| [principles](skills/principles/SKILL.md) | Index of engineering principles grouped into 5 thematic references. |

## Investigation, diagnostics, and performance

| Skill | Description |
| --- | --- |
| [investigation](skills/investigation/SKILL.md) | Read-only investigation of how a subsystem works, why past decisions were made, or an unknown root cause. |
| [forensics](skills/forensics/SKILL.md) | Diagnose live runtime symptoms or supplied profiles, traces, heap snapshots, and spindumps. |
| [perf](skills/perf/SKILL.md) | Diagnose and improve a performance bottleneck or iteratively hillclimb a measurable metric (with benchmark checklist). |

## Session continuity and meta

| Skill | Description |
| --- | --- |
| [handoff](skills/handoff/SKILL.md) | Save an execution checkpoint (or safely pause work) with next action, state, and evidence. |
| [session-pickup](skills/session-pickup/SKILL.md) | Resume prior development work after reconciling its handoff with live repository state. |
| [show-me-your-work](skills/show-me-your-work/SKILL.md) | Record a concise decision and evidence log during long-running or unattended work. |
| [eval](skills/eval/SKILL.md) | Test a skill change blind with organic tasks, parallel candidates, and one judge. |
| [retro](skills/retro/SKILL.md) | Review a coding session and propose ranked improvements to project context, checks, docs, and skills. |
