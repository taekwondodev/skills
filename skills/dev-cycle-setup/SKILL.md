---
name: dev-cycle-setup
description: Configure or refresh portable AGENTS.md, issue tracker, labels, delivery policy, review checks, and domain docs for dev-cycle.
disable-model-invocation: true
---

# Dev Cycle Setup

Scaffold or refresh the per-repo files used by `dev-cycle` workflows: `AGENTS.md`, `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, `docs/agents/delivery.md`, `docs/agents/domain.md`, and optional `docs/agents/review-rules.json`. Follow `writing-for-agents` prose rules when generating files.

## 1. Explore the repo

Inspect live state before asking questions:
- `git remote -v`, active branch, default remote branch, branch protection, PR templates, and any existing `docs/agents/*`.
- If a GitHub remote exists, inspect existing issue labels via `github-cli`.
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/`, build/lint/test/CI commands, and monorepo signals (multiple packages/crates with separate `src/`).
- Existing repo-global agent instruction files (`AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, `.gemini/GEMINI.md`, `.hermes/HERMES.md`, `.hermes/.hermes.md`, `.cursorrules`, global `.cursor/rules/*`, `.github/copilot-instructions.md`). Exclude `AGENTS.override.md`, path-scoped rules, and subdirectory rules. If existing files contain rules, domain terms, or ADRs to merge/migrate, load [migration.md](references/migration.md).
- If `AGENTS.md` or `docs/agents/` already exists, load [refresh.md](references/refresh.md) to audit context drift and hygiene.

## 2. Present findings and batch choices

Summarize what exists, what is missing, and any drift or broken context on already-configured repos (broken links in `AGENTS.md`/`docs/agents/*`, stale `review-rules.json`, new tests/CI, or changed default branches). Present unresolved choices together in **one concise batch** with recommended defaults (skipping anything already settled):
- **Issue tracker:** GitHub Issues (seeded from [templates/issue-tracker-github.md](templates/issue-tracker-github.md)), or skip tracker and label files for local-only or non-GitHub repos. If no GitHub remote exists and the user wants GitHub Issues, ask whether to create a private GitHub repo (defer `repo create` until step 4).
- **Issue labels (GitHub Issues only):** Seed from [templates/triage-labels.md](templates/triage-labels.md) and list any labels from that template (plus `wayfinder:map` if using `wayfinder`) missing on the GitHub repo to create idempotently in step 4.
- **Domain docs:** Default to single-context (`GLOSSARY.md` + `docs/adr/` at root); offer multi-context (`GLOSSARY-MAP.md`) only when monorepo signals exist. Seed from [templates/domain.md](templates/domain.md).
- **Delivery and verification:** Preserve existing policy or ask for default route (`direct` vs `pr`), target refs, discovered remote CI (`none` if absent), and verification commands. Place the 1-3 canonical build/lint/test commands in `AGENTS.md` (so small fast-path tasks see them without loading `delivery.md`), and keep `docs/agents/delivery.md` (seeded from [templates/delivery.md](templates/delivery.md)) focused on route, refs, and remote CI. If no test runner, linter, or typechecker exists yet, note the gap and suggest choosing a minimal baseline via `coding-standards` (never install tools unprompted).
- **Code-review Layer 0 checks (optional):** Offer to seed `docs/agents/review-rules.json` with discovered fast check commands (`{"checks": [...]}`) for `code-review`, and optionally wire its pre-push receipt hook.
- **Migration / conflicts** (only if [migration.md](references/migration.md) ran): surface any conflicting rules and proposed placements.

## 3. Confirm drafts

Show the drafted `AGENTS.md` (thin `## Dev cycle` pointers plus canonical verification commands), `docs/agents/*` (for refreshes, show only minimal diffs while preserving custom repo policies), missing GitHub labels to create, any proposed repo creation or hook changes, and any migrated glossary/ADR entries. Let the user edit before writing or running external commands.

## 4. Write and verify

1. Perform any confirmed repo creation and create confirmed missing GitHub labels via `github-cli`.
2. Write or update confirmed `docs/agents/*`, any migrated glossary/ADR files, and root `AGENTS.md` (leaving other existing harness rule files untouched). Add `HANDOFF.md` to `.gitignore` if not already ignored.
3. Verify every relative link/pointer resolves, any `docs/agents/review-rules.json` parses as valid JSON, and any confirmed check or hook runs cleanly.

Completion: confirmed files and GitHub setup are written, links and checks pass, and remaining gaps are reported concisely.
