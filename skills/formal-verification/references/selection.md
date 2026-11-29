# Verification Selection

Read when the right verification method for a claim is unclear or `code-review` requests a reusable check. Match the method to the claim and failure cost per [Proportional proof](../../principles/references/verification-and-debugging.md#proportional-proof).

## Establish the claim

State the property, contract source, consequence of failure, owning code, and domain (named cases, bounded finite set, or unbounded domain). Reuse an adequate existing check before adding a new one.

## Method comparison

| Method | What it proves | Key limit |
|---|---|---|
| Static / structural check | Enforced rule over analyzed code | May not capture runtime semantics |
| Focused unit/integration test | Specific cases on real implementation | Unexercised cases remain open |
| Property / fuzz testing | Broad generated exploration on real code | Sampling is not exhaustive proof |
| Exhaustive bounded model check | Property holds across finite explored scope | Finite bounds and model-to-code drift |
| Deductive / code-level proof | Property holds under verifier semantics/assumptions | Abstraction gaps and high maintenance cost |

## Decision rules

- Compare the cheapest plausible method against the next stronger option and state what extra claim it buys.
- Prefer checks on the real executable implementation over hand-written models whenever practical.
- A check running on the project's existing test runner with no new dependency is normal test work. New tooling or a maintained model requires user approval per [formal-verification](../SKILL.md).
- A stale passing model from older code proves nothing until correspondence is restored or replaced with adequate direct evidence.
- If no feasible method establishes the full claim, keep the gap explicit rather than silently narrowing the contract.

Completion: the chosen method, covered claim, assumptions, exclusions, and required approvals are clear.
