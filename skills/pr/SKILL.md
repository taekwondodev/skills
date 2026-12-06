---
name: pr
description: Create, update, or land pull requests with minimal, human-focused descriptions.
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

## 3. Draft the description

Load [description.md](references/description.md) and draft the PR body from the verified diff and any linked spec or issue. Keep linked issues open until the PR actually merges.

## 4. Publish or update

1. Push the verified head to the source remote without force.
2. Create or update the PR via `github-cli` using explicit `--repo`, `--head`, `--base`, `--title`, and `--body-file` (use `--draft` only when requested or when review/checks are incomplete).
3. Verify the PR URL, head SHA, and state from the response (issue a single view call only if creation/edit output omitted required fields).

## 5. Return or land

- If the user asked to **open or update** the PR, stop and reply with only the PR URL (plus any blocker if publish was incomplete). Do not repeat the PR body or summarize the work, and do not prompt to land unless asked.
- If the user asked to **land** the PR, load [landing.md](references/landing.md).

Completion: PR is published or updated (URL, head SHA, and state verified) with only the PR URL and any blockers returned, or landed via [landing.md](references/landing.md).
