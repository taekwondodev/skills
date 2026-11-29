---
name: principles
description: Index of engineering principles grouped by decision type.
disable-model-invocation: true
---

# Engineering Principles

Load only the thematic reference that governs the current decision. Record the choice it changed, not an inventory of every principle.

| When deciding on... | Read | Covers |
|---|---|---|
| Types, schemas, domain models, validation, adapters, security defaults | [types-and-boundaries.md](references/types-and-boundaries.md) | Model the Domain, Boundary Discipline, Type System Discipline |
| Diff size, refactoring, readability, comments, style vs runtime cost | [scope-and-readability.md](references/scope-and-readability.md) | Laziness Protocol, Subtract Before You Add, Minimize Reader Load, Style Serves Outcomes |
| Migrations, legacy API removal, sweeps, retries, shared mutable state | [migrations-and-concurrency.md](references/migrations-and-concurrency.md) | Migrate Callers and Converge, Sequence Verifiable Units, Make Operations Idempotent, Separate Before Serializing Shared State |
| Verification proportionality, debugging, root causes, repeated failures | [verification-and-debugging.md](references/verification-and-debugging.md) | Prove It Works, Fix Root Causes |
| Tooling/codemods, recurring fixes, human checkpoints, UX tradeoffs | [automation-and-autonomy.md](references/automation-and-autonomy.md) | Build the Lever, Encode Lessons in Structure, Never Block on the Human, Experience First |

For measurement validity and benchmark claims, read [benchmark-checklist.md](../perf/references/benchmark-checklist.md).
