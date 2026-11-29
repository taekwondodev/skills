---
name: perf
description: Diagnose and improve a performance bottleneck or iteratively hillclimb a measurable metric.
disable-model-invocation: true
---

# Performance and Metric Optimization

Improve a measured performance bottleneck (single targeted fix) or run keep-or-revert iterations against a metric target (hillclimb). No performance claim rests on code inspection alone.

## Modes

- **Single issue:** One targeted bottleneck with realistic workload and before/after measurement.
- **Hillclimb:** Repeated single-change keep/revert iterations against an explicit target and stop predicate, using a brief trial log.

## Procedure

1. **Ground the path and target.** Inspect the affected code path, define the realistic workload, metric, improvement direction, target, and regression gate.
2. **Establish baseline.** Build/freeze a reproducible harness and vet it with [benchmark-checklist.md](references/benchmark-checklist.md). Record baseline value, spread, and green regression gate.
3. **Form a hypothesis.** Use the [performance mantras](#performance-mantras) below (cheapest category first). Only load [architect](../architect/SKILL.md) if the change introduces a genuinely contested API or module boundary.
4. **Apply and measure.** Implement the smallest change testing the hypothesis, measure with the same harness, run the regression gate, and verify measurement validity per [benchmark-checklist.md](references/benchmark-checklist.md).
5. **Keep or revert.** Keep only when the target improves above run-to-run noise with errors/correctness verified and regressions green; otherwise revert cleanly.
6. **Iterate (hillclimb mode).** Repeat steps 3-5 until the target is met, cheap hypotheses are exhausted, or remaining cost is explicitly accepted.

## Performance mantras

Try applicable categories in order, cheapest first:
1. Do not do it (eliminate unused work).
2. Do it once, not repeatedly (cache/reuse).
3. Do it less (reduce frequency or batch).
4. Do it later (defer off the hot path).
5. Do it off-peak (precompute or move async).
6. Do it concurrently.
7. Do it cheaper (algorithm/data-structure/micro-optimization).

For an agent-facing return, use the `Measurement` shape in [agent-results.md](../writing-for-agents/references/agent-results.md#measurement).

Completion: baseline, workload, metric, command, before/after values with spread, regression result, and keep/revert verdict are recorded (and rejected changes reverted).
