# PR Description

Give reviewers the outcome, changed behavior, risks, and verification at a glance. A repository PR template overrides this skeleton; omit empty optional sections.

## Determinism and budget

Keep PR bodies `<=350` words total excluding code blocks and raw `<details>` logs/benchmarks.

- **Fixed structure only:** emit only the 4 sections below in order. Never add `Summary`, `Motivation`, `Background`, `Testing Notes`, `Checklist`, or file-by-file diff narration.
- **Short cells, no filler:** keep table cells to one concise phrase (`<=20` words); drop restatements across sections, test-by-test lists, mid-session retry history, and speculative follow-ups.
- **No decorative visuals:** add a visual only when it explains a behavior or flow faster than a 3-row table. Reserve `<details>` for raw benchmark tables or long failure logs, never file-by-file changelogs.

## Skeleton

```markdown
## Why
<1-2 sentences, <=50 words: concrete problem and resulting behavior.>

## Changes
<Compact table, focused diff/output, or visual + 1-sentence caption.>
Start at `<file>`: <why first>.

## Risks and attention
<!-- Omit section if no non-obvious risks or attention points exist; <=4 rows. -->
| Risk | Consequence | Guard | Where |
| --- | --- | --- | --- |
| <risk or gap> | <impact> | <mitigation> | `<file>` |

## Verification
<!-- Final-HEAD commands, exit results, and review-gate verdict only. When Remote CI is none, note it in one line above the table instead of adding a row. -->
| Check | Result | Evidence |
| --- | --- | --- |
| `<command>` | passed / failed / not run | <brief count, SHA, or link> |

<Closes #N or Refs #N>
```

## Choosing a visual

Pick the lightest capture that answers the reviewer's main question:

- **CLI / command output:** paste head output or a compact before/after diff (skip switching branches to re-run base if existing output or a focused diff already makes the change clear).
- **UI / terminal UI:** screenshot or final rendered frame with descriptive alt text.
- **Flow / architecture / state transitions:** Mermaid diagram (<=8 nodes, short domain labels, 1 question per diagram).
- **Compact comparison:** short table (<=4 columns, <=6 rows).
- **Small straightforward fix:** 1-3 bullet change outline or focused diff snippet.
