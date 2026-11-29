# Issue tracker: GitHub

Issues, specs, and tickets for this repo live as GitHub issues. Follow `github-cli` (`gh-axi` preferred, standard `gh` fallback if unavailable).

## Basic CRUD

- **Create:** `gh-axi issue create --title "..." --body-file <path> --label ...`
- **Read:** `gh-axi issue view <number> --comments --full`
- **List:** `gh-axi issue list --state open --limit <n>` (with `--label` as needed)
- **Comment:** `gh-axi issue comment <number> --body "..."`
- **Edit / label:** `gh-axi issue edit <number> --body-file <path>` / `--add-label` / `--remove-label`
- **Close:** `gh-axi issue close <number> --comment "..."`

Infer the repo from `git remote -v`. Reuse the write command's response when it already confirms the URL, number, and state; issue a separate readback only when output is ambiguous or omits required fields.

## Quick capture and specs

- `/capture-issue` creates an issue with category (`bug` or `enhancement`), `needs-grilling`, and `parked` per `docs/agents/triage-labels.md`.
- `/to-spec` updates an existing issue in place (`issue edit --body-file`) and transitions `needs-grilling` -> `ready-for-agent` instead of creating a duplicate.

## Wayfinding and tracer-bullet operations

Used by `/wayfinder`, `/to-tickets`, `/implement`, `/commit`, and `/pr`:

- **Map:** `issue create --label wayfinder:map` with the map body.
- **Child ticket:** link with `gh-axi issue subissue add <map-or-spec> <child>` (fallback: task list in parent body + `Part of #<parent>` in child).
- **Blocking edges:** retrieve blocker database ID via `gh-axi api /repos/<owner>/<repo>/issues/<n> --jq .id`, then wire `gh-axi api POST /repos/<owner>/<repo>/issues/<child>/dependencies/blocked_by --field issue_id=<db-id>` (fallback: `Blocked by: #<n>` at top of child body).
- **Frontier query:** list open children via `gh-axi issue subissue list <map>`, keeping unassigned children with zero open blockers (`issue_dependencies_summary.blocked_by == 0`).
- **Claim:** `gh-axi issue edit <n> --add-assignee @me` plus the `in-flight` label transition in one update.
- **Resolve:** comment with the answer, close the issue, and append a titled gist link to the map's `Decisions so far`.

## Native development links (optional)

When linking branches or verifying PR closing issues via GraphQL (`gh-axi api POST /graphql`), query `Issue.linkedBranches`, create linked branches via `createLinkedBranch` before first push when needed, and verify `PullRequest.closingIssuesReferences` where required.
