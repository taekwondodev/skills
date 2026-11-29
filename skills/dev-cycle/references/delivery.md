# Delivery Mode and Branch Preparation

Load before implementation or delivery when the task's route, branch, or issue mapping is unresolved.

## Resolve the route

Read `docs/agents/delivery.md` when present. An explicit user choice of `direct` or `pr` overrides the repo default; a request to open a PR selects `pr`, while a local commit request does not choose a push route. Ask if neither a task choice nor repo default exists.

Record the route, source/target refs, implementation ticket IDs (not parent specs), starting revision, and explicitly approved actions in the task record. A route alone does not authorize committing, pushing, or publishing.

## Inspect before changing branches

Inspect `git status --short --branch`, `git branch --show-current`, `git remote -v`, and relevant diffs/commit ranges.

- **Direct delivery:** use the integration branch only when it cleanly carries task history and preserves unrelated work.
- **PR delivery:** ensure source and base refs are distinct; inspect `git log <base>..HEAD` and `git diff <base>...HEAD` to verify no unrelated commits are included.

## Prepare PR branches

Use repo branch naming conventions or `<type>/<issue-number>-<slug>` by default. Preserve existing task branch names.

- **Reuse** an existing task branch with the right base and task-only scope.
- **New task:** branch from the verified base (`git switch -c <task-branch> <base-ref>`). Use an isolated worktree for concurrent writers or when the main worktree belongs to another task, and record its path and branch in the task record for cleanup.
- **Late PR request:** preserve task-only local work with `git switch -c <task-branch>` at current HEAD without moving or resetting the previous branch.
- **Already integrated:** report actual state rather than manufacturing a synthetic diff.

Never reset, force-push, discard uncommitted changes, or silently stash another task's work. Verify the active ref and worktree state after any branch change.
