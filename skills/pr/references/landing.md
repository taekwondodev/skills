# Landing a Pull Request

Load only when the user explicitly requests landing/merging a published PR. Landing merges an already-reviewed revision and cleans up local state; it never silently edits code, mutates tests, or pushes unreviewed commits.

## 1. Verify PR state

Read the PR state (`state`, `isDraft`, `mergeable`, `baseRefName`, `headRefOid`, `mergeCommit`, `title`, `statusCheckRollup`) via `github-cli`.

- Already merged (`MERGED`): record `mergeCommit.oid` and skip to step 3 for remaining local cleanup.
- Open, not draft, `MERGEABLE`, `headRefOid` matches the locally reviewed and verified revision, and required checks pass (or none configured): continue to step 2.
- Any other state (failing/pending checks, unreviewed head SHA, conflicts, draft): report the exact blocker and stop without merging. Do not block synchronously waiting on long remote CI runs unless the user explicitly asked to wait.

## 2. Merge

Merge through the GitHub API with the verified `headRefOid` pinned (`sha` field), using the merge method allowed by repository policy and [history.md](history.md) (defaulting to squash when repo policy prefers squash, preserving a clean summary and issue references in the commit title/message).

Verify from the merge response (or one readback if ambiguous) that `state` is `MERGED` and record `mergeCommit.oid`.

## 3. Update local base checkout

In the primary checkout, run `git status --short --branch`. If uncommitted changes exist, report them and stop without modifying the checkout. When clean, switch to the base branch, fetch the remote, and fast-forward merge (`git merge --ff-only`). Stop and report if the base diverged.

## 4. Clean up task worktrees and branch safely

Check worktrees recorded for this task against `git worktree list`:

- For each recorded task worktree holding the task branch, inspect `git status --porcelain` inside that worktree **first**.
- **If clean:** remove it with `git worktree remove -- <path>` (no `--force`).
- **If dirty (uncommitted or untracked changes):** leave it untouched, report its path and dirty files, and skip branch deletion. Never force-delete uncommitted work.
- If no worktree holds the task branch, delete the merged branch with `git branch -d <task-branch>` (use `-D` only after confirming the PR's merge commit is on the updated base).

## 5. Verify issue closure and clean labels

For each expected closing issue, confirm it closed on merge (closing it only if GitHub did not auto-close it due to repo rules), strip active workflow labels (`in-flight`, `parked`, `ready-for-agent`, `needs-grilling`) while preserving category labels (`bug`, `enhancement`), and report its final state.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../../writing-for-agents/references/agent-results.md#delivery).

Completion: PR is merged with merge SHA recorded, local base is updated (or blocker reported), clean worktrees/branch are removed without discarding dirty work, and closing issues are verified with workflow labels stripped.
