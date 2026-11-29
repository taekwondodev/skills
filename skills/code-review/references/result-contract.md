# Review Result Contract

Load when dispatching, returning, or merging delegated `code-review` or adversarial review results. Skip for small inline reviews unless a caller needs a retained structured record. Return concise structured markdown without narration or duplicate reports.

## Format

Return one section per assigned axis (`standards`, `spec`, `adversarial`). Each axis contains:

- **Coverage:** `complete` | `partial` | `unavailable` | `skipped`
- **Limits:** gaps, skip rationale (with revision/diff identity), or nonblocking notes (required whenever coverage is not `complete`; `none` otherwise)
- **Findings:** bulleted list (or `none`). Each finding includes:
  - `[class]` `at` -> `claim` | **Evidence:** concrete anchor/rule/output | **Action:** required fix or option (required for blocking classes)

| Axis | Allowed classes | Blocking classes |
|---|---|---|
| `standards` | `hard`, `smell` | `hard` |
| `spec` | `missing`, `partial`, `unrequested`, `incorrect` | all |
| `adversarial` | `act_on`, `consider`, `noted`, `dismissed` | `act_on` |

## Blocking threshold

- **Adversarial (`act_on`):** states trigger, input sequence from a real entry point, and a significant consequence per [risk-gate.md](risk-gate.md#decide), proven by a failing run/repro or a cited source defect. Reasoning alone is at most `consider`. Concrete low-impact issues are `noted` (one sentence, no action).
- **Spec:** cites a written requirement or scope limit in the approved contract and shows how normal use violates it.
- **Standards (`hard`):** cites a binding project convention, contract, or safety rule violated on a concrete hunk.

## Routing findings

- **Blocking findings (`hard`, all `spec`, `act_on`):** block delivery until resolved in [closing-pass.md](closing-pass.md) or explicitly waived by the user.
- **Smells (`smell`):** implementer applies fixes strictly within the reviewed diff, or dismisses them with a short reason when [Style Serves Outcomes](../../principles/references/scope-and-readability.md#style-serves-outcomes) rejects the change.
- **Tool/linter rule encoding and out-of-scope edits:** changing project linter configuration, adding dependencies/tools, or autofixing files outside the reviewed diff **always requires user approval** before editing.
- **Judgment calls (`consider`):** escalate to the user; never auto-expand scope.
- **Coverage gates:** `partial` or `unavailable` requires resolution or explicit user acceptance before delivery. `skipped` is valid only for missing Spec contract or a justified [risk-gate.md](risk-gate.md) skip.

## Example

```markdown
### standards
- **Coverage:** complete
- **Limits:** none
- **Findings:**
  - [hard] `src/auth.ts:42` -> Missing expiry check allows expired tokens | **Evidence:** Auth spec requires rejecting `exp < now`; line 42 checks signature only | **Action:** Reject tokens where `exp <= now` and add regression test
  - [smell] `src/auth.ts:68` -> Duplicate header parser | **Evidence:** Same split logic at `src/http.ts:14` | **Action:** Reuse `parseBearerToken`

### adversarial
- **Coverage:** skipped
- **Limits:** Self-assessed inline on `a1b2c3d`; local display change only, no persisted state or external consumers.
- **Findings:** none
```
