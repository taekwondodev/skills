---
name: grilling
description: Resolve open decisions through evidence, investigation, and a structured design tree.
disable-model-invocation: true
---

# Grilling

Resolve open user-owned decisions before writing a spec or code. For every apparent question, classify it first per [Never Block on the Human](../principles/references/automation-and-autonomy.md#never-block-on-the-human):
- **Fact:** observable from code, docs, tracker, or runtime -> investigate instead of asking.
- **Hypothesis:** testable with a small probe, prototype, or benchmark -> test when cheaper than asking.
- **Dominant technical choice:** architecture, ownership, or internal-contract choice with one clearly superior option -> decide and disclose in the recap instead of asking or inventing strawman alternatives.
- **User-owned decision:** genuine product, UX, or scope tradeoff without a dominant winner, or an unsettled high-cost/irreversible boundary -> ask the user.

Start from evidence and user decisions already established in the conversation; inspect only missing ADRs, `GLOSSARY.md`, issues, or code needed for unresolved branches. Treat explicit existing decisions as settled unless sources conflict. If no user-owned decisions remain open, skip interviewing and go straight to the recap and confirmation.

## Design tree and specialists

Track settled decisions, verified facts, open hypotheses, and the current frontier (only decisions whose prerequisites are settled). Load specialists only when needed:
- [investigation](../investigation/SKILL.md) (how/why/unknown cause), [forensics](../forensics/SKILL.md) (live or trace diagnostics), [prototype](../prototype/SKILL.md) (disposable experiment), [perf](../perf/SKILL.md) (measured performance), [domain-modeling](../domain-modeling/SKILL.md) (glossary/ADRs), or [architect](../architect/SKILL.md) (unsettled boundaries/shapes; note `architect` proceeds within approved scope unless the user requests a sketch checkpoint).

## Asking questions (terminal fast path vs browser)

- **Fast path (1-2 text-only questions):** Ask directly in the terminal using the available structured user-question tool (or concise chat if unavailable) without launching `lavagna`.
- **Multi-question or visual/interactive rounds:** Run `lavagna check`. On exit 0, load [browser-rounds.md](references/browser-rounds.md) for the phase; otherwise use the terminal.
- Put the recommended option first without presenting it as mandatory, keep alternatives in the options field, batch independent frontier questions together, and sequence dependent ones. Stop and recompute the frontier whenever user feedback corrects an assumption.

## Checkpoint and handoff

- **Normal completion:** When the frontier is empty, recap settled decisions, disclosed technical choices and rationale, decisive evidence, rejected options, and open risks. Confirm with the user (or via `lavagna` confirmation + `lavagna close`). Report the recommended next phase and stop; do not auto-start `to-spec` or `implement`.
- **Open-frontier handoff to `wayfinder`:** When breadth-first grilling reveals genuine multi-session fog that stays open, pause cleanly and hand the design tree to [wayfinder](../wayfinder/SKILL.md) to chart decision tickets.

For an agent-facing return, use the `Decision` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#decision).

Completion: either the frontier is empty and confirmed, or remaining open frontier branches are explicitly handed off to `wayfinder`.
