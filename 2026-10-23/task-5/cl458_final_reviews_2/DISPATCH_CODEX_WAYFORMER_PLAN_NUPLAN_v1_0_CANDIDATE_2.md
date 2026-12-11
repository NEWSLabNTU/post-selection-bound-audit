# Dispatch: second freeze candidate of the Wayformer nuPlan plan (to the Codex session that wrote `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md`)

Written 2026-11-21 14:13 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as before: offline, no server, no label or result, write only the files named below.

## Inputs (check each SHA-256 first; stop if one differs)

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE.md` — `e8c0ab09a4cf890c4a9e7ff6495695975efe22e4a59817f33aa31da2bef92a95`
- Cross-family review: `cl457_plan_candidate_gate\CROSS_FAMILY_REVIEW_WAYFORMER_PLAN_CANDIDATE.md` — `871a04bd346fb87da882aa89b6c86afa6161bc55d79b62cdfb69f9c45b60f269`

## Changes

Apply the review's four MUST findings and three SHOULD findings with its replacement text verbatim:

1. **M1** — replace the paragraph at candidate line 136 by the review's full list of Wayformer-bound program versions, add its sentence after line 276, and record, as the review asks, that the frozen clauses saying the original scripts are unchanged or only wrapped are met for Wayformer by a disclosed model substitution. The reviewer of this dispatch verified five of the hard-coded sites (`cl162\core.py:16`, `cl240_core.py:15`, `cl131\common.py:11`, `cl259_run.py:184`, `cl286_analysis.py:250`, `cl158_posthoc2.py:213`); open the others as you write the list, and drop any program the plan does not in fact reuse.
2. **M2** — the four replacement rows for lines 199, 200, 201 and 208 (held-out tables use Wayformer's own L cuts).
3. **M3** — the replacement of the second sentence of line 13 (training set: the 705,832 records AutoBot actually trained on) and the two Source-register rows.
4. **M4** — the replacement of the first two sentences of the second column at line 325, exactly as the review gives it, including the list of reviewer supplements that the lead adopts by approving the exact bytes.
5. **S1** — the sentence fixing `--m-mm` for the ego CL168 run and the N2 wrapper.
6. **S2** — the disclosure sentence of the P_diff interruption enters the signing table as a row, status "signed with the approval of this file's exact bytes"; adjust line 367 as the review says.
7. **S3** — the replacement of the first sentence of line 231.

Keep the title as "v1.0 · nuPlan（冻结候选）" and add "第二稿" after it. In the first paragraph, replace the candidate sentence by: this file is the second freeze candidate; it becomes frozen when the lead approves its exact bytes and the digest is pushed to the external timestamp repository.

If you find any replacement text of the review wrong against the sources, do not apply it; list it in the change log with both `file:line` citations. Change nothing else.

## Deliver

In `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`: `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`, `CHANGES_CANDIDATE_TO_CANDIDATE_2.md` (one row per finding: candidate line, new line, what changed; a row for anything not applied; a closing statement, with the command used, that a full-text comparison shows no other difference), and `APPROVAL_ITEMS_CANDIDATE_2.md`: the list, one line each with the plan line and the source record line, of every reviewer supplement or proposal that the lead adopts by approving the bytes (the items named in M4, the placebo exclusion, the P_diff disclosure sentence). Reply with the three SHA-256 values and the content of the approval list.
