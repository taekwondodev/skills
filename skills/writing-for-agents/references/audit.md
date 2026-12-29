# Document Audit

Procedure for auditing Markdown files added or modified by a change. The parent [contract](../SKILL.md) defines conformance.

## Scope

Apply checks based on file role:

- **Strict scope:** agent-facing documents (`AGENTS.md`, `docs/agents/*`, `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/*`, `SKILL.md`, `references/*.md`) and technical or operator guides (`docs/*.md`, operational sections of `README.md`). Apply [SKILL-MECHANICS.md](../SKILL-MECHANICS.md) to skills and [authoring.md](authoring.md) to new or restructured docs.
- **Community files (`SECURITY.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `NOTICE.md`):** check only broken links/anchors and factual contradictions with changed code when modified; skip placement and prose-style checks.

## Placement

Route knowledge to the cheapest valid owner (prefer earlier items):

1. **Code, types, schemas, and policy lints:** exact APIs, defaults, thresholds, and executable AST/policy lint rules with self-teaching diagnostics (naming the rule, preferred replacement, and ADR when applicable).
2. **Tests and doc-integrity checks:** edge-case matrices, state transitions, and automated doc-integrity tests (relative links, ADR index completeness, code-backed URL/allowlist constants).
3. **Issues, PRs, and CI:** task scope, history, and check runs.
4. **`docs/adr/`:** enduring decisions passing the 3-part gate in [ADR-FORMAT.md](../../project-design/ADR-FORMAT.md).
5. **`GLOSSARY.md`:** canonical non-obvious domain terms and disambiguations.
6. **User, operator, or architecture guides:** user-facing commands, behavior, limits, and recovery, plus measurable project goals/baselines, judgment-only design principles and non-goals, subsystem ownership maps, and decision indexes (such as `docs/ARCHITECTURE.md`) per [authoring.md](authoring.md#context-pointers).
7. **`AGENTS.md`:** compact project compass (3-6 bullets for primary measure, critical path, complexity budget, and binding non-goals without repeating guide prose), explicit external mutation boundaries, counter-default operational rules, non-lintable outward text framing, and a compact reference map. Omit verification commands when `docs/agents/review-rules.json` or an unambiguous standard project manifest owns them; keep commands in `AGENTS.md` only when no manifest exists or the right invocation is non-obvious.

## Checks

Read each changed file once and inspect diff hunks. When invoked from `code-review` (`standards` axis), classify findings as follows:

- **`hard` (blocking):**
  - **Links and anchors:** broken relative file links or missing `#anchor` targets.
  - **Contradictions:** statements conflicting with current code, accepted ADRs, or `GLOSSARY.md`.
  - **Contamination:** run-specific details or assumptions that only make sense in the session that wrote them.
- **`smell` (fix in the reviewed diff or dismiss with a concrete reason):**
  - **Implementation mirroring (wrong home):** prose in guides or `AGENTS.md` narrating internal code paths, scheduling, thresholds, test matrices, or machine-consumed lists owned by Placement levels 1-3, or per-file inventory tables mirroring directory trees (unlike high-lift subsystem ownership maps and decision indexes).
  - **Duplication and sediment:** rules already owned elsewhere or enforced by active lint diagnostics, unconditional `"read and update <doc>"` triggers, mandatory library-guide reading rules when strict types, language services, or lints already enforce those APIs, meta-docs about docs, or appended patch paragraphs instead of reshaping or deleting.
  - **Formatting and style (strict scope only):** em-dashes or harness-specific wording in portable agent docs.

## Fix shape

Fix defects in changed files directly; report defects in unchanged files instead of silently expanding diff scope.

Completion: every changed Markdown file has a verdict (`conforming`, `fixed`, or `left with reason`), links and anchors resolve, and each introduced rule sits in its single valid owner.
