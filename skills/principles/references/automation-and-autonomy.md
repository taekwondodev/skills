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

1. Check whether a type, lint rule, banned API, schema check, metadata flag, or script can enforce the lesson.
2. Prefer the strongest feasible mechanism: unrepresentable type -> compile/lint/CI check -> canonical helper -> runtime check.
3. When encoding a rule changes project tooling configuration or affects code outside the active diff, get user approval first.
4. If the lesson requires judgment, keep the prose short and add one concrete failure example.

## Never Block on the Human

Proceed on observable facts and reversible preparation; stop for human-owned decisions.

- **Proceed, then present:** Run observable research, tests, and clearly scoped local work instead of asking permission to gather evidence.
- **Stop for human-owned decisions:** Product behavior, scope, public contracts, architecture direction, security policy, and irreversible external actions (force-push, destructive deletion, publishing externally) require explicit user choice before execution. Reversibility is not authorization to decide a human-owned question.

## Experience First

When implementation convenience conflicts with consumer experience, choose the better experience.

- Justify every feature, control, and option; fewer polished capabilities beat many rough ones.
- Tighten the core workflow: every step should serve the user's goal or get out of the way.
- Treat end users, library/API callers, and future maintainers as consumers and evaluate friction from their perspective.
