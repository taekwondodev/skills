# Review Result Contract

Load when dispatching or returning delegated `code-review` or adversarial review results. Skip for small inline reviews unless a caller needs a retained structured record. Return concise structured markdown without narration or duplicate reports.

## Format

Return one section per assigned axis (`standards`, `spec`, `testing` when test files changed, `adversarial`). Each axis contains:

- **Coverage:** `complete` | `partial` | `unavailable` | `skipped`
- **Limits:** gaps, skip rationale (with revision/diff identity), or nonblocking notes (required whenever coverage is not `complete`; `none` otherwise)
- **Findings:** bulleted list (or `none`). Each finding includes:
  - `[class]` `at` -> `claim` | **Evidence:** concrete anchor/rule/output | **Action:** required fix or option (required for blocking classes)
- **Spec AC traceability (only when the contract lists numbered `AC-N` criteria):** inside `### spec`, add one table row per criterion: `| AC-1 | verified / missing / partial | path:line | test_path:line |`.
- **Rule proposals (optional, after the axes):** add a `### rule-proposals` section only when recommending a mechanical check (linter rule, custom policy/AST rule, doc-integrity check, or `docs/agents/review-rules.json` trigger): `- <mechanism> (<rule or check>) in <location> -> <what it prevents>`. Keep proposals out of axis `Findings`.

| Axis | Allowed classes | Blocking classes |
|---|---|---|
| `standards` | `hard`, `smell` | `hard` |
| `spec` | `missing`, `partial`, `unrequested`, `incorrect` | all |
| `testing` | `hard`, `smell` | `hard` |
| `adversarial` | `act_on`, `consider`, `noted`, `dismissed` | `act_on` |

## Blocking threshold

- **Adversarial (`act_on`):** states trigger, input sequence from a real entry point, and a significant consequence per [risk-gate.md](risk-gate.md#decide), proven by a failing run/repro or a cited source defect. Reasoning alone is at most `consider`. Concrete low-impact issues are `noted` (one sentence, no action). Use `dismissed` only to close an explicitly assigned claim with disproving evidence; omit ruled-out hypotheses during unscoped passes.
- **Spec:** cites a written requirement or scope limit in the approved contract and shows how normal use violates it.
- **Standards (`hard`):** cites a binding project convention, contract, or safety rule violated on a concrete hunk.
- **Testing (`hard`):** cites fake or invalid proof, flakiness, or production leakage in an added or modified test per [audit.md](../../testing/references/audit.md#change-audit).

## Example

```markdown
### standards
- **Coverage:** complete
- **Limits:** none
- **Findings:**
  - [hard] `src/auth.ts:42` -> Missing expiry check | **Evidence:** Auth spec requires rejecting `exp < now`; line 42 checks signature only | **Action:** Reject `exp <= now` and add regression test

### spec
- **Coverage:** complete
- **Limits:** none
| AC-1 | verified | `src/auth.ts:42` | `tests/auth.test.ts:18` |
- **Findings:** none

### adversarial
- **Coverage:** skipped
- **Limits:** Assessed on `a1b2c3d`; local display change only.
- **Findings:** none

### rule-proposals
- `ruff` (`S603`) in `pyproject.toml` -> flag untrusted `subprocess` calls with `shell=True`
- doc-integrity check (ADR index) in `tests/` -> fail when a file under `docs/adr/` is omitted from the decision index
```
