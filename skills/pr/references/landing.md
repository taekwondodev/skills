# Landing a Pull Request

Load only when the user explicitly requests landing/merging a published PR. Landing merges an already-reviewed revision and cleans up local state; it never silently edits code, mutates tests, or pushes unreviewed commits.

## 1. Verify PR state

Read the PR's state, draft/mergeability status, head SHA, base branch, and check rollup via `github-cli`.

- Already merged (`MERGED`): record the merge commit SHA and skip to step 3 for remaining local cleanup.
- Open, not draft, mergeable, head SHA matches the locally reviewed and verified revision, and required checks pass (or none configured): continue to step 2.
- Any other state (failing/pending checks, unreviewed head SHA, conflicts, draft): report the exact blocker and stop without merging. Do not block synchronously waiting on long remote CI runs unless the user explicitly asked to wait.

## 2. Merge

Merge through the GitHub API with the verified head SHA pinned (`sha` field), using the repository's allowed merge method (defaulting to squash when repo policy prefers squash, preserving a clean summary and issue references in the commit title/message).

Confirm `MERGED` state and record the merge commit SHA.

## 3. Update local base checkout

In the primary checkout, run `git status --short --branch`. If uncommitted changes exist, report them and stop without modifying the checkout. When clean, switch to the base branch, fetch the remote, and fast-forward merge (`git merge --ff-only`). Stop and report if the base diverged.

## 4. Clean up task worktrees and branch safely

Check worktrees recorded for this task against `git worktree list`:

- For each recorded task worktree holding the task branch, inspect `git status --porcelain` inside that worktree **first**.
- **If clean:** remove it with `git worktree remove -- <path>` (no `--force`).
- **If dirty (uncommitted or untracked changes):** leave it untouched, report its path and dirty files, and skip branch deletion. Never force-delete uncommitted work.
- If no worktree holds the task branch, delete the merged branch with `git branch -d <task-branch>` (use `-D` only after confirming the PR's merge commit is on the updated base).

## 5. Verify issue closure and clean labels

For each expected closing issue, confirm it closed on merge (closing it only if GitHub did not auto-close it due to repo rules), strip readiness and activity labels per `docs/agents/triage-labels.md`, and report its final state.

Completion: PR is merged with merge SHA recorded, local base is updated (or blocker reported), clean worktrees/branch are removed without discarding dirty work, and closing issues are verified with workflow labels stripped.
