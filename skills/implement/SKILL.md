---
name: implement
description: Implement an approved spec, ticket, or small change with tests and review.
disable-model-invocation: true
---

# Implement

Implement an approved spec, ticket, or agreed change. Start only when the user requests implementation (directly or by approving a transition from `dev-cycle`).

## 1. Establish the contract

Read the approved behavior, numbered acceptance criteria (`AC-1..AC-N` from the spec, ticket, or approved Alignment Brief), architecture sketch (reuse settled designs without re-running `architect`), and security/compatibility constraints.

- For a small change without a spec or ticket, state the **expected line** per `testing` in task notes (no separate artifact required for ad-hoc local fixes). For a Medium or Large change without recorded `AC-1..AC-N`, state concise numbered `AC-1..AC-N` before editing so `code-review` can trace them.
- For **Large** sliced work on one PR, execute one slice at a time (`implement` -> run the slice's named exit check -> [code-review](../code-review/SKILL.md) -> [commit](../commit/SKILL.md) in `local-only` mode on the task branch). If a planned slice cannot meet its exit check, re-slice or escalate instead of collapsing slices into one monolithic commit. At a slice boundary before hitting context limits, stop cleanly with [handoff](../handoff/SKILL.md) carrying `AC-1..AC-N` and remaining slices (or publish [to-spec](../to-spec/SKILL.md) if handing off without a tracker spec) rather than compacting mid-edit.
- Record the starting commit and review unit. Resolve delivery route and branch state through [delivery.md](../dev-cycle/references/delivery.md) when route or branch is unresolved.

## 2. Build and verify

1. Add or update tests per `testing`: extend existing owner fixtures before adding new test files, and remove superseded tests or unlocked test-only seams. For bug fixes, trace the root cause per [Fix Root Causes](../principles/references/verification-and-debugging.md#fix-root-causes) and verify the regression test fails before applying the fix.
2. Implement within the selected boundaries, preserving authorization, validation, secure defaults, and secrets handling as you code.
3. Update docs only when a user-facing contract, glossary term, qualifying ADR, or repo-wide boundary/counter-default rule in `AGENTS.md` (or an existing decision index) changed; delete obsolete doc sections when removing or replacing behavior, and leave implementation details to code and tests.
4. Load specialists only for unresolved gaps: [investigation](../investigation/SKILL.md), [blast-radius](../blast-radius/SKILL.md), [architect](../architect/SKILL.md), [coding-standards](../coding-standards/SKILL.md), or [perf](../perf/SKILL.md). Escalate scope, public contract, or security changes to the user.
5. Run relevant project checks during edits and the required suite/build at the unit boundary.
6. Exercise the changed behavior against the real artifact per [Proportional proof](../principles/references/verification-and-debugging.md#proportional-proof). Report any unavailable or unproven checks explicitly.

## 3. Review and stop

At the unit boundary, load [code-review](../code-review/SKILL.md) against the recorded starting commit and contract (passing numbered `AC-1..AC-N` when present). Resolve blocking findings via [closing-pass.md](../code-review/references/closing-pass.md). Record any dismissed smells concisely with their rationale.

Stop with reviewed changes uncommitted (or after the approved `local-only` slice commit during a Large sliced run). Load [commit](../commit/SKILL.md) for non-slice commits or direct delivery, and [pr](../pr/SKILL.md) only when the user requests pushing or publishing.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).

Completion: approved behavior is implemented, real-artifact checks pass, review gate is met, and all changed files are accounted for.
