---
name: project-design
description: Define and maintain project design principles, measurable goals, non-goals, glossary terms, and ADRs.
disable-model-invocation: true
---

# Project Design

Define and maintain the repository's enduring design artifacts: design principles, measurable project goals, non-goals, domain glossary, ADRs, and their boundary with mechanical checks. Do not run a separate interview here; use [grilling](../grilling/SKILL.md) (single-session) or [wayfinder](../wayfinder/SKILL.md) (multi-session) to settle open product or scope forks, then record settled outcomes here. Follow `writing-for-agents` prose rules.

## Layout

Place each artifact in its single valid owner per [audit.md#placement](../writing-for-agents/references/audit.md#placement):

- **Always-loaded compass (`AGENTS.md`, 3-6 bullets):** primary measure, critical path, complexity budget, and binding non-goals or invariants needed at turn zero. Keep compressed; do not repeat full rationale from architecture docs.
- **Detailed goals and principles (`docs/ARCHITECTURE.md` once multi-subsystem):** measurable project and subsystem goals (commands, baselines, thresholds), judgment-only design principles, subsystem ownership, and ADR decision index. For small single-module repos, keep only the compact bullets in `AGENTS.md`.
- **Mechanical enforcement (`docs/agents/review-rules.json` + lints/tests):** promote checkable invariants to types, self-teaching lints/policy checks, guardrail tests, and `critical_paths` globs in `review-rules.json`, then delete superseded prose per [Encode Lessons in Structure](../principles/references/tooling-and-experience.md#encode-lessons-in-structure).
- **Glossary and ADRs:** follow `docs/agents/domain.md` (default single-context: root `GLOSSARY.md` + `docs/adr/`; multi-context: root `GLOSSARY-MAP.md`), creating `GLOSSARY.md` or `docs/adr/` lazily on first entry.

## Procedure

- **Lead with an opinionated draft:** When a repo lacks recorded principles or goals (or the user asks for high-level design direction), ground in existing code, docs, and usage signals first, then propose a concrete draft covering: one primary measure, the critical path, a complexity budget, 3-5 sharp non-goals, and candidate mechanical guardrails. Use [grilling](../grilling/SKILL.md) (or [wayfinder](../wayfinder/SKILL.md) if multi-session) only on the remaining product or scope forks instead of interviewing from a blank slate.
- **Sharpen principles and goals:** Tie every goal to an observable measure or baseline, separate binding non-goals from deferred work, and keep principles concrete enough to settle future tradeoffs.
- **Promote checkable rules:** Before leaving an invariant in prose, check whether a type, lint/policy rule, guardrail test, or `critical_paths` glob can enforce it mechanically; delete prose once enforced.
- **Revise principles cleanly:** When the user intentionally changes or retires a principle or non-goal, update its `AGENTS.md` summary, `docs/ARCHITECTURE.md` detail, superseding ADR (if qualifying), and mechanical check in the same unit so no contradiction remains.
- **Maintain glossary and ADRs:** Challenge overloaded or conflicting terms against live code (load [architect](../architect/SKILL.md) only if module ownership is genuinely unsettled), update `GLOSSARY.md` per [GLOSSARY-FORMAT.md](GLOSSARY-FORMAT.md), and apply the 3-part gate in [ADR-FORMAT.md](ADR-FORMAT.md) before creating or updating an ADR.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).

Completion: settled principles, measurable goals, glossary entries, ADRs, or mechanical-rule promotions are recorded in their single valid owner with no contradicting prose left behind.
