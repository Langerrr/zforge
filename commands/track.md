---
description: Show a feature's progress, what is owed and open decisions
argument-hint: [feature-name]
allowed-tools: Read, Edit, Glob, Grep
model: haiku
---

# /track — Feature Progress

Show where a feature stands, including what it still owes.

## Arguments

- `$1`: Feature name (snake_case or will be converted)

## Process

1. Convert the feature name to snake_case and locate `docs/{feature_name}/05_progress_overview.md`, then `docs/**/{feature_name}/05_progress_overview.md` on a unique directory match, then `{feature_name}/05_progress_overview.md`.
2. If not found: "No plan found for '{feature_name}'. Run `/zforge:plan {name}` to create one."
3. Read the overview, every phase file, and `decision_review.md`.

Phase status is each phase file's `> Status:` header, shown as written. Tasks are the checkboxes in the phase file.

## Report

```
## {Feature Name} — Progress

Phases: {done}/{total}

Phase  Name                 Status        Tasks   Last Activity
────────────────────────────────────────────────────────────────
1      Backend Schema       Done          5/5     2026-02-08
2      Backend API          In progress   6/7     2026-02-09
3      Frontend Types       Not started   0/4     —

### Still owed (1)
- From phase 1: migration not yet run against a copy of production. Settled by: one run on the staging copy

### Decisions awaiting review: 3 🟡
- Most recent: D3 — tri-state run status supersedes D1

### Open items
- Phase 2: migration ordering under concurrent writes, waiting on the planner
```

Lead with what is owed and what waits on the user.
