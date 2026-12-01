---
name: retro
description: >
  This skill should be used when the user asks to "retro", "evaluate zforge",
  "review plugin performance", or wants to assess how well zforge's documents
  and commands served a feature. It looks at the workflow scaffolding and
  leaves the project's technical decisions to other reviews.
---

# Zforge Retro

Look back at how zforge's documents and commands served one feature. The output is for improving the plugin.

## Run

1. Convert the feature name to snake_case. Read `docs/{feature_name}/session_log.md`, the process notes in `decision_review.md`, the overview and the phase files.
2. A retro needs a session that remembers the work. In a fresh session with no work on the feature, or with an empty `session_log.md`, say so and stop.
3. Write the result to `docs/{feature_name}/.zforge-retro/{session_id}.md`.

## What to look at

- **Used:** which documents and sections were read again after they were written, and by whom.
- **Unused:** which were filled in and never read, or left as template text.
- **In the way:** where following the documents cost time without changing a decision, and how much time.
- **Missing:** where something had no home and was improvised or lost.

Each point cites a file, a section or a moment in the session. `../../tools/corpus_retro.py` reports sizes and counts across feature trees.

The subject is the scaffolding: templates, file structure, commands. The design of the feature and the quality of its code belong to other reviews.

## Output

```markdown
# Retro — {feature_name} — {session_id}
Date: {date}
Sessions so far: {count from session_log.md}

## Used
## Unused
## In the way
## Missing
## Suggested plugin changes
```

Most retros are short. A heading with nothing under it is left out.
