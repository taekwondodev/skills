---
name: formal-verification
description: Build or maintain a formal check or model for a selected property and proof scope.
disable-model-invocation: true
---

# Formal Verification

Build or maintain a rerunnable check for a selected property and proof scope. Building new tooling, creating a maintained model, or adding new guarded properties requires explicit user approval; rerunning and keeping existing approved checks in sync is within implementation scope.

## 1. Select the proof

When property, method, or bounds are unsettled, read [selection.md](references/selection.md) first. If an ordinary test suffices, return that recommendation and stop. Prefer tools the project can run and maintain, verifying flags/features against official docs.

## 2. Build a reusable check

1. Map each model action or proof obligation to real code (label design-only checks explicitly until code exists). Treat a step as atomic only when implementation guarantees it.
2. Separate safety and progress properties; record domains, bounds, assumptions, exclusions, and tool version. Timeouts or incomplete explorations are `inconclusive`, never passes.
3. Run the check and replay model counterexamples against real code as reproductions or regression tests (investigate model drift before claiming a product bug).
4. **Sanity-check protection:** Confirm the check catches a violation (either directly via tool counterexample on a real/minimal broken case, or a brief scratch mutation that is reverted and rerun).
5. Leave one reproducible project-local command and register it under `Maintained verification` in `docs/agents/delivery.md` (or propose registration if absent). Record covered code, tool version, bounds, and last verified revision.

## 3. Maintain correspondence

Locate registered checks in `docs/agents/delivery.md`, compare covered code (including moved functions and new readers/writers) against the last verified revision, and rerun before editing. Classify drift as no effect, harness drift, approved contract change, or product bug. Never weaken bounds or assumptions silently; update the registry only after correspondence is restored.

For an agent-facing return, use the `Decision` (selection/recommendation) or `Delivery` (construction/upkeep) shape in [agent-results.md](../writing-for-agents/references/agent-results.md).

Completion: the check runs end to end, covers the stated property and revision, and explicitly reports bounds, exclusions, and any open gaps.
