# Templates without mandates

**Status:** design, for v5.0.0
**Supersedes:** `acceptance-by-risk-and-judgment.md`, `evidence-artifacts-outside-the-docs-tree.md`,
`prompts-instead-of-mandates.md` and `acceptance-writes-the-verdict.md`, with the phase, acceptance
and planning contracts and the evidence scale they describe
**Evidence base:** `tuurny/_retro_notes/2026-12-01_arms-amr_audit_ratchet_and_workflow_overconstraining.md`
§3, the owner's ruling; `tuurny/_retro_notes/2026-12-01_arms-amr_planner_re-audit_of_milestones_6_and_8.md`
and `2026-12-01_arms-amr_planner_re-audit_facts/E_workflow_mechanics.md` beside it — twenty phases of
two milestones, measured from their merge commits and session transcripts.

---

## The principle

zforge gives a feature's documents a place and leaves the procedure to the planner.

Releases 4.1 to 4.4 each answered a cost of the procedure with a finer procedure: a risk-keyed
acceptance, then artifacts outside the tree, then prompts for mandates, then a shorter verdict.
Each was right about the cost it answered, and the plugin grew each time. 5.0.0 removes the
procedure.

## What the record showed

Twenty phases, 12,650 changed program lines, 9,089 changed test lines.

| Measure | Value |
|---|---|
| Phase files at the end | 772 KB, 126,654 words, 85 evidence rows, about 215 decision rows |
| Documentation words per changed program line | 12.1 overall; 6.9 in the planned phases; 21.0 in the follow-on phases |
| Active minutes per changed program line | 0.10 in the planned phases; 0.34 in the follow-on phases |
| Phases created by "new scope is a new phase" | 9 of 20; one changed no program line |
| Standing flags on one feature | 2 after its first phase, 20 at the end |
| Decisions that reached the owner's ledger by promotion | 0 of the first 106, then eleven waiting at once |
| Top execution class reached | 16 times: 13 by an installed package against a stand-in, 3 on the real system |
| Phases with a net removal of program lines | none |
| Acceptance runs | 24, about 5 % of active phase time; 20 of 20 phases accepted with notes |

Three readings of those figures decide the design.

1. **Form rose with the model and fitness did not.** Four rules that later ended six healthy runs
   on the real system each had an evidence row and a passing verdict. What each row showed was
   that the rule fires on the stand-in. For two of them acceptance's own contribution was a test
   that the rule fires, which fixed the rule in place.
2. **The procedure had one direction.** A deletion was gated twice, by a pause trigger and by a
   planning gate. An addition was free. Flags closed only on new evidence, and each acceptance's
   notes became the next phase's brief.
3. **What caught defects was a question, not a tier.** About 24 behavioural defects were found
   at acceptance, nearly all from pointed questions the planner wrote into the dispatch. The two
   tiers found mismatches between a row and its artifact.

The plugin's own channel for reporting ceremony, the process notes and `/zforge:retro`, was not
used once in the five days.

## What 5.0.0 removes

- The phase, acceptance and planning contracts, and the `acceptance-agent`.
- The evidence scale, the Verification Matrix, required and achieved classes, materiality and
  the floor.
- The nine phase states, the spawn and report contracts and the budget-stop clause.
- Standing flags as a condition of completion.
- "New scope is a new phase", decision reach and promotion, the artifact directory, the commit
  rules and the completion bookkeeping.
- The pause triggers and planning gates, the ones on deletion included.
- The retro's six scored dimensions.
- The tests that pinned sentences of the contracts.

The surfaces an agent reads went from 32,363 words to about 11,000.

## What stays, in a lighter form

| Kept | Why |
|---|---|
| The document tree and its names | Any session can find where a feature stands |
| A phase file that is a brief and a record | Three phases in the record were finished by a fresh agent from the file alone, with no work lost. The file is now nine short sections |
| `## Stand-ins` in the plan, and a result that names what a check ran against | The record never claimed the real system was shown when it was not |
| `## Still owed` in the overview | What a stand-in put off stays visible. It is a list and gates nothing |
| A second reader with pointed questions | Stated as advice in `feature-execution`, with both questions: what would show the result wrong, and what the change costs the person who uses it |
| `decision_review.md` | The owner's own decisions, with their words |
| `07_harness_conventions.md` | Run scripts and timings were reused across phases |

## What moved to the planner's judgment

Whether a change needs a phase of its own, how far to check a result, which model works a phase,
when to commit and when to stop for the user. The project's instruction file is where a project
states its own rules on these.

## What this release leaves to others

In the record, the whole suite once per phase, a worktree per phase and briefs that forbade
weakening an earlier check were the project's own rules, and the review that ran beside the work
looked for missing protection only. A lighter zforge changes none of those. The review skill that
replaces `intent-audit` carries the second direction.

## Trees written under 4.x

They stay readable. `template-conventions` and the README say how their sections and status
words read. `tools/corpus_retro.py` measures the phase files of such trees.
