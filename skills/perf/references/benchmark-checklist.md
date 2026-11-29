# Benchmark and Measurement Checklist

Vet measured results (speedups, regressions, library comparisons, eval scores) before reporting or acting on them. Answer with run evidence, not source guesses.

## Choose rigor level

- **Quick ballpark / local iteration check:** Verify output correctness and that work actually ran (checks 4 and 7), run 3 alternating iterations when fast, and label as a directional check with unchecked limits noted.
- **Comparative adoption or reported claim:** Apply all checks below.

## Before running

- Write the decision-changing claim, metric, workload, and noise floor before running.
- Inspect the measurement script to verify what it times, counts, and excludes.
- Note system load/contention; interleave alternatives when contention cannot be eliminated.

## Validity checks

1. **Limiter (why not faster?):** Identify the limiting resource or hot path from a profile or counters (run instrumentation separately from reported timings). Check that the load generator is not the bottleneck.
2. **Fair tuning:** Run each alternative in comparable release/production settings (build flags, batching, pools, cache state, pinned versions, same data). Do not compare an untuned default against a tuned candidate without noting the limit.
3. **Sanity bounds:** Check that reported speedups stay within physical and Amdahl limits (removing a 10% component cannot exceed ~11% speedup). Impossible numbers usually indicate caching, dead code, or a bug.
4. **Errors and correctness:** Count non-success responses and validate actual output correctness, not just exit codes.
5. **Reproducibility:** Run each alternative at least 5 alternating times for formal comparisons; report median and spread/range. A difference inside run-to-run noise is no measurable difference.
6. **End-to-end relevance:** For microbenchmarks, note or measure the component's share of the real end-to-end path.
7. **Work actually executed:** Confirm intended work ran inside the timed region (awaited promises, consumed streams, flushed I/O, reached server).

## Non-performance empirical results

For evaluation scores or other non-performance metrics, verify each trial ran the intended task, held across repeated trials, used fair controls, and recorded run count and spread.

## Verdict

Lead with `faster`, `slower`, `no measurable difference`, or `inconclusive`, accompanied by value/unit, workload, run count, spread, limiter, and any unresolved limits.
