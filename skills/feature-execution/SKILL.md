---
name: feature-execution
description: >
  This skill should be used when the user asks to "orchestrate the feature",
  "run the phases", "resume implementation", "continue the plan", "the phase
  agent died", "the agent stopped on its usage limit" or "is this phase done",
  and whenever the zforge feature-orchestrate or feature-resume workflow
  executes. Describes how a plan's phases are found, handed out, picked up
  again and closed through the feature's documents.
---

# Feature Execution

A plan is worked phase by phase. The documents carry the state, so any session can pick the work up: `05_progress_overview.md` says where each phase stands, and each phase file holds its own brief and result. How to schedule, how much to check and when to stop for the user are the planner's calls, made with the project's instruction file in hand.

## Finding where things stand

Read `05_progress_overview.md`, `02_plan.md`, the Doc Map in `01_context.md`, and `07_harness_conventions.md` where the feature has one. Then read the phase files that are not `Done`.

A phase marked `In progress` whose `## Result` is filled in has been worked and waits for the planner's look. One with nobody working on it and no result was interrupted: its `## Where this stands` and the code on disk say how far it got, and `git status` and `git log` settle it where the two disagree. Where the overview and a phase file disagree about a status, the phase file is the later word.

A phase is ready when the phases it depends on are `Done`.

## Handing a phase out

The phase file is the brief. A phase agent is pointed at the file and reads the rest from there, so the brief is written once. A brief that leaves its reader guessing about the goal, the scope or how to tell the work is done gets rewritten before it is handed out.

Phases run one after another. Two run side by side when neither depends on the other and they touch separate files. The planner works a small phase itself.

Which model works the phases is the user's choice. Ask once at the start of a run where they have not said.

## Closing a phase

The agent writes `## Result` and reports. The planner then looks at the diff, at the output of what was run, and at the behaviour itself where it can be reached. How far that look goes follows what would be lost if the result were wrong.

A second reader earns its cost when it is given pointed questions. Hand it the diff and ask what would show the result wrong, and what the change costs the person who uses it.

A phase that meets its goal is marked `Done` in its file and in the overview. What is still owed, such as a check that needs the real system, goes in the overview's `## Still owed` with what would settle it.

A decision the user would want a say in goes to `decision_review.md`, and the work goes on. A choice that is the user's alone waits for them.

A fact about how the project is built, run or observed goes into `07_harness_conventions.md` when it is learned.

## When work stops part-way

An agent that stops before its phase is finished writes `## Where this stands`: what is done, what is half-done, the next action. The session that resumes starts from there and from the code on disk.

## Finishing

When every phase is `Done`, the overview's header says so, `session_log.md` gets its row, and the user hears what was built and what is still owed.
