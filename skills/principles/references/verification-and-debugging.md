# Verification and Debugging

## Prove It Works

Verify every deliverable against the real artifact: run the feature, read the actual value, inspect the diff. Proxies (mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

### Proportional proof

Bound the cost of verification by the cost of being wrong. Name the failure a check catches and its cost before building it, then pick the cheapest check against the real artifact.

- Reversible local/personal tool changes: existing suite, build, and exercising the feature once is complete proof.
- Two-option comparison: run both against the same check and compare directly.
- Persisted data, security boundaries, and external contracts: earn scripted, rerunnable proof.
- **Apparatus cap:** A verification harness larger than the change it checks is a separate user decision, never a default. Stop and ask before building custom protocols, manifests, or test frameworks.
- Script deterministic checks when failure cost warrants it; commit the script only when future runs need it.

## Fix Root Causes

Fix the fault, not where the symptom surfaced. The root cause is the first place the system made a wrong decision or failed to handle a legitimate state.

- Reproduce first. Ask "why" until you reach the wrong decision in code; instrument and read live state when stuck.
- Distinguish legitimate states (handle where code broke) from impossible states (find what produced them instead of masking with nil checks, retries, swallowed errors, or clamped values).
- Check for sibling instances of the same fault within the task's sized scope; if widespread outside scope, report them instead of expanding the diff silently.
- If the deciding fact required a deep dig, propose a cheap signal that would surface it immediately next time.

### Recheck the premise after repeated failures

When two or more fixes assume the same premise and fail the same check, stop patching and test the premise:

1. State the shared premise and the failed check.
2. Run the smallest probe that distinguishes that premise from an alternative explanation.
3. Record whether the probe supports, contradicts, or leaves the premise unresolved.
4. Revise the hypothesis before attempting another fix. Keep product or scope changes with the user.
