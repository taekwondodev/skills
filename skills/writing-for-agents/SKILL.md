---
name: writing-for-agents
description: Write or audit agent-facing documents, skills, project instructions, ADRs, specs, tickets, and agent briefs.
---

# Writing for Agents

Use this contract for agent-facing documents from titles and comments through skills, specs, ADRs, and handoffs. Artifact-specific writers may add format or domain rules without contradicting these defaults.

## Operating rules

- **Plain, neutral prose.** Write in clear plain English without em-dashes. Keep prose harness-neutral unless the document explicitly describes a specific tool integration.
- **Match the consumer.** Return concise structured markdown to another skill or agent; render concise human prose at the user boundary. Avoid wrapping a structured result in a second duplicate report.
- **Ground claims.** Name a retrievable source or inline the context needed to understand each claim. Never rely on an unavailable conversation.
- **Single source of truth.** Enforce checkable rules in types, self-teaching lints, or doc-integrity tests and delete superseded prose; link to authoritative material instead of repeating it. Document unwritten conventions, reasons, and gotchas; leave cheap lookups to the environment.
- **Tight scope.** Include only requirements and guardrails the reader needs, making branch-specific instructions conditional. Keep run-specific state and verification outcomes in task records, not reusable instructions.
- **Observable completion.** Define done for each deliverable in checkable terms.

## Further guidance

- Skill-to-skill or subagent returns: [agent-results.md](references/agent-results.md)
- Designing or restructuring a skill or doc: [authoring.md](references/authoring.md)
- Auditing changed Markdown files: [audit.md](references/audit.md)
- Skill frontmatter, invocation tiers, and isolation: [SKILL-MECHANICS.md](SKILL-MECHANICS.md)
- ADRs: [ADR-FORMAT.md](../domain-modeling/ADR-FORMAT.md)
