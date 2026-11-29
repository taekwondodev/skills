---
name: capture-issue
description: Record a new idea or bug quickly as a parked issue without expanding its scope.
disable-model-invocation: true
---

# Capture Issue

Create a minimal parked issue from the user's current request without expanding scope, adding requirements, or exploring the codebase.

## Process

1. Use only the user's request as source material. Write a concise plain-English title and minimally cleaned body (no em-dashes, no invented acceptance criteria or architecture).
2. Classify as exactly one category: `bug` or `enhancement`. Ask one focused question only if the category is ambiguous.
3. Confirm `docs/agents/issue-tracker.md` and `docs/agents/triage-labels.md` exist (if missing, tell the user to run `/dev-cycle-setup` and stop).
4. Create the issue via `github-cli` with labels `<category>`, `needs-grilling`, and `parked`.
5. Report the created issue number and URL concisely and stop.
