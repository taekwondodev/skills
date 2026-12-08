# PR Description

Write for a human reviewing and merging the PR, not as a resume of the work. Show the change visually and keep text minimal. A repository PR template overrides these defaults; preserve existing human edits on updates.

## Core rules

- **Visual first:** show what changed visually instead of narrating it in prose. Do not repeat in text what a visual already shows.
- **Omit verification and recap:** never include test commands, pass/fail logs, CI status, file-by-file changelogs, or work summaries.
- **Omit unnecessary scaffolding:** drop `Start at` on single-file PRs (or mark `# start here` inside a tree visual).

## Visuals

For every change beyond a trivial 1-3 line edit, load [show-me.md](show-me.md) for visual formats, diff shapes, and restraint rules.

PR-specific delta: render GitHub-native Markdown only. Skip the local HTML option in [show-me.md](show-me.md) and use screenshots with alt text for visual UI changes.

## Choose the shape

### After a spec or ticket

The spec already owns the problem, outcome, and acceptance criteria. Do not repeat them.

```markdown
Closes #N

<visual(s) per show-me.md>

Start at `<file>`
```

Reference every covered issue: use `Closes #N` for fully resolved issues targeting the default branch, or `Refs #N` for partial work, non-default bases, or keeping the issue open.

### Without a spec

The PR is the only record of intent. Give one short line on why, then let the visual(s) show before and after. Fall back to `Before:` / `After:` lines only when the change is too tiny for a visual.

```markdown
<1-line why>

<visual(s) per show-me.md>

Start at `<file>`
```

## Optional: Needs your eyes

Omit this section by default. Append it only when merging without human confirmation would be unsafe or surprising:

- **Verification gap:** a path, environment, or behavior you did not or could not test (for example, an external service, live UI check, or manual step).
- **Unapproved spec deviation:** a deliberate departure from the spec or ticket, or an unresolved ambiguity that changes user-visible behavior or contracts.
- **Irreversible or high-blast-radius change:** a data or schema migration, permission boundary change, or breaking compatibility change.

```markdown
**Needs your eyes**
- <file or area>: <1-line gap, deviation, or risk and what to verify>
```
