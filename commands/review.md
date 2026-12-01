---
description: Check implementation against the feature's documents
argument-hint: [--feature name]
allowed-tools: Read, Glob, Grep, Bash(git:*), Task, Agent
---

# /review — Documents vs. Implementation

Check what the code does against what the feature's documents say it does.

Bugs, security, performance and style belong to `/code-review` and `ce:review`. This review holds the plan, the patterns, the decisions and the phase results at the same time, which no other review does.

## Arguments

- `--feature <name>` — the feature directory to review against. Required.

## What to read first

1. `02_plan.md`: the approach, the phases, the stand-ins, the rules that span phases
2. The core patterns doc, where the Doc Map lists one
3. `decision_review.md`
4. Every phase file's `## Decisions` and `## Result`
5. `05_progress_overview.md`, for what is still owed

Then read the code those documents describe.

## What to check

**1. Do the decisions hold in the code?**
Each entry in `decision_review.md` and each row in a phase file's `## Decisions` says something about how the system works. Check the call sites. A decision recorded once and broken in four places is the common shape.

**2. Do the rules that span phases hold everywhere?**
`02_plan.md` names rules more than one phase has to keep. Check each at every call site, including the ones written by phases after the one that set it up.

**3. Do the results match what is on disk?**
A phase's `## Result` says what was run and what it showed. Check that the output it points to exists and says what the phase file says it says, and that a figure given as a measurement appears there.

**4. Are the stand-ins still stand-ins?**
Each stand-in in `02_plan.md` put off a check against the real thing. Check whether that check has since been made, and whether it is still listed under `## Still owed` where it has not.

## Method

For a large surface, spawn one subagent per question above, each given the document sections it needs and the code paths those sections name.

Every finding cites both sides: the document and line that states the rule, and the file and line that departs from it. An observation with only one side is a code-quality opinion for a different review.

## Output

Append to `05_progress/review.md`:

| # | Finding | Document says | Code does | Phase |
|---|---------|---------------|-----------|-------|

Then report the findings to the user, the ones that matter most first, with any decision entry that should move to ❌ as a result.
