---
name: dev-cycle-setup
description: Configure portable AGENTS.md, issue tracker, triage labels, delivery policy, and domain docs for dev-cycle.
disable-model-invocation: true
---

# Dev Cycle Setup

Scaffold the per-repo files used by `dev-cycle` workflows: `AGENTS.md`, `docs/agents/issue-tracker.md`, `docs/agents/triage-labels.md`, `docs/agents/delivery.md`, and `docs/agents/domain.md`. Follow `writing-for-agents` prose rules when generating files.

## 1. Explore the repo

Inspect live state before asking questions:
- `git remote -v`, active branch, default remote branch, branch protection, PR templates, and any existing `docs/agents/*`.
- `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/`, build/lint/test/CI commands, and monorepo signals (multiple packages/crates with separate `src/`).
- Existing repo-global agent instruction files (`AGENTS.md`, `CLAUDE.md`, `.claude/CLAUDE.md`, `.gemini/GEMINI.md`, `.hermes/HERMES.md`, `.hermes/.hermes.md`, `.cursorrules`, global `.cursor/rules/*`, `.github/copilot-instructions.md`). Exclude `AGENTS.override.md`, path-scoped rules, and subdirectory rules. If existing files contain rules, domain terms, or ADRs to merge/migrate, load [migration.md](references/migration.md).

## 2. Present findings and batch choices

Summarize what exists vs what is missing, and present all unresolved setup choices together in **one concise batch** with recommended defaults (skipping anything already settled):
- **Issue tracker:** GitHub Issues (seeded from [issue-tracker-github.md](issue-tracker-github.md)). If no GitHub remote exists yet, ask whether to create a private GitHub repo (defer actual `repo create` until after step 3 confirmation).
- **Issue labels:** Seed from [triage-labels.md](triage-labels.md).
- **Domain docs:** Default to single-context (`GLOSSARY.md` + `docs/adr/` at root); offer multi-context (`GLOSSARY-MAP.md`) only when monorepo signals exist. Seed from [domain.md](domain.md).
- **Delivery policy:** Preserve existing policy or ask for default route (`direct` vs `pr`), target refs, and discovered verification gates. Seed from [delivery.md](delivery.md).
- **Migration / conflicts** (only if [migration.md](references/migration.md) ran): surface any conflicting rules and proposed placements.

## 3. Confirm drafts

Show the drafted `AGENTS.md` (with `## Dev cycle` pointers only), `docs/agents/*.md`, any proposed repo creation or tooling changes, and any migrated glossary/ADR entries. Let the user edit before writing or running external commands.

## 4. Write and verify

1. Perform any confirmed repo creation via `github-cli`.
2. Write confirmed `docs/agents/*.md`, any migrated glossary/ADR files, and root `AGENTS.md` (leaving other existing harness rule files untouched). Add `HANDOFF.md` to `.gitignore` if not already ignored.
3. Verify every relative link/pointer resolves and any confirmed check/hook runs cleanly.

Report configured files, verified checks, and any unresolved gaps concisely.
