---
description: Work a feature plan phase by phase with phase agents
argument-hint: [feature-name]
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, Task, Agent, SendMessage, AskUserQuestion
---

# /feature-orchestrate — Work the Plan with Agents

Take a feature's plan to the end, handing each phase to a phase agent and closing it yourself.

Load the `feature-execution` skill for how phases are found, handed out and closed.

## Arguments

- `$1`: Feature name (snake_case, or will be converted)

## Start

1. Resolve `docs/{feature_name}/`, or a unique `docs/**/{feature_name}/` where that is absent. With no match, say so and suggest `/zforge:plan`.
2. Read where things stand, as the skill describes. Add this session's row to `session_log.md`, created from `${CLAUDE_PLUGIN_ROOT}/templates/session_log.md` where absent.
3. Tell the user in a few lines which phases are done, which is next and what is still owed.

## Run

Hand each ready phase to `zforge:phase-agent`, close it when it reports, and go on to the next. Keep going while the plan answers the questions that come up. Stop for the user when a choice is theirs, or when a phase has failed twice the same way.

## End

Report what was built, what is still owed, and which decisions wait in `decision_review.md`.
