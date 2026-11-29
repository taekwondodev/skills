---
name: code-review
description: Review diffs and designs for standards, spec fidelity, and adversarial risks.
---

# Code Review

Review a completed unit against a fixed base, or review a design artifact, across three axes:

- **Standards:** project conventions, design quality, maintainability, and test quality.
- **Spec:** fidelity to approved behavior, scope, and acceptance criteria.
- **Adversarial:** unsafe assumptions, missed consumers, and unproven safety or runtime claims.

Tools supply mechanical evidence; reviewers evaluate what tools cannot prove. Review is read-only unless running inside an implementation loop or explicitly asked to apply fixes.

## Scope and fast path

- **Small change:** review inline without loading [result-contract.md](references/result-contract.md) unless an agent caller requires structured output. Run [risk-gate.md](references/risk-gate.md) only if the change touches persisted data, external contracts, concurrency, or security.
- **Medium or large change:** load [result-contract.md](references/result-contract.md) and run an independent semantic reviewer after unit checks pass.
  - Default: assign the semantic reviewer `standards`, `spec`, and [risk-gate.md](references/risk-gate.md).
  - Parallel high-risk path: when the change touches a security boundary, persisted format, shared external contract, or concurrency and current check evidence does not already cover that risk path, dispatch [adversarial.md](references/adversarial.md) in parallel (owning [risk-gate.md](references/risk-gate.md#decide) and investigation) and assign the semantic reviewer `standards` and `spec` only.
- **Direct adversarial request:** load [adversarial.md](references/adversarial.md) directly.
- Report unavailable independence explicitly; an inline pass is never labeled independent.

## 1. Pin the inputs

- **Diff review:** resolve the fixed base (`git rev-parse`, `git merge-base <base> HEAD`) and inspect scope (`git status --short`, `git log --oneline <base>..HEAD`). For inline reviews, read `git diff` directly; when delegating, inspect `git diff --stat` instead of pulling the full diff into coordinator context. Stop on an invalid base or empty diff.
- **Design or doc review:** pin the target artifact path and revision, skipping git diff commands.

Locate the approved contract (spec, ticket, expected line, or issue). If none exists, skip Spec and record that limit. Inspect supplied check outputs; treat a check as covered only while it matches the current diff and config. Do not re-run checks whose current evidence already covers the reviewed revision.

## 2. Review axes

Give delegated reviewers the base ref, diff command (or a diff snapshot if the reviewer lacks shell access), untracked paths, assigned axes, contract, check evidence, and [result-contract.md](references/result-contract.md). Reviewers read sources directly.

- **Standards:** check project conventions, approved design, and [testing](../testing/SKILL.md#anti-patterns-to-avoid) (only when tests changed). For concrete design concerns, load only the relevant file from [principles](../principles/SKILL.md). A `hard` violation cites a binding project convention, contract, or safety rule violated on a concrete hunk; report other design issues as `smell` (load [Style Serves Outcomes](../principles/references/scope-and-readability.md#style-serves-outcomes) only on contested style-vs-runtime tradeoffs). When a mechanical rule could prevent recurrence, propose encoding it by naming tool, rule, and config file.
- **Spec:** compare behavior against the approved contract. A blocking finding cites a written requirement or scope limit and shows how normal use violates it.
- **Risk gate and Adversarial:** apply [risk-gate.md](references/risk-gate.md) when assigned. For unresolved significant claims, run a probe, select a check via [selection.md](../formal-verification/references/selection.md), or dispatch [adversarial.md](references/adversarial.md). Reuse current `blast-radius` evidence when available.

## 3. Resolve and close

For standalone review requests, return the findings and stop without editing code. Inside an implementation loop or when fixes are requested, route findings as follows:

- **Blocking findings (`hard`, all `spec`, `act_on`):** block delivery until resolved via [closing-pass.md](references/closing-pass.md) or explicitly waived by the user.
- **Smells (`smell`):** apply fixes strictly within the reviewed diff, or dismiss with a short reason when the change hurts runtime cost or clarity without real benefit.
- **Linter/tool encoding and out-of-scope edits:** changing project linter configuration, adding tools/dependencies, or autofixing files outside the reviewed diff always requires user approval before editing.
- **Judgment calls (`consider`):** escalate to the user; never auto-expand scope.
- **Coverage gates:** `partial` or `unavailable` requires resolution or explicit user acceptance before delivery. `skipped` is valid only for a missing Spec contract or a justified [risk-gate.md](references/risk-gate.md) skip.

Before applying fixes for blockers or verifying fixes, load [closing-pass.md](references/closing-pass.md).

Completion: every required axis is accounted for, blocking findings are reported (or resolved/escalated when fixing), and remaining limits are explicit.
