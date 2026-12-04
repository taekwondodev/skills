# Authoring Agent Documents

Guide for designing, splitting, and pruning agent-facing documents.

## Information hierarchy

1. **Always-loaded description (frontmatter):** Minimum trigger tokens needed to choose the skill. One trigger per branch; drop synonyms.
2. **Entrypoint (`SKILL.md`):** Goal, core procedure, fast path, completion criterion, and conditional links to references. Keep short enough that loading it for a routine task is cheap.
3. **Disclosed references (`references/*.md`):** Phase-specific procedures, edge-case rules, and catalogs loaded only when that branch activates.

## Context pointers

- **Skill procedure branches:** Every link must tell the reader *when* to load the target and *what* they get from it. Never link a file "for background" or force preloading a large reference for a trivial check.
- **Repository `AGENTS.md`:** Prefer a compact reference map to well-named docs over verbose `when changing X -> read Y` tables; reserve explicit conditional triggers for counter-default traps.
- **Architecture and decision maps:** Add a subsystem ownership map and ADR index (such as `docs/ARCHITECTURE.md`) only once a repo spans multiple subsystems with settled cross-cutting tradeoffs; map subsystem responsibilities and decisions rather than per-file inventories.

## Writing rules

- **Lead with the rule, not motivation.** State what to do directly; include a short rationale only when the rule would otherwise look arbitrary.
- **Steer positively.** Say what to do instead of stacking prohibitions; reserve hard stops for genuine safety boundaries.
- **Cut no-op advice.** Delete lines a capable model already follows by default (generic reminders to read code carefully, obvious dialogue scripts, restated rules).
- **Name concrete completion.** Replace vague states ("understanding reached", "verified") with observable outputs ("frontier empty", "command passes on modified artifact").
- **Prevent sediment.** When editing a doc, reshape the affected section cleanly instead of appending patch subsections (`A0`, `C1`) or duplicate notes.
- **Choose the cheapest home.** Encode checkable rules in types, self-teaching policy lints, or doc-integrity tests per [audit.md](audit.md#placement) and delete superseded prose before creating or expanding a doc.
- **Bound scope.** Separate small-task fast paths from heavy ceremony so trivial changes do not pay large-project overhead.
