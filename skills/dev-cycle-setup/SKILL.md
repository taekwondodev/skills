---
name: dev-cycle-setup
description: Scaffold, migrate, or audit a repository's portable AGENTS.md and dev-cycle configuration.
disable-model-invocation: true
---

# Dev Cycle Setup

Scaffold or refresh the per-repo files used by `dev-cycle` workflows: `AGENTS.md`, `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, `docs/agents/delivery.md`, `docs/agents/domain.md`, and optional `docs/agents/review-rules.json`. Follow `writing-for-agents` prose rules when generating files.

## 1. Explore the repo

Inspect live state before asking questions:
- `git remote -v`, active branch, default remote branch, branch protection, PR templates, and any existing `docs/agents/*`.
- If a GitHub remote exists, inspect existing issue labels via `github-cli`.
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/ARCHITECTURE.md`, `docs/adr/`, build/lint/test/CI commands, and monorepo signals (multiple packages/crates with separate `src/`).
- Existing repo-global agent instruction files (such as `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`, `.github/copilot-instructions.md`, or other tool-specific root instruction files), excluding `AGENTS.override.md`, path-scoped rules, and subdirectory rules. If existing files contain rules, domain terms, or ADRs to merge/migrate, load [migration.md](references/migration.md).
- If `AGENTS.md` or `docs/agents/` already exists, load [refresh.md](references/refresh.md) to audit context drift and hygiene.

## 2. Present findings and batch choices

Summarize what exists, what is missing, and any drift surfaced by [refresh.md](references/refresh.md) on already-configured repos. Present unresolved choices together in **one concise batch** with recommended defaults (skipping anything already settled):
- **Issue tracker:** GitHub Issues (seeded from [templates/issue-tracker-github.md](templates/issue-tracker-github.md)), or skip tracker and label files for local-only or non-GitHub repos. If no GitHub remote exists and the user wants GitHub Issues, ask whether to create a private GitHub repo (defer `repo create` until step 4).
- **Issue labels (GitHub Issues only):** Seed from [templates/triage-labels.md](templates/triage-labels.md) and list any labels from that template (plus `wayfinder:map`, `wayfinder:research`, `wayfinder:decision`, and `wayfinder:prerequisite` if using `wayfinder`) missing on the GitHub repo to create idempotently in step 4.
- **Project design and domain docs:** Default to single-context (`GLOSSARY.md` + `docs/adr/` at root); offer multi-context (`GLOSSARY-MAP.md`) only when monorepo signals exist. Seed from [templates/domain.md](templates/domain.md). Note whether a project compass exists in `AGENTS.md` / `docs/ARCHITECTURE.md` without running a design interview; point to `project-design` when the user wants to define or revise one.
- **Delivery and verification:** Preserve existing policy or ask for default route (`direct` vs `pr`), target refs, discovered remote CI (`none` if absent), and verification commands. Keep `docs/agents/delivery.md` (seeded from [templates/delivery.md](templates/delivery.md)) focused on route, refs, and remote CI, and keep verification commands in their single owner per [audit.md](../writing-for-agents/references/audit.md#placement). If no test runner, linter, or typechecker exists yet, note the gap and suggest choosing a minimal baseline via `empirical-evaluate` (never install tools unprompted).
- **Code-review Layer 0 checks (optional):** Offer to seed `docs/agents/review-rules.json` with discovered fast check commands (`{"checks": [...]}`) and optional `critical_paths` globs for `code-review`, and optionally wire a lightweight relative-link and ADR-index doc-integrity check when `docs/` or `docs/adr/` exists.
- **Migration / conflicts** (only if [migration.md](references/migration.md) ran): surface any conflicting rules and proposed placements.

## 3. Confirm drafts

Show the drafted `AGENTS.md` (scoped per [audit.md](../writing-for-agents/references/audit.md#placement) Level 7, omitting boilerplate subsections for conventional `docs/agents/*` paths or default single-context layout), `docs/agents/*` (for refreshes, show only minimal diffs while preserving custom repo policies), missing GitHub labels to create, any proposed repo creation or doc-integrity check changes, and any migrated glossary/ADR entries. Let the user edit before writing or running external commands.

## 4. Write and verify

1. Perform any confirmed repo creation and create confirmed missing GitHub labels via `github-cli`.
2. Write or update confirmed `docs/agents/*`, any migrated glossary/ADR files, and root `AGENTS.md` (leaving other existing harness rule files untouched). Add `HANDOFF.md` to `.gitignore` if not already ignored.
3. Verify every relative link/pointer resolves, any `docs/agents/review-rules.json` parses as valid JSON, and any confirmed check runs cleanly.

Completion: confirmed files and GitHub setup are written, links and checks pass, and remaining gaps are reported concisely.
