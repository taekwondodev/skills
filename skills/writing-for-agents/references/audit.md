# Document Audit

Procedure for auditing Markdown files added or modified by a change. The parent [contract](../SKILL.md) defines conformance.

## Scope

Apply checks based on file role:

- **Strict scope:** agent-facing documents (`AGENTS.md`, `docs/agents/*`, `GLOSSARY.md`, `GLOSSARY-MAP.md`, `docs/adr/*`, `SKILL.md`, `references/*.md`) and technical or operator guides (`docs/*.md`, operational sections of `README.md`). Apply [SKILL-MECHANICS.md](../SKILL-MECHANICS.md) to skills and [authoring.md](authoring.md) to new or restructured docs.
- **Community files (`SECURITY.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `LICENSE`, `NOTICE.md`):** check only broken links/anchors and factual contradictions with changed code when modified; skip placement and prose-style checks.

## Placement

Route knowledge to the cheapest valid owner (prefer earlier items):

1. **Code, types, and schemas:** exact APIs, defaults, and thresholds.
2. **Tests:** edge-case matrices and state transitions.
3. **Issues and PRs:** task scope, history, and verification evidence.
4. **`docs/adr/`:** enduring decisions passing the 3-part gate in [ADR-FORMAT.md](../../domain-modeling/ADR-FORMAT.md).
5. **`GLOSSARY.md`:** canonical domain terms and disambiguations.
6. **User or operator guides:** user-facing commands, behavior, limits, and recovery when those change.
7. **`AGENTS.md`:** repo-wide guardrails, 1-3 canonical verification commands, and conditional `when changing X -> read Y` pointers.

## Checks

Read each changed file once and inspect diff hunks. When invoked from `code-review` (`standards` axis), classify findings as follows:

- **`hard` (blocking):**
  - **Links and anchors:** broken relative file links or missing `#anchor` targets.
  - **Contradictions:** statements conflicting with current code, accepted ADRs, or `GLOSSARY.md`.
  - **Contamination:** run-specific details or assumptions that only make sense in the session that wrote them.
- **`smell` (fix in the reviewed diff or dismiss with a concrete reason):**
  - **Implementation mirroring (wrong home):** prose in guides or `AGENTS.md` narrating internal code paths, scheduling, thresholds, or test matrices owned by Placement levels 1-3.
  - **Duplication and sediment:** rules already owned elsewhere, unconditional `"read and update <doc>"` triggers, meta-docs about docs, or appended patch paragraphs instead of reshaping or deleting.
  - **Formatting and style (strict scope only):** em-dashes or harness-specific wording in portable agent docs.

## Fix shape

Fix defects in changed files directly; report defects in unchanged files instead of silently expanding diff scope.

Completion: every changed Markdown file has a verdict (`conforming`, `fixed`, or `left with reason`), links and anchors resolve, and each introduced rule sits in its single valid owner.
