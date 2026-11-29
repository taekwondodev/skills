# Document Audit

Procedure for auditing Markdown files added or modified by a change. The parent [contract](../SKILL.md) defines conformance.

## Scope

Every Markdown file the diff adds or modifies. For skill files, [SKILL-MECHANICS.md](../SKILL-MECHANICS.md) applies; for new or restructured docs, [authoring.md](authoring.md) applies.

## Checks

Read each changed file once and inspect the diff hunks for:

- **Contamination:** Run-specific details or assumptions that only make sense in the session that wrote them. Remove or replace with grounded context.
- **Duplication:** Rules or procedures already owned elsewhere in the repository. Merge improvements into the single owner and link to it.
- **Links and formatting:** Verify every relative file link resolves and remove em-dashes.

## Fix shape

Fix defects in changed files directly; report defects in unchanged files instead of silently expanding diff scope.

Completion: every changed Markdown file has a verdict (`conforming`, `fixed`, or `left with reason`), links resolve, and each introduced rule has one owner.
