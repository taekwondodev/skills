---
name: eval
description: Test a skill change blind with organic tasks, parallel candidates, and one judge.
disable-model-invocation: true
---

# Eval

Evaluate a skill edit (working tree vs last committed version) or candidate adoption blind. If the request bundles an edit and its eval, make the edit first, then compare working tree against `HEAD`.

## Blinding rules

- Keep evaluation meta-terms (`eval`, `judge`, `experiment`, `rubric`, `score`, `compare`, `benchmark`, `candidate`, `arena`) out of directory names, files, and prompts shown to candidates. (Normal engineering words like `test` / `tests/` remain allowed.)
- Ask for design notes in natural terms; never ask candidates to list skills or principles used.
- Give candidates realistic project-shaped directory names and no hint that other candidates exist.
- The judge sees sanitized candidate labels only, never model names, and scores both sets together on one scale.

## Procedure

1. **Frame:** State the variant under test, success behavior, and a 3-6 criterion pass/fail rubric for the judge only.
2. **Prepare sanitized checkouts:** Give each candidate an isolated working directory containing a project skeleton and exactly one version of the skill under test (baseline or variant).
3. **Write one organic prompt:** Realistic user request with no hint of what is measured.
4. **Run candidates in parallel:** Launch isolated candidate subagents (on distinct models when supported, recording the model-to-label mapping privately). Report unavailable independence or model choice as a limit.
5. **Run one blinded judge:** Use a different model family when available; pass the rubric and sanitized outputs for one combined ranking and verdict.
6. **Verify actual skill usage from transcripts:** Inspect each candidate's transcript (delegating extraction to a subagent if transcripts are large to protect coordinator context) to see which files were actually read. Grade adherence from real reads and output quality, not self-reports.
7. **Spot-check outputs and clean up:** Review outputs against the judge verdict to catch rubric ambiguity or bias, then remove temporary sanitized checkouts.

## Reply

Write one concise plain-language summary, replacing blind labels with plain names (such as old vs new, or without skill vs with skill).

1. **Decision:** Clear recommendation (keep, revert, or re-test; adopt or skip for a candidate skill), plus one sentence stating which version worked better and why.
2. **What was tested:** One or two sentences describing the skill change and the task given to the agents.
3. **What changed in practice:** Short bullets or a compact table of concrete behavioral differences (what improved, regressed, or stayed the same) in plain terms rather than rubric IDs or raw scores.
4. **Confidence and caveats:** One short line listing the models used (runs and judge) and any limits from the run (such as a small sample or a run that skipped the skill).

Hold back raw rubric text and per-run logs unless the user asks for the full breakdown.
