# zforge

A lightweight template framework for multi-session feature work in Claude Code and Codex.

zforge gives a feature a folder of documents with stable names, each with one job, so a later session can find where the work stands. It supplies the structure and the templates. How a phase is worked, checked and closed is the planner's judgment, guided by the project's own instruction file.

Methodology lives elsewhere: discovery in `superpowers:brainstorming`, test discipline in `superpowers:test-driven-development`, debugging in `superpowers:systematic-debugging` and `compound-engineering:ce-debug`, boundary analysis in `distributed-architect:dist-check`, async state reasoning in `distributed-architect:async-reasoning`, and general code review in the host's code review and `compound-engineering:ce-review`.

## Workflows

| Workflow | Claude Code | Codex | Description |
|----------|-------------|-------|-------------|
| Plan | `/zforge:plan <name> [--spec file] [--kind ...]` | `$zforge:plan` or “Use zforge to plan…” | Write the feature's document tree from the templates |
| Orchestrate | `/zforge:feature-orchestrate <name>` | `$zforge:feature-orchestrate` | Work the plan phase by phase with phase agents |
| Resume | `/zforge:feature-resume <name>` | `$zforge:feature-resume` | Work the plan in the current session, checking in between phases |
| Review | `/zforge:review --feature <name>` | `$zforge:review` | Check the implementation against the feature's own documents |
| Debug | `/zforge:debug` | `$zforge:debug` | Route a concrete failure through the right debugging methodology |
| Track | `/zforge:track <name>` | `$zforge:track` | Progress, what is still owed, and decisions awaiting review |
| Status | `/zforge:plan-status` | `$zforge:plan-status` | Feature status across the workspace |
| Retro | `/zforge:retro <name>` | `$zforge:retro` | Look back at how zforge's documents served a feature |

## The document tree

`/zforge:plan` writes to `docs/{feature_name}/`:

```
docs/{feature_name}/
├── 00_design_spec.md          # The problem, who has it, what they need, where the feature ends
├── 01_context.md              # Doc Map, decisions, open questions
├── 02_plan.md                 # The approach, the phases, stand-ins, rules that span phases
├── discussion.md              # Reasoning captured while thinking
├── decision_review.md         # Decisions awaiting the user's review (🟡 → ✅/❌)
├── session_log.md             # Sessions, and how each ended
├── 05_progress_overview.md    # One row per phase, and what is still owed
└── 05_progress/
    └── 05_XX_{phase}.md       # A phase's brief and its result
```

Documents beyond this set are named for what they are, numbered in whatever slot is free, and listed in the Doc Map. A template section the feature has no use for is deleted from its copy.

## How it works

**The documents carry the state.** `05_progress_overview.md` says where each phase stands and what is still owed. Each phase file holds its own brief and its own result. A session that starts cold reads those and knows where to pick up.

**A phase file is a brief and a record.** The planner writes the goal, the scope, what to read first, the tasks and how anyone can tell the work is done. Whoever does the work writes what was done, what was run and against what, the decisions made and what is still open.

**The planner closes a phase by looking at it.** How far that look goes follows what would be lost if the result were wrong. A check that ran against a stand-in for the real thing says so, and the check against the real thing stays listed as owed until it is made.

**Decisions wait for the user without stopping the work.** The ones the user would want a say in go to `decision_review.md`. A choice that is the user's alone waits for them.

**Interrupted work is picked up from disk.** An agent that stops part-way writes where the phase stands. The next session starts from that and from the code.

## Scaling

| Task | Claude Code | Codex | Documents |
|------|-------------|-------|-----------|
| Bug fix | `/zforge:debug` | `$zforge:debug` | None |
| Small feature | `/zforge:plan` + implement | `$zforge:plan` + implement | `00`, `01`, `02` |
| Medium feature | `/zforge:plan` → `/zforge:feature-resume` | `$zforge:plan` → `$zforge:feature-resume` | The core set |
| Large feature | `/zforge:plan` → `/zforge:feature-orchestrate` → `/zforge:review` | `$zforge:plan` → `$zforge:feature-orchestrate` → `$zforge:review` | The core set, one file per phase |

## Skills and agents

| Surface | Purpose |
|---------|---------|
| `template-conventions` (skill) | The tree, what each file is for, who writes it, naming |
| `feature-execution` (skill) | How phases are found, handed out, picked up again and closed |
| `retro` (skill) | Looking back at how the documents served a feature |
| `zforge:phase-agent` (agent) | Implements one phase from its phase file and writes its result there |
| `plan`, `feature-orchestrate`, `feature-resume`, `review`, `track`, `plan-status`, `debug`, `phase-agent` | Codex-native entry points under `codex/skills/` |

The three shared skills live under `skills/`, where both hosts load them. Claude Code loads the agent from `agents/`. Codex-only skills live under `codex/skills/`; the Codex manifest loads both roots, while Claude Code's default scan sees only the shared root. Public Codex package assembly is recorded in [docs/public-codex-packaging.md](docs/public-codex-packaging.md).

`tools/corpus_retro.py` reports sizes and counts for phase files that carry an `## Evidence Required` table, which trees written under 4.x do.

## Installation

### Claude Code

```bash
git clone https://github.com/Langerrr/zforge.git
claude --plugin-dir ./zforge
```

### Codex

The repository includes `.codex-plugin/plugin.json` and a local marketplace definition. Add the repository as a marketplace, install the plugin, then start a new Codex thread so the skills are discovered:

```bash
git clone https://github.com/Langerrr/zforge.git
codex plugin marketplace add /absolute/path/to/zforge
codex plugin add zforge@zforge-local
```

In the Codex app, select `@zforge`; in the CLI or a prompt, invoke a workflow explicitly (for example `$zforge:feature-resume`) or ask naturally: “Use zforge to resume implementation of `<feature>`.”

## Trees written under 4.x

Feature trees written under zforge 4.x stay readable. Their phase files carry `## Agent Prompt`, `## Evidence Required` and `## Acceptance` sections, their overviews carry `## Standing Flags`, and their status words include `COMPLETED` and `REPORTED`. The commands read them as written. The design behind 5.0.0 is in [docs/templates-without-mandates.md](docs/templates-without-mandates.md).
