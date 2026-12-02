---
name: pr
description: Create, update, or land pull requests with concise visual explanations.
disable-model-invocation: true
---

# Pull Request

Create, update, or land a GitHub PR when requested. Load `github-cli` for GitHub commands and fallback rules. Use plain English without em-dashes in PR titles and bodies.

## 1. Resolve branch, scope, and PR state

Load [delivery.md](../dev-cycle/references/delivery.md) if route, branch, or issue mapping is unresolved. Inspect `git status --short`, `git log <base>..HEAD`, and `git diff <base>...HEAD` to account for every commit and file entering the PR. Stop on unrelated commits or an empty diff.

- Check whether an open PR already exists for the head/base pair (reusing it on updates). Ask if multiple PRs match or if the prior PR was closed/merged.
- For description-only updates, inspect the existing PR's base/head without committing or pushing.
- For squash or history-cleanup questions, load [history.md](references/history.md).

## 2. Verify readiness

Confirm verification and `code-review` cover the complete PR diff. If uncommitted task changes exist and committing is authorized, run [commit](../commit/SKILL.md) in `local-only` mode first; otherwise ask for commit approval. Re-run checks affected by post-review edits via [closing-pass.md](../code-review/references/closing-pass.md).

If the user explicitly asked for a doc or test audit before opening the PR, run [writing-for-agents/references/audit.md](../writing-for-agents/references/audit.md) or [testing/references/audit.md](../testing/references/audit.md#change-audit) here before review closes, never silently during landing.

## 3. Draft the description

Load [description.md](references/description.md) and draft the PR body from the verified diff, issue, and actual checks (preserving any repo PR template and existing human edits on updates).

- Reference every covered implementation issue (use `Closes #N` for fully resolved issues targeting the default branch; non-closing refs for partial work, non-default bases, or when asked to keep open).
- Keep the issue open until the PR actually merges.

## 4. Publish or update

1. Push the verified head to the source remote without force.
2. Create or update the PR via `github-cli` using explicit `--repo`, `--head`, `--base`, `--title`, and `--body-file` (use `--draft` only when requested or when review/checks are incomplete).
3. Verify the PR URL, head SHA, state, and any remote CI check summary from the response (skip CI queries and waiting when `docs/agents/delivery.md` records `Remote CI: none`; issue a single view call only if creation/edit output omitted required fields). Keep local check evidence distinct from remote CI.

## 5. Land only if requested

- If the user asked to **open or update** the PR, stop and return the PR URL, summary, and check status. Do not prompt to land unless the user asked to land.
- If the user asked to **land** the PR, load [landing.md](references/landing.md).

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).

Completion: PR state, URL, head SHA, issue links, and check states are verified and reported.
