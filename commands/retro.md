---
description: Look back at how zforge served a feature
argument-hint: [feature-name]
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git:*), Bash(mkdir:*), Bash(ls:*)
---

# /retro — Zforge Workflow Retrospective

Look back at how zforge's documents and commands served a feature. The output feeds plugin improvement.

## Arguments

- `$1`: Feature name (snake_case or will be converted)

## Run

Invoke the `zforge:retro` skill for feature `$1` and write its output to `docs/{feature_name}/.zforge-retro/{session_id}.md`.

Then give the user a short summary: what was used, what got in the way, and any change worth making to the plugin.
