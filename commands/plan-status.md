---
description: Show feature plan status for the current workspace
allowed-tools: Bash(find:*), Read, Glob, Grep
model: haiku
---

# /plan-status — Workspace Feature Status

Scan for all feature plans under the **current working directory** and display their status.

## Process

1. Find every `05_progress_overview.md` under the current working directory with Glob: `**/docs/*/05_progress_overview.md`

2. For each one, take the feature name from the directory path, read the phase table and the `## Still owed` section, and count phases in total and done, and entries still owed. An overview written under 4.x has `## Standing Flags` in that place and `COMPLETED` for `Done`.

3. Display a summary table:

```
Feature Plans in {current_directory}:

  Feature              Status       Progress    Owed   Path
  ────────────────────────────────────────────────────────────────
  ai_assistant         In progress  3/5 phases  —      docs/ai_assistant/
  video_pipeline       In progress  1/3 phases  1      docs/video_pipeline/
  api_refactor         Done         2/2 phases  —      docs/api_refactor/
```

4. List what is still owed below the table, with the feature and the phase it came from.

5. If no `05_progress_overview.md` files are found, report: "No feature plans found under {current_directory}."

## Scope

Look only under the current working directory, leaving parent directories and sibling projects alone.
