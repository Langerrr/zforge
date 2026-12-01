---
description: Plan a feature and write its document tree
argument-hint: [feature-name] [--spec file] [--kind requirements|implementation]
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, Task, Agent, AskUserQuestion
---

# /plan — Feature Planning

Turn an agreed idea into a feature's document tree: a design spec, a context file, a technical plan and one file per phase. The discovery conversation comes first and belongs to `superpowers:brainstorming` or `ce:brainstorm`, or the user arrives with a spec.

## Arguments

- `$1` — feature name (converted to snake_case for the directory)
- `--spec <file>` — a requirements document to plan from
- `--kind requirements` — stop after `00_design_spec.md` and `01_context.md`, for work a later session will plan. The default, `implementation`, writes the whole tree.

## Before writing

1. Resolve the docs path: `docs/{feature_name}/`, unless the project's instruction file (`CLAUDE.md`) names another convention. Where the directory exists, read its `05_progress_overview.md` and ask whether to re-plan or continue.
2. Load the `template-conventions` skill.
3. Read what is already known: the conversation, the spec, the project's instruction file, the code the feature touches, and the project's other feature trees for its habits.

Fill each gap the cheapest way that works: read it, then derive it from what you read, then show the user a proposal to correct, and ask an open question last. Looking something up costs you little; answering a question costs the user more.

## Writing the tree

Copy the templates from `${CLAUDE_PLUGIN_ROOT}/templates/` and fill them in this order. Show the user each one as it is written, so they can correct it before the next builds on it:

1. `00_design_spec.md`: the problem, who has it, what they need, where the feature ends.
2. `01_context.md`: the Doc Map, decisions already made, open questions.
3. `02_plan.md`: the approach and the phases. Size each phase so that it delivers something a person can look at. One phase is a plan.
4. `05_progress_overview.md` and one `05_progress/05_XX_*.md` per phase, each a brief someone could work from without this conversation.
5. `decision_review.md` and `session_log.md`.

Write `discussion.md` as you plan: reasoning goes in as it happens, and the file stays in the tree.

Delete the template sections the feature has no use for. A small feature gets a small plan: `00_design_spec.md`, `01_context.md` and `02_plan.md` can be the whole tree, and the rest is for work that spans phases or sessions.

## Done

Tell the user where the tree is, what the phases are, and which questions are still open. `/zforge:feature-orchestrate` or `/zforge:feature-resume` works the plan.
