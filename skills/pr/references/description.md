# PR Description

Give reviewers the outcome, changed behavior, risks, and verification at a glance. A repository PR template overrides this skeleton; omit empty optional sections.

## Skeleton

```markdown
## Why
<1-2 sentences: problem and resulting behavior.>

## Changes
<Primary visual or concise change outline, plus 1-sentence caption.>
Start at `<file>`: <why first>.

## Risks and attention
| Risk | Consequence | Guard | Where |
| --- | --- | --- | --- |
| <risk or gap> | <impact> | <mitigation> | `<file>` |

## Verification
<!-- Record final-HEAD check commands, results, and review-gate verdict only (no mid-session review/retry diary). When Remote CI: none, note it briefly above the table instead of adding a check row. -->
| Check | Result | Evidence |
| --- | --- | --- |
| `<command>` | passed / failed / not run | <brief output or link> |

<Closes #N or Refs #N>
```

## Choosing a visual

Pick the lightest capture that answers the reviewer's main question:

- **CLI / command output:** paste head output or a compact before/after diff (skip switching branches to re-run base if existing output or a focused diff already makes the change clear).
- **UI / terminal UI:** screenshot or final rendered frame with descriptive alt text.
- **Flow / architecture / state transitions:** Mermaid diagram (<=8 nodes, short domain labels, 1 question per diagram).
- **Compact comparison:** short table (<=5 columns).
- **Small straightforward fix:** text-only summary or focused diff snippet.

Keep prose outside tables, code blocks, and `<details>` concise (~150 words max). Reserve `<details>` for raw benchmark tables or long failure logs; never dump file-by-file module changelogs that mirror the Files changed tab.
