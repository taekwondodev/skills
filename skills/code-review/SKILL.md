---
name: code-review
description: Review diffs and designs for standards, spec fidelity, and adversarial risks.
---

# Code Review

Review a completed unit against a fixed base, or review a design artifact, across three core axes plus a conditional testing axis:

- **Standards:** project conventions, design quality, maintainability, and Markdown doc audits.
- **Spec:** fidelity to approved behavior, scope, and acceptance criteria.
- **Testing (conditional, when test files change):** proof validity, determinism, and proportion of added or modified tests.
- **Adversarial:** unsafe assumptions, missed consumers, and unproven safety or runtime claims.

Tools supply mechanical evidence; reviewers evaluate what tools cannot prove. Review is read-only unless running inside an implementation loop or explicitly asked to apply fixes.

## Scope and fast path

Always run `python3 <skill-dir>/scripts/review_gate.py pin` from the target repo root (or pass `--repo <path>`) first. It pins the scope, runs cached Layer 0 checks, and evaluates mechanical risk triggers without gating by diff size alone.

- **Small fast path:** review inline without loading [result-contract.md](references/result-contract.md) only when `pin` reports `mechanical_triggers_clear: true` and `critical_path_files: []`, all [Small fast-path criteria](../dev-cycle/SKILL.md#ground-size-and-check-clarity) hold (no high-risk boundaries), and no agent caller requires structured output. Otherwise exit the fast path.
- **Medium, Large, or any `critical_path_files` / mechanical trigger / high-risk boundary:** run an independent semantic reviewer after Layer 0 checks pass, passing [result-contract.md](references/result-contract.md) and assigned axis references by path instead of preloading them into coordinator context (load [result-contract.md](references/result-contract.md) inline only when delegation is unavailable or an agent caller requires structured output).
  - Default: assign the semantic reviewer `standards`, `spec`, `testing` (when `changed_test_files` is non-empty), and [risk-gate.md](references/risk-gate.md). (Non-empty `critical_path_files` exits the fast path into this semantic review without forcing parallel adversarial dispatch on its own.)
  - Parallel high-risk path: when mechanical risk triggers (`triggered_rules`) fired or the change touches a high-risk boundary and current check evidence does not already cover that risk path, dispatch [adversarial.md](references/adversarial.md) in parallel (owning [risk-gate.md](references/risk-gate.md#decide) and investigation) and assign the semantic reviewer `standards`, `spec`, and `testing` (when `changed_test_files` is non-empty).
- **Direct adversarial request:** load [adversarial.md](references/adversarial.md) directly.
- Report unavailable independence explicitly; an inline pass is never labeled independent.

## 1. Pin the inputs

Run `python3 <skill-dir>/scripts/review_gate.py pin` to produce `/tmp/code-review/<repo-id>/manifest.json` and a reviewed snapshot:

- **Diff review:** `pin --base <ref>` (plus `--check "<cmd>"` or optional per-repo `docs/agents/review-rules.json` for Layer 0 checks, `critical_paths` globs, and custom trigger overrides). Stops non-zero on an invalid base, empty diff, or failing Layer 0 checks (exit 2). For inline reviews, read `git diff <base_sha>` directly; when delegating, rely on the manifest (`diff_stat`, `changed_files`, `changed_test_files`, `changed_doc_files`, `critical_path_files`, `untracked_files`, `triggered_rules`) instead of pulling the full diff into coordinator context.
- **Design or doc review:** `pin --mode design --target <path>` pins target files and content hash without git diff commands.

Locate the approved contract (spec, ticket, expected line, or issue). If none exists, skip Spec and record that limit. Cached Layer 0 results from `pin` stay valid while `tree_hash` is unchanged; do not re-run checks whose current evidence already covers the reviewed revision.

## 2. Review axes

Give delegated reviewers the manifest fields (`base_sha`, `diff_command` or a diff snapshot if the reviewer lacks shell access, `changed_test_files`, `changed_doc_files`, `critical_path_files`, `untracked_files`, `triggered_rules`), assigned axes, contract, Layer 0 check evidence, and paths to [result-contract.md](references/result-contract.md) and any assigned axis references. Reviewers read sources directly. Doc and test audits below run in both inline and delegated reviews without forcing small edits out of the fast path.

- **Standards:** check project conventions, active design principles, measurable project goals, and non-goals (`AGENTS.md` and `docs/ARCHITECTURE.md` when present), plus approved design. When the diff adds or modifies Markdown files (`changed_doc_files` non-empty), apply [audit.md](../writing-for-agents/references/audit.md). For concrete design concerns, load only the relevant file from [principles](../principles/SKILL.md). A `hard` violation cites a binding project convention, contract, safety rule, or active invariant/non-goal violated on a concrete hunk without an approved contract authorizing that change; when the approved contract intentionally revises or retires a principle or non-goal, do not block on the old rule, and instead verify its doc and mechanical owners are updated consistently (flagging leftover contradictions as `hard`). Report unmeasured critical-path changes, complexity outside the critical path without observed evidence, or other design issues as `smell` (or `consider` under `adversarial` when a product tradeoff needs user escalation; load [Style Serves Outcomes](../principles/references/scope-and-readability.md#style-serves-outcomes) only on contested style-vs-runtime tradeoffs, and [Minimize Reader Load](../principles/references/scope-and-readability.md#minimize-reader-load) when a diff adds to or reveals repeated filename-prefix accumulation in a flat directory). Cross-file structural layout debt is always non-blocking (`smell` under `standards`, or `consider` under `adversarial`), never `hard` or `act_on`. When a mechanical check (linter config, custom policy/AST rule, guardrail/doc-integrity test, or `docs/agents/review-rules.json` `checks`/`critical_paths`) could enforce a recurring or checkable principle so superseded prose can be deleted, record it under `### rule-proposals` per [result-contract.md](references/result-contract.md#format).
- **Spec:** compare behavior against the approved contract. A blocking finding cites a written requirement or scope limit and shows how normal use violates it. When the contract lists numbered acceptance criteria (`AC-1`, `AC-2`, ...), include the traceability table defined in [result-contract.md](references/result-contract.md#format).
- **Testing (when test files change):** always audit every added or modified test per [audit.md](../testing/references/audit.md#change-audit).
- **Risk gate and Adversarial:** apply [risk-gate.md](references/risk-gate.md) when assigned. For unresolved significant claims, run a probe, add a targeted or property/exhaustive check per [testing](../testing/SKILL.md#proportion-and-tooling), or dispatch [adversarial.md](references/adversarial.md). Reuse current `blast-radius` evidence when available.

## 3. Resolve, verify gate, and close

For delegated or mechanically triggered reviews, validate the merged review markdown with `python3 <skill-dir>/scripts/review_gate.py verify --input <file-or-stdin>` (adding `--spec <path>` or `--ac AC-N` when numbered acceptance criteria exist, and `--waiver <axis>:<reason>` only after explicit user approval). This checks `tree_hash` freshness, required axes, coverage gates, zero open blockers, anchor existence, and AC coverage.

For standalone review requests, return the findings and stop without editing code. Inside an implementation loop or when fixes are requested, route findings as follows:

- **Blocking findings (`hard`, all `spec`, `act_on`):** block delivery until resolved or explicitly waived by the user. Before applying fixes for blockers or verifying fixes, load [closing-pass.md](references/closing-pass.md).
- **Smells (`smell`):** apply fixes strictly within the reviewed diff, or dismiss with a short reason when the change hurts runtime cost or clarity without real benefit (route cross-file structural layout debt via the out-of-scope rule below).
- **Linter/tool encoding and out-of-scope edits:** changing project linter configuration, adding custom policy/AST rules or doc-integrity checks, editing `docs/agents/review-rules.json`, adding tools/dependencies, reorganizing directory layout across files, or autofixing files outside the reviewed diff always requires user approval before editing. Surface `### rule-proposals` and structural layout notes after the unit closes as optional follow-ups.
- **Judgment calls (`consider`):** escalate to the user; never auto-expand scope.
- **Coverage gates:** `partial` or `unavailable` requires resolution or explicit user acceptance before delivery. `skipped` is valid only for a missing Spec contract or a justified [risk-gate.md](references/risk-gate.md) skip.

Completion: `pin` ran on the reviewed revision, every required axis is accounted for, delegated/triggered reviews passed `verify` (or blockers are reported/escalated), and remaining limits are explicit.
