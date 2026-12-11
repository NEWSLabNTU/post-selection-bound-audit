# Dispatch: produce the freeze candidate of the Wayformer nuPlan replication plan (to the Codex session that wrote `WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_6_DRAFT.md`)

Written 2026-11-21 12:38 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as before: offline, no server, no label or result, write only the files named below.

## Inputs (check each SHA-256 first; stop if one differs)

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_6_DRAFT.md` — `e5dd820d4bfa97b81749a5b515bba55495b5634cd50b981acc77f7ee57383443`
- Resolution check: `cl455_plan_v0_6_gate\RESOLUTION_CHECK_WAYFORMER_PLAN_NUPLAN_v0_6.md` — `9c0e1ffdca30bcce53eb8d4416c8c2761f027b2d47de28c4f54dba91949ed192`
- Ruling record: `cl456_plan_freeze_candidate\RULINGS_2026-11-21_1236_seven_sentences_and_concentration.md` — `b40a4322fd08ac0b45f6ec3b4ae6058e00ff815cdce0ca7ca0f25af457b2aba9`

## Changes — exactly these four

1. **The one remaining MUST of the resolution check** (fixed-width analysis code). Insert its "Exact insertion after WF6:134" paragraph and make its "Exact replacement for the first two sentences of WF6:264", verbatim, and make the rows it names (WF6:53, 63–69, 114–119) refer to the Wayformer-bound versions. The reviewer verified the basis: `cl168_cross_seed_s2_s3\cl168_cross.py:46,170` (`K = 14`; `n_occ != K` stops) and `cl172_additivity_and_cheap_estimators\cl172_analysis.py:29` (`K = 14`).
2. **Seven sentences signed.** Mark the seven new rows of the signing table as signed, 2026-11-21 12:36, citing the record. Remove the statements that they are unsigned or unusable.
3. **Concentration details confirmed.** Change their status from "reviewer's elaboration, awaiting confirmation" to confirmed by the lead, 2026-11-21 12:36, citing the record; keep the five lines verbatim.
4. **Open list and title.** Open now contains one item only: training host and run settings, fixed after the label-free pilot of the data build and before training. Retitle the document "Wayformer 次要复现计划 v1.0 · nuPlan（冻结候选）" and state in the first paragraph that it becomes frozen when the lead approves its exact bytes and the digest is pushed to the external timestamp repository; until then it is a candidate.

Change nothing else.

## Deliver

In `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`: `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md` and `CHANGES_v0_6_TO_v1_0_CANDIDATE.md` (one row per change with v0.6 and candidate line numbers; a closing statement, with the command used, that a full-text comparison shows no other difference). Reply with the two SHA-256 values and the Open list.
