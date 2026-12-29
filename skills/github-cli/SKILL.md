---
name: github-cli
description: Use when reading or changing GitHub resources.
---

# GitHub CLI

Prefer [gh-axi](https://github.com/kunchenguid/gh-axi) for GitHub reads and writes. If `gh-axi` is unavailable or does not support the operation, fall back to standard `gh` (or `gh api`) and note the fallback instead of blocking.

## Command selection

- Use `git` for local/remote Git operations and `gh auth` for authentication checks.
- Use `gh-axi api` (or `gh api`) when a subcommand cannot express the operation.
- Use `gh-axi issue subissue add <parent> <child>` and `gh-axi issue subissue list <parent>` for native sub-issues.
- Pass `--body-file` for multiline writes, and pass `--full` on `gh-axi issue view <n> --comments --full` when the full untruncated thread is needed.
- Consult `--help` only when a flag is uncertain.

## Execution

- Read only the context required before a write; paginate only when results may be truncated.
- Reuse the write command's response when it already returns the confirmed URL, number, state, or labels. Issue a separate readback only when the write output is ambiguous, fails partially, or omits a required field.
- After an ambiguous failure, inspect live state before retrying.

Completion: the target's observed state and any pending effects or unavailable checks are reported.
