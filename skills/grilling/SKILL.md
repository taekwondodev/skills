---
name: grilling
description: Resolve open decisions through evidence, investigation, and a structured design tree.
disable-model-invocation: true
---

# Grilling

Resolve open user-owned decisions before writing a spec or code. For every apparent question, classify it first per [Never Block on the Human](../dev-cycle/SKILL.md#never-block-on-the-human):
- **Fact:** observable from code, docs, tracker, or runtime -> investigate instead of asking.
- **Hypothesis:** testable with a small probe, disposable experiment ([empirical-evaluate](../empirical-evaluate/SKILL.md)), or benchmark -> test when cheaper than asking.
- **Dominant technical choice:** architecture, ownership, internal-contract, or design choice with one clearly superior option or already settled by an active project principle, measurable goal, or non-goal -> decide and disclose in the recap instead of asking or inventing strawman alternatives.
- **User-owned decision:** genuine product, UX, or scope tradeoff without a dominant winner, an unsettled high-cost/irreversible boundary, or an intentional revision of an active project principle or non-goal -> ask the user.

Start from evidence and user decisions already established in the conversation; inspect project principles and goals (`AGENTS.md`, `docs/ARCHITECTURE.md` when present) plus only missing ADRs, `GLOSSARY.md`, issues, or code needed for unresolved branches. Treat explicit existing decisions as settled unless sources conflict. If no user-owned decisions remain open, skip interviewing and go straight to the recap and confirmation.

## Design tree and specialists

Track settled decisions, verified facts, open hypotheses, and the current frontier (only decisions whose prerequisites are settled). Load specialists only when needed:
- [investigation](../investigation/SKILL.md) (how/why/unknown cause), [forensics](../forensics/SKILL.md) (live or trace diagnostics), [empirical-evaluate](../empirical-evaluate/SKILL.md) (evaluate ask against project goals/principles or build a disposable experiment), [perf](../perf/SKILL.md) (measured performance), [project-design](../project-design/SKILL.md) (project principles, goals, glossary, ADRs), or [architect](../architect/SKILL.md) (unsettled boundaries/shapes; note `architect` proceeds within approved scope unless the user requests a sketch checkpoint).

## Asking questions

Put the recommended option first without presenting it as mandatory, keep alternatives in the options field, batch independent frontier questions together, and sequence dependent ones. Stop and recompute the frontier whenever user feedback corrects an assumption.

## Checkpoint and handoff

- **Normal completion:** When the frontier is empty, recap settled decisions, disclosed technical choices and rationale, decisive evidence, rejected options, and open risks. Confirm with the user. Report the recommended next phase (`project-design` when the interview settled project-level principles, goals, or non-goals; otherwise `to-spec` or `implement`) and stop; do not auto-start the next phase.
- **Open-frontier handoff to `wayfinder`:** When breadth-first grilling reveals genuine multi-session fog that stays open, pause cleanly and hand the design tree to [wayfinder](../wayfinder/SKILL.md) to chart decision tickets.

For an agent-facing return, use the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).

Completion: either the frontier is empty and confirmed, or remaining open frontier branches are explicitly handed off to `wayfinder`.
