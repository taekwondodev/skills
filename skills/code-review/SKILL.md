---
name: code-review
description: Review diffs and designs for standards, spec fidelity, and adversarial risks without repeating verified checks.
---

# Code Review

Review a completed unit against a fixed base across three axes:

- **Standards:** project conventions, design quality, maintainability, and test quality.
- **Spec:** fidelity to approved behavior, scope, and acceptance criteria.
- **Adversarial:** unsafe assumptions, missed consumers, and unproven safety or runtime claims.

Tools supply mechanical evidence; reviewers evaluate what tools cannot prove.

## Scope and fast path

- **Small change:** review inline without loading [result-contract.md](references/result-contract.md) unless an agent caller requires structured output. Run [risk-gate.md](references/risk-gate.md) only if the change touches persisted data, external contracts, concurrency, or security.
- **Medium or large change:** load [result-contract.md](references/result-contract.md) and run an independent semantic reviewer (Standards, Spec, and [risk-gate.md](references/risk-gate.md)) after unit checks pass. When obvious high-risk signals exist (security boundary, persisted format, shared external contract), dispatch the [adversarial pass](references/adversarial.md) in parallel with semantic review instead of waiting serially.
- **Direct adversarial request:** load [adversarial.md](references/adversarial.md) directly.
- Report unavailable independence explicitly; an inline pass is never labeled independent.

## 1. Pin the inputs

Resolve the fixed base (`git rev-parse`, `git merge-base <base> HEAD`) and inspect committed, staged, unstaged, and untracked changes (`git diff`, `git status --short`, `git log`). Stop on an invalid base or empty diff.

Locate the approved contract (spec, ticket, expected line, or issue). If none exists, skip Spec and record that limit. Inspect supplied check outputs; treat a check as covered only while it matches the current diff and config. Do not re-run checks whose current evidence already covers the reviewed revision.

## 2. Review axes

Give delegated reviewers the base ref, diff command, untracked paths, assigned axes, contract, check evidence, and [result-contract.md](references/result-contract.md). Reviewers read sources directly.

- **Standards:** Check project conventions, approved design, and `testing` (when tests changed). For concrete design concerns, load only the relevant file from [principles](../principles/SKILL.md) or [standards-review.md](references/standards-review.md). A `hard` violation requires a binding rule plus concrete hunk; report other design issues as `smell` checked against [Style Serves Outcomes](../principles/references/scope-and-readability.md#style-serves-outcomes). When a mechanical rule could prevent recurrence, *propose* encoding it per [Encode Lessons in Structure](../principles/references/automation-and-autonomy.md#encode-lessons-in-structure), naming tool, rule, and config file.
- **Spec:** Compare behavior against the approved contract using the [blocking threshold](references/result-contract.md#blocking-threshold).
- **Risk gate and Adversarial:** Apply [risk-gate.md](references/risk-gate.md). For unresolved significant claims, run a probe, select a check via [selection.md](../formal-verification/references/selection.md), or run [adversarial.md](references/adversarial.md). Reuse current `blast-radius` evidence when available.

## 3. Resolve and close

Route findings through [result-contract.md](references/result-contract.md). Before fixing blockers or verifying fixes, load [closing-pass.md](references/closing-pass.md).

Completion: every required axis is accounted for, blocking findings are resolved or escalated, and remaining limits are explicit.
