# Issue tracker: GitHub

Issues, specs, and tickets for this repo live as GitHub issues. Use `github-cli` for GitHub CLI commands, readback, and fallback rules. Infer the repo from `git remote -v` and use the body-based fallbacks below when native sub-issue or dependency operations are unavailable.

## Sub-issues, dependencies, and claims

- **Child ticket:** link as a native sub-issue of `<parent>` (fallback: task list in parent body + `Part of #<parent>` in child).
- **Blocking edges:** retrieve the blocker database ID from `GET /repos/<owner>/<repo>/issues/<n>` (`.id`), then wire `POST /repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by` with `issue_id=<db-id>` (fallback: `Blocked by: #<n>` at top of child body).
- **Frontier query:** list open native sub-issues of `<parent>`, keeping unassigned children with zero open blockers (`issue_dependencies_summary.blocked_by == 0`).
- **Claim:** assign the current user and apply the `in-flight` label transition in one update.

## Native development links (optional)

When linking branches or verifying PR closing issues via GitHub GraphQL (`POST /graphql`), query `Issue.linkedBranches`, create linked branches via `createLinkedBranch` before first push when needed, and verify `PullRequest.closingIssuesReferences` where required.
