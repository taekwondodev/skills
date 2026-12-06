# PR Description

Write for a human reviewing and merging the PR, not as a resume of the work. Keep the body minimal. A repository PR template overrides these defaults; preserve existing human edits on updates.

## Core rules

- **Omit verification and recap:** never include test commands, pass/fail logs, CI status, file-by-file changelogs, or work summaries.
- **Surface only surprises:** call out spec deviations, judgment calls made in open gaps, or risks that need human eyes.
- **Omit empty parts:** drop `Start at` on single-file PRs and drop `Needs your eyes` when none exist.

## Choose the shape

### After a spec or ticket

The spec already owns the problem, outcome, and acceptance criteria. Do not repeat them.

```markdown
Closes #N

<one visual, omitted if trivial>

Start at `<file>`

**Needs your eyes**
- <deviation from spec, judgment call in a gap, or risky edge case>
```

Reference every covered issue: use `Closes #N` for fully resolved issues targeting the default branch, or `Refs #N` for partial work, non-default bases, or keeping the issue open.

### Without a spec

The PR is the only record of intent. State what changed in 1-2 lines (`Before`/`After` or one sentence on why).

```markdown
**Before:** <current behavior or problem>
**After:** <new behavior>

<one visual, omitted if trivial>

Start at `<file>`

**Needs your eyes**
- <non-obvious tradeoff or risk>
```

## Visuals

When structure or flow is not obvious from a tiny 1-2 file diff, include the single smallest GitHub-native markdown visual that makes the shape of the change clear:

- **Logic or branching:** short pseudocode with `+`/`-` markers.
- **Control flow or wiring:** indented call tree with `+`/`-` markers.
- **UI or module structure:** component tree with `+`/`-` markers, or a screenshot with alt text for visual UI changes.
- **Refactor or file layout:** annotated file tree with `+`/`-` markers.
- **Multi-actor or state flow:** small Mermaid diagram focused on one interaction.
