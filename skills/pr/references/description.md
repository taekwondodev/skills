# PR Description

Write for a human reviewing and merging the PR, not as a resume of the work. Show the change visually and keep text minimal. A repository PR template overrides these defaults; preserve existing human edits on updates.

## Core rules

- **Visual first:** show what changed visually instead of narrating it in prose. Do not repeat in text what a visual already shows.
- **Omit verification and recap:** never include test commands, pass/fail logs, CI status, file-by-file changelogs, or work summaries.
- **Surface only surprises:** call out spec deviations, judgment calls made in open gaps, or risks that need human eyes.
- **Omit empty parts:** drop `Start at` on single-file PRs (or mark `# start here` inside a tree visual) and drop `Needs your eyes` when none exist.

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

**Needs your eyes**
- `<file>`: <1-line spec deviation, judgment call in a gap, or risky edge case>
```

Reference every covered issue: use `Closes #N` for fully resolved issues targeting the default branch, or `Refs #N` for partial work, non-default bases, or keeping the issue open.

### Without a spec

The PR is the only record of intent. Give one short line on why, then let the visual(s) show before and after. Fall back to `Before:` / `After:` lines only when the change is too tiny for a visual.

```markdown
<1-line why>

<visual(s) per show-me.md>

Start at `<file>`

**Needs your eyes**
- `<file>`: <1-line non-obvious tradeoff or risk>
```
