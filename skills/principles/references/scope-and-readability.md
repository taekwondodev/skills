# Scope, Subtraction, Readability, and Style

## Laziness Protocol

Bias toward deletion and the smallest change that solves the problem.

- **Consolidate decisions.** Put a repeated choice behind one source of truth instead of duplicating logic across callers.
- **Minimize the diff.** Fewer clear lines beat elaborate boilerplate.
- **Question signal threading.** If a task threads a new flag or parameter through multiple layers, look for a direct path first.
- **Fix small representation leaks early.** Tiny leaks compound into permanent coordination costs.

## Subtract Before You Add

Remove complexity before building on top of it.

- Cut dead weight, speculative validators, and unused stubs before polishing or extending.
- Design for observed usage, not speculative edge cases.
- When a reference or wrapper has no novel content, delete it rather than leaving a stub.

## Minimize Reader Load

Reader load has two axes: layers to trace between question and answer, and hidden or mutable state to hold in mind. Guard both. Decompose by domain responsibility, not merely to satisfy a line-count threshold.

- **Make code self-explanatory first.** Express *what* code does through names, types, and structure instead of narrating syntax. Keep short inline comments only for non-obvious *why* (invariants, subtle workarounds, external constraints, required tool directives, legal notices).
- **Collapse forwarding layers.** Inline one-caller wrappers, single-implementation adapters, and pass-through methods unless a real boundary justifies them.
- **Shrink state scope.** Prefer returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of syncing.
- **Group by domain at the layout inflection point.** Keep small trees flat without premature subdirectories or pass-through re-export files. When introducing a new multi-file bounded context, or when a flat directory accumulates sibling files under a repeated domain prefix, move to a domain directory instead of encoding folders as filename prefixes. Add a public entrypoint or barrel only when it protects a real boundary or simplifies callers without introducing import cycles, defeating lazy loading, or hurting bundling and tree-shaking.
- **Test:** Can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or state.

## Style Serves Outcomes

Style reduces development effort and reader load while preserving correctness, security, and required behavior.

- **Zero-cost abstractions.** Prefer abstractions whose overhead the compiler or runtime erases.
- **Modern idioms.** Use current language idioms when they are at least as fast as older forms.
- **Weigh by workload frequency and materiality.** On hot paths, a proven, material runtime cost overrides readability; recover readability with clear names and structure rather than reverting to the slower form. On startup, error, and one-shot paths, prefer the clearer form unless measurements show a real problem.
- **Ground uncertain claims.** Check generated code or measure through [benchmark-checklist.md](../../perf/references/benchmark-checklist.md) only when the difference could materially change the outcome. Resolve from evidence; on its own this is not a user-owned decision.
