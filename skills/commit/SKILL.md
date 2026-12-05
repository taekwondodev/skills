---
name: commit
description: Create scoped commits and perform authorized direct delivery.
disable-model-invocation: true
---

# Commit

Create scoped commits and (when explicitly authorized) push direct delivery. In `local-only` mode, create local commits without pushing or touching external trackers.

## 1. Scope and inspect

Consume the reviewed scope, checks, issue reference, and delivery authorization from the task. Load [delivery.md](../dev-cycle/references/delivery.md) only if route, branch, or issue mapping is unresolved.

Inspect `git status --porcelain`, `git diff HEAD`, and `git diff --cached`. Stop on merge conflicts or an in-progress Git operation. Skip fetching GitHub issue bodies on local-only commits when issue numbers are already known; load `docs/agents/issue-tracker.md` and `github-cli` only when performing tracker writes or resolving an ambiguous issue mapping.

## 2. Stage cleanly

- If unrelated changes are already staged in the index, stop and ask how to separate them.
- Stage explicit quoted paths (`git add -- <paths>`), including deletions; leave unrelated unstaged/untracked files untouched.
- Review `git diff --cached --stat` (and hunks if mixed) to confirm staged content matches the reviewed scope. If nothing changed, report no commit needed.

## 3. Write the message and commit

Format: Conventional Commits in plain English (no em-dashes, no trailing period or emoji): `<type>(<scope>): <summary>` (`feat`, `fix`, `refactor`, `perf`, `docs`, `test`, `chore`, `build`, `ci`, `style`, `revert`), imperative mood, <=72 characters.

- Append a single covered issue ref (`#N`) to the subject if it fits within 72 characters; for multiple or cross-repo refs (`org/repo#N`), put `Refs: ...` on a short body line instead of mangling the subject.
- Run `git commit` and inspect the created revision (`git show --stat HEAD`). If commit hooks modify files, verify affected behavior before delivering.

## 4. Deliver only as authorized

- **Local-only or no push approval:** stop and report the local commit hash and checks.
- **PR route:** hand off to [pr](../pr/SKILL.md) if PR publication was requested.
- **Direct route with push approval:** confirm the outgoing commit range belongs strictly to this delivery, push explicitly without force (`git push <remote> HEAD:refs/heads/<integration-branch>`), and confirm the push output matches the delivered commit.
- **Issue closure (direct delivery only):** after push and required checks succeed (and closure is approved), post a concise completion comment, close the issue via `github-cli`, and strip active workflow labels (`in-flight`, `parked`, `ready-for-agent`, `needs-grilling`) per `docs/agents/triage-labels.md` while preserving category labels. If push or checks fail, keep the issue open and report state.

For an agent-facing return, use the `Delivery` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#delivery).

Completion: staged scope matches the commit, hooks/checks are accounted for, and only authorized remote or tracker writes ran.
