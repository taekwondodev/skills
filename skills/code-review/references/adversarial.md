# Adversarial Review

Challenge a design or diff for unsafe assumptions, missed consumers, failure modes, and checks that do not actually prove their claim. Review against the approved contract rather than inventing a new preferred architecture.

Load [result-contract.md](result-contract.md) for the `adversarial` axis format and blocking threshold.

## Procedure

1. **Scope the claims.**
   - **Targeted** (dispatched with specific claims from [risk-gate.md](risk-gate.md)): settle each assigned claim with concrete evidence and stop. Report an adjacent risk only if your investigation already proves it meets the `act_on` threshold.
   - **Unscoped** (direct adversarial request or parallel high-risk dispatch without pre-computed claims): apply [risk-gate.md](risk-gate.md#decide) to list candidate failures and investigate the significant ones.
2. **Verify against real artifacts.** Inspect actual source code, callers, and check outputs (reusing `blast-radius` evidence when current), or run a minimal discriminating probe. Challenge stale or non-corresponding proofs.
3. **Avoid nested delegation.** For a broad direct request, you may split independent risk areas across parallel workers. When already acting as a delegated adversarial worker, inspect your assigned area directly without spawning sub-reviewers. Report unavailable independence explicitly.
4. **Classify findings.** Categorize each finding as `act_on`, `consider`, `noted`, or `dismissed` under the [blocking threshold](result-contract.md#blocking-threshold). Keep judgment calls and scope expansions distinct from proven defects.

Completion: every assigned claim is settled with cited evidence or reported explicitly open.
