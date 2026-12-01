---
name: template-conventions
description: >
  This skill should be used when the user asks to "plan a feature", "what goes
  in the phase file", "which file owns this", "where should this doc go", or
  when writing, reading or updating any zforge feature document under
  docs/{feature}/. Provides the document tree, what each file is for, who
  writes it, and the naming conventions.
---

# Zforge Template Conventions

A feature's documents live in `docs/{feature_name}/`, snake_case, unless the project's instruction file names another place. Each file has one job. The templates are in the plugin's `templates/` directory. A section the feature has no use for is deleted from its copy.

## The tree

| File | Written by | What it holds |
|------|-----------|---------------|
| `00_design_spec.md` | Planner | The problem, who has it, what they need, where the feature ends |
| `01_context.md` | Planner | Doc Map, key decisions, open questions |
| `02_plan.md` | Planner | The technical approach and the phases |
| `discussion.md` | Planner | Reasoning during planning, written while thinking |
| `decision_review.md` | Planner appends, user answers | Decisions made without stopping for the user |
| `05_progress_overview.md` | Planner | One row per phase, and what is still owed |
| `05_progress/05_XX_*.md` | Whoever works the phase | The phase's brief and its result |
| `session_log.md` | Planner | Which sessions touched the feature |

Created when the feature needs them:

| File | When |
|------|------|
| Core patterns doc | The feature changes data models, abstractions or architectural patterns |
| `03_integration_summary.md`, `04_integration_plan.md` | The plan spans backend and frontend |
| `07_harness_conventions.md` | Someone learns how the project is run or observed, and a later phase would otherwise learn it again |
| `05_progress/review.md` | The zforge review workflow has findings |
| `06_post_deployment.md` | At completion |
| `08_configuration.md`, `09_troubleshooting.md` | Configuration or gotchas emerge |
| `.zforge-retro/*.md` | The zforge retro workflow is run |

## Phase files

A phase file is the brief for one piece of work and the record of how it went.

The planner writes the brief: `## Goal`, `## Scope`, `## Read first`, `## Tasks`, `## Done when`. Whoever does the work writes the record: `## Result`, `## Decisions`, `## Open items`, and `## Where this stands` when the work stops part-way.

`> Status:` in the header is `Not started`, `In progress`, `Blocked` or `Done`. The planner sets `Done` after looking at the result.

`## Result` says what was run and what it ran against. A check against a stand-in for the real thing, such as a mock, a simulator or a staging copy, names the stand-in.

## Who writes what

- `05_progress_overview.md` is kept by the planner, so two sessions never write it at once.
- A phase file is written by the one session working that phase.
- `07_harness_conventions.md` is appended by whoever learns the fact.
- `decision_review.md` holds the decisions the user would want a say in. Implementation conventions stay in the phase file's `## Decisions`.

## Naming and numbering

`00`–`02` and the `05` family have fixed prefixes. Other documents are named for what they are and numbered by creation order. The Doc Map in `01_context.md` lists each with its purpose. `discussion.md`, `decision_review.md` and `session_log.md` are unnumbered.

- Feature folders: `snake_case`, such as `ai_assistant/`
- Phase files: `05_XX_description.md`, such as `05_01_backend_schema.md`
- Archive: `_archive/{name}__{date}.md`

## Trees written under 4.x

Phase files written under zforge 4.x carry `## Agent Prompt`, `## Evidence Required` and `## Acceptance` sections and status words such as `COMPLETED` and `REPORTED`. Read them as written. `COMPLETED` is `Done`; `REPORTED` is `In progress` with a result waiting for the planner.
