# Agent Results

Shared structured markdown contracts for skill-to-skill and subagent returns. Keep underlying deliverables (specs, patches, diagrams) in their native format.

## Consumer boundary

- **Inline skill loading shares context.** Skip intermediate result blocks when executing inline in the same turn unless a later step must retain the record.
- **Worker to coordinator:** Return the concise structured block below without narration, repeated context, or duplicate summaries.
- **Human boundary:** Render concise prose unless the user asks for structured output.
- **Evidence:** Link bulky artifacts by path or URL with the deciding line/observation inline. Never omit blockers, gaps, or unresolved limits.

## Shared shapes

Use the shape that matches the skill's output. Omit empty optional bullets; keep explicit `Limits` or `Open` lines whenever coverage is partial or unavailable.

### Delivery
Used by `commit`, `pr`, `implement`, `to-spec`, `to-tickets`, `handoff`, `wayfinder`, `domain-modeling`:
- **Status:** `done` | `blocked` | `partial`
- **Artifacts:** paths, commits, PR/issue numbers, or URLs produced
- **Checks:** command or artifact verified -> `pass` | `fail` | `skipped` (with reason)
- **Next / Decisions:** pending user decisions or next step (if any)
- **Limits:** gaps, unverified scopes, or skipped checks (or `none`)

### Evidence
Used by `investigation`, `forensics`, `blast-radius`, `prototype`, `coding-standards`, `formal-verification`:
- **Status:** `answered` | `partial` | `blocked`
- **Answer:** direct finding or recommendation
- **Evidence:** bulleted claims with exact file:line, command output, or commit anchors
- **Limits:** unread scopes, unavailable runs, or open hypotheses (or `none`)

### Decision
Used by `architect`, `arena`, `grilling`:
- **Status:** `decided` | `open` | `blocked`
- **Selected:** chosen option and concise rationale (or open frontier questions)
- **Rejected:** alternative(s) and concrete reason rejected (when compared)
- **Next:** next phase or checkpoint (if any)
- **Limits:** unverified assumptions or missing inputs (or `none`)

### Measurement
Used by `perf`:
- **Status:** `improved` | `no-gain` | `inconclusive` | `blocked`
- **Metric & Baseline:** target metric, baseline value, run count, spread
- **Candidate:** post-change value, delta, run count, spread, limiter identified
- **Decision:** `keep` | `revert` | `recheck`
- **Limits:** validity gaps or environment limits (or `none`)

### Review
Uses the axis and gate contract in [code-review/references/result-contract.md](../../code-review/references/result-contract.md).
