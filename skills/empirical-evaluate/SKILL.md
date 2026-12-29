---
name: empirical-evaluate
description: Evaluate a new ask, idea, or design fork against project principles and goals using empirical evidence.
disable-model-invocation: true
---

# Empirical Evaluate

Evaluate a proposed feature, refactor, or unsettled design fork against the repository's design principles, measurable project goals, and real evidence before committing to a spec or implementation.

## Procedure

1. **Load the project compass:** Read the repo's objectives, design principles, complexity budget, and non-goals in `AGENTS.md` and `docs/ARCHITECTURE.md` (or linked architecture doc, plus relevant ADRs and baselines when present). State explicitly if no project principles or goals are recorded yet.
2. **Test assumptions empirically:** Inspect live code, usage baselines, failure logs, and existing seams first. For external dependencies or APIs, prefer the standard library or an existing dependency unless a new one delivers a substantial capability, performance, or complexity win, and check maintenance health, security advisories, and license compatibility via [investigation](../investigation/SKILL.md). When code inspection or existing data cannot settle a technical, UX, or performance fork faster than running real code, build the smallest disposable prototype (isolated and disposable unless the user asks to retain it) or run a focused measurement via [perf](../perf/SKILL.md) to observe behavior, complexity, failure modes, and metric impact. (For parallel independent architecture comparisons, use [arena](../arena/SKILL.md).)
3. **Evaluate against principles and goals:** Check whether the ask improves the primary or subsystem measure, fits the complexity budget (critical path or observed real usage/failure), and respects active invariants and non-goals.
4. **Return an explicit verdict:**
   - **`Adopt`:** aligned with active principles and goals and backed by observed evidence -> proceed to Alignment Brief, [grilling](../grilling/SKILL.md), or [implement](../implement/SKILL.md).
   - **`Challenge`:** conflicts with an active invariant, non-goal, or complexity budget, or lacks gain on project goals -> recommend dropping or reshaping, naming the exact principle or non-goal so the user can reject the ask or revise the principle via [project-design](../project-design/SKILL.md).
   - **`Needs evidence`:** a decisive assumption remains unproven -> name the smallest probe, baseline, or user decision required before building.

For an agent-facing return, use the `Evidence` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#evidence), leading `Answer` with the verdict (`Adopt`, `Challenge`, or `Needs evidence`) and noting any retained prototype paths.

Completion: verdict, checked principles and goals, empirical evidence or probe results, and remaining open assumptions are explicit.
