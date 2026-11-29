---
name: retro
description: Review a coding session and propose ranked improvements to project context, checks, docs, and skills.
disable-model-invocation: true
---

# Retro

Conduct a retrospective on a coding session to produce a ranked list of concrete improvements to project context, automated checks, docs, skills, or tools. Stop at ranked proposals; accepted items become their own tasks.

## Procedure

1. Load [authoring.md](../writing-for-agents/references/authoring.md) for context-pointer, hierarchy, and no-op criteria.
2. Inspect the target session (defaulting to the current one, or retrieving the named session log). For large transcripts, delegate chunked extraction of tool calls, failures, and user corrections to a subagent rather than flooding main context.
3. Hunt improvements across the categories below, tying each candidate to a concrete session moment and checking the live repo first (unwired or broken existing checks beat inventing duplicates).
4. Rank proposals by severity with category, session evidence, target file/config, and proposed change.

## Categories

- **Navigation:** Missing context pointers or hidden file dependencies that caused slow search.
- **Automated checks:** Errors a linter, typecheck, test, pre-commit hook, or CI check could have caught (flag repos with zero guardrails).
- **Coding standards:** Mechanical mistakes -> propose deterministic checks per [Encode Lessons in Structure](../principles/references/automation-and-autonomy.md#encode-lessons-in-structure); genuine judgment calls -> concise review conventions.
- **Project context / No-ops:** Bloated always-loaded rules or no-op instructions that belong in checks, references, or deletion.
- **Tool economy & information access:** Expensive/redundant tool calls, noisy CLIs, or missing logs/observability.

Completion: every candidate cites concrete session evidence, names its exact target location, and is ranked by severity.
