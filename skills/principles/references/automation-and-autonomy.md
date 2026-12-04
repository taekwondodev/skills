# Automation, Structure, and Autonomy

## Build the Lever

Move non-trivial mechanical work from agents to tools and reserve agent effort for judgment.

- Reuse existing project commands, linters, or codemods before writing a new script.
- Build the smallest missing script only within approved scope. Trivial edits need no tool, and judgment calls do not become mechanical by scripting them.
- For a new mechanical script, verify it on one representative unit first and make it safe to rerun.
- Prefer a deterministic tool over subagent fan-out. When fanning out, give delegates explicit scope, write boundaries, and checkable completion criteria.
- Show the tool used and its observed output; commit the script only if it outlives the session.
- **Scope cap:** If the lever's own code or tests outgrow the change it performs, stop and ask the user before continuing.

## Encode Lessons in Structure

When the same correction recurs, encode it in a mechanism instead of repeating prose instructions.

1. Check whether a type, lint or custom policy/AST rule, banned API, schema check, doc-integrity test, metadata flag, or script can enforce the lesson.
2. Prefer the strongest feasible mechanism: unrepresentable type -> compile/lint/doc-integrity/CI check -> canonical helper -> runtime check. Make lint and policy diagnostics self-teaching (name the violated rule, preferred replacement, and ADR when applicable) so zero-context agents learn at edit time, and delete superseded prose once mechanically enforced.
3. When encoding a rule changes project tooling configuration or affects code outside the active diff, get user approval first.
4. If the lesson requires judgment, keep the prose short and add one concrete failure example.

## Never Block on the Human

Classify every apparent choice by dominance and reversibility rather than by topic label alone.

- **Act autonomously:** Observable facts (inspect code, docs, tracker, or runtime), reversible local preparation, and obvious local implementation details.
- **Decide and disclose:** Technical, architectural, or internal-contract choices where one option clearly dominates for simplicity, codebase fit, or performance. Pick the dominant option and state what you chose and why at the next checkpoint instead of inventing strawman alternatives.
- **Ask the user:** Genuine product, UX, or scope tradeoffs without a dominant winner, and high-cost or hard-to-reverse boundaries (persisted formats, public contracts, security policy, irreversible external actions) that are not already settled. Reversibility is not authorization to decide a genuine user-owned tradeoff.

## Experience First

When implementation convenience conflicts with consumer experience, choose the better experience.

- Justify every feature, control, and option; fewer polished capabilities beat many rough ones.
- Tighten the core workflow: every step should serve the user's goal or get out of the way.
- Treat end users, library/API callers, and future maintainers as consumers and evaluate friction from their perspective.
