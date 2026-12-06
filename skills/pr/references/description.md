# PR Description

Give reviewers the outcome, changed behavior, non-obvious risks, and final-HEAD verification evidence. A repository PR template overrides these defaults; preserve existing human edits on updates.

## Content rules

Scale the description to the change: a small, low-risk fix needs only the outcome, verification evidence, and issue reference; add change breakdown, a reading entry point, and risks as scope or risk grows.

- **Explain behavior, not the diff:** state the concrete problem and resulting behavior. Omit file-by-file diff narration, test-by-test lists, mid-session retry history, restatements across sections, and speculative follow-ups.
- **Guide multi-file review:** when a PR spans multiple files, include `Start at <file>: <why first>` so reviewers know where to begin.
- **Report truthful verification:** list only final-HEAD commands, actual outcomes, and review-gate verdicts, keeping local checks distinct from remote CI (when `Remote CI` is `none`, note it in one line).
- **Match format to volume:** use plain bullets for one or two items and a compact table only when comparing multiple entries.

## Default shape

Start with the sections the change needs and omit empty ones; add a focused note (such as migration steps or benchmarks) only when reviewers need it to evaluate the change.

```markdown
## Why
<Concrete problem and resulting behavior.>

## Changes
<Brief behavioral outline, focused diff/output, compact table, or visual.>
Start at `<file>`: <why first>.

## Risks and attention
- <risk or gap>: <impact>; guarded by <mitigation> (`<file>`)

## Verification
- `<command>`: passed / failed / not run (<brief count, SHA, or link>)

<Closes #N or Refs #N>
```

## Optional visuals and details

Plain prose or a focused diff snippet is the default. Add a capture only when it answers the reviewer's main question faster than text:

- **CLI or command output:** compact output or before/after diff (skip re-running base on another branch when existing output or a focused diff is already clear).
- **UI or terminal UI:** screenshot or rendered frame with descriptive alt text.
- **State transitions or architecture flow:** compact Mermaid diagram focused on one question.
- **Raw logs or benchmarks:** place long raw outputs inside `<details>`, never file-by-file changelogs.
