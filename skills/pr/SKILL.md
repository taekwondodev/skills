---
name: pr
description: Create, update, or land pull requests with visual, minimal descriptions.
disable-model-invocation: true
---

# Pull Request

Create, update, or land a GitHub PR when requested. Load `github-cli` for GitHub commands, readback, and fallback rules. Use plain English without em-dashes in PR titles and bodies.

## 1. Resolve branch, scope, and PR state

Load [delivery.md](../dev-cycle/references/delivery.md) if route, branch, or issue mapping is unresolved. Confirm every commit and file entering the PR belongs to this task; stop on unrelated commits or an empty diff.

- Reuse an existing open PR for the head/base pair on updates; ask if multiple PRs match or the prior PR was closed or merged.
- For description-only updates, inspect the existing PR's base and head without committing or pushing.

## 2. Verify readiness

Confirm verification and `code-review` cover the complete PR diff. If uncommitted task changes exist and committing is authorized, run [commit](../commit/SKILL.md) in `local-only` mode first; otherwise ask for commit approval. Re-run checks affected by post-review edits via [closing-pass.md](../code-review/references/closing-pass.md).

## 3. Draft the description

Load [description.md](references/description.md) and draft the PR body from the verified diff and any linked spec or issue. Keep linked issues open until the PR actually merges.

## 4. Publish or update

1. Push the verified head to the source remote without force.
2. Create or update the PR via `github-cli` with explicit target repo, head, base, and `--body-file` (use `--draft` only when requested or when review/checks are incomplete).
3. Confirm the PR URL, head SHA, and state.

## 5. Return or land

- **Open or update (human reply):** stop and reply with only the PR URL (plus any blocker if publish was incomplete). Do not repeat the PR body or summarize the work, and do not prompt to land unless asked.
- **Agent-facing return:** use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).
- **Land:** load [landing.md](references/landing.md).

Completion: PR is published or updated (URL, head SHA, and state confirmed) with only the PR URL and any blockers returned (or `Delivery` block to an agent caller), or landed via [landing.md](references/landing.md).
