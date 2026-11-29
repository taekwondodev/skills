# Browser Rounds (`lavagna`)

Use when `lavagna check` exits 0 for multi-question or visual/interactive grilling phases. Keep 1-2 text-only questions in the terminal.

## 1. Setup and delta loop

- Run `lavagna round --help` once before the first call for current flags, timeout (`--within`), and syntax (add `--help grammar` only if advanced syntax is needed).
- First call: name the phase, present all independent frontier questions, and register known dependent questions with prerequisites.
- Subsequent calls: send only deltas (replies, settlements, replacement/new questions). Keep question IDs stable. Pipe text-only rounds via heredoc; use a fresh temp dir outside the checkout for resources.

## 2. Representations

Pick the smallest representation that settles each question (one primary visual per question plus a brief `why` caption):

| Question | Representation |
|---|---|
| Context or tradeoff overview | Prose + `info` |
| Comparing alternatives | One diagram with per-option variants and explicit option effects |
| Flow, ordering, or ownership | `sequence` or `flow` marking the key point |
| Measurements | `bars` with values, units, and spread |
| Interactive UX feel | Minimal interactive prototype (mock data only, no real side effects) |
| Specific code behavior | `excerpt` citing inspected source |
| Final recap | Confirmation round's generated `recap` |

## 3. Reading feedback and advancing

- Read every answer, comment, image, and Overview note (retrieve deferred submissions via `lavagna feedback SUBMISSION --all`). Omitted answers stay open.
- Settle answered questions in the same call that opens the next frontier or confirmation (avoids extra round-trips). Reply in-thread for clarifications; replace the question with the same ID only if the proposal changes.
- When the frontier is empty, send one confirmation round with generated `recap` and open risks. After clean confirmation (no reopening messages), read all retained feedback/images, then run `lavagna close`.

## 4. Recovery

- `waiting`: resume waiting with an empty call keeping timeout flags.
- `invalid`: fix line-numbered validation errors and retry.
- `error` / `busy`: report in terminal without starting another call on your own.
- If phase state expired or closed, author a fresh first call with current frontier questions.
