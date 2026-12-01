---
name: feature-resume
description: Resume an existing zforge feature plan, working one phase at a time in this session.
---

# Work the Plan in This Session

Continue a feature plan with the planner doing the work itself and talking with the user between phases.

Load `$zforge:feature-execution` for how phases are found and closed.

## Arguments

- `$1`: Feature name (snake_case, or will be converted)

## Start

Resolve the feature directory and read where things stand, as `$zforge:feature-orchestrate` does, and add this session's row to `session_log.md`. Before changing anything, tell the user which phases are done, which was interrupted and which is next.

## Work

Take an interrupted phase first, from its `## Where this stands`; otherwise the next one in order. Work it as a phase agent would, writing `## Result`, `## Decisions` and `## Open items` as you go. What is settled with the user in conversation goes into the phase file too, where the next session can find it.

Closing a phase here means checking work you just did. Read the output of the checks from disk, and run anything that depends on a clean state from a clean state.

Then ask the user: go on to the next phase, run `$zforge:review` for feature `{name}`, or stop.
