# Dispatch: independent review of the Wayformer replication plan v0.3 (to a fresh Codex session)

Written 2026-11-21 00:10 (UTC+08:00) by the reviewer. Open a **fresh** Codex session — not the one that drafted the plan. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is

Wayformer (K = 31) is the pre-registered secondary replication of a study whose primary model is AutoBot (K = 14). The plan under review says, for every registered arm, reference, endpoint, reading, table, noise control and exposure analysis of AutoBot, whether Wayformer repeats it unchanged, with a rewritten constant, or cannot repeat it as written. It will be frozen before any Wayformer label exists. After that, an item missing from the plan cannot be claimed as specified in advance, and a constant rewritten wrongly cannot be corrected without disclosure. You review it. You write no code and run nothing.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Open no development label, per-window or per-day result table, ledger payload, split-list entry, held-out or sealed data, and no WOMD data. Carry no AutoBot result into your review. Write only the output file named below. Check each SHA-256 below first and stop if one differs.

## Files

Under review:

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_v0_3_DRAFT.md` — `614021e335de39e7c5efe42b44c8512d3457a8b9ce84be9938fa1b5eb8fa896d`
- its notes: `cl443_wayformer_plan_v0_3\out\NOTES_FOR_REVIEWER_WAYFORMER_PLAN_v0_3.md` — `e988eaa4e3e3633c99fbde40750d4aaf747c99b6ff4dacace8431e4f9fe1ad4f`

Governing: every file in the plan's own Source register (verify the digests you rely on). Where the plan and a frozen text differ, the frozen text is right.

Changed since the plan was drafted: the blind final-fit specification is now v0.2, `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` — `032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252`, with `CHANGES_v0_1_TO_v0_2.md` beside it. The plan cites v0.1.

## What to look for

Report every finding of these three kinds, with `file:line` on both sides and the exact replacement text:

- **A. Missing.** A registered AutoBot item — arm, reference, endpoint, contrast, band, table, count, descriptive quantity, noise-control quantity, exposure quantity, failure branch — that has no row in sections 1, 2 or 4. Work from the frozen texts to the plan, clause by clause, not from the plan outward.
- **B. Wrong carry-over.** A row marked "同" that cannot be executed unchanged for K = 31 or for Wayformer's output format; a row marked "改" whose rewritten constant or rule differs from what the frozen definition implies; a row marked "待" for which the frozen texts do in fact decide.
- **C. A choice left for after labels.** Any quantity whose value, support, grid, threshold, tie rule, band level or wording could still be chosen after a Wayformer label exists and that is not listed in section 7.

Check in particular (state for each: confirmed, or wrong with evidence):

1. Section 3, every row: the AutoBot value, the Wayformer value, and the cited source lines. One known defect: the row on second-round fits says the ridge standardiser zeroes an "exactly constant" column; the frozen code uses the computed standard deviation (`cl244_core.py:64–78`, `keep = sd > 0`), as v0.2 of the blind-fit specification now states. List every other place where the plan inherits a statement that v0.2 changed.
2. Section 5: each ordering constraint against the clause cited for it. Is any lock stated that no frozen text supports, or any frozen lock missing? In particular the condition under which Wayformer training data may be built, and whether AutoBot's exposure retraining gates anything of Wayformer.
3. Section 6: each row against the frozen sentence it cites. Which frozen English sentences contain "three", "14", a root of 14, AutoBot's Δ or AutoBot's development history, so that they cannot be printed for Wayformer as they stand? Give the complete list with `file:line`.
4. Section 4 (WOMD): the same three kinds of finding, against the WOMD training registration and addendum 04. This part may be frozen later than the nuPlan part: say whether sections 1–3 and 5–6 can be frozen without it as they stand, and what would have to be cut or marked.
5. Section 7: is each Open item stated with both sides, and is any of the eleven in fact decided by a frozen text or an existing ruling record?

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl445_gate_spec_v0_2_survey_wayformer_plan\REVIEW_WAYFORMER_PLAN_v0_3.md`, in English: verdict in three lines; findings numbered, each MUST (kind A, B or C) or SHOULD, with replacement text; the five checks, one paragraph each; what you did not check. Reply with the SHA-256 of the file and the list of MUST findings only. No style commentary; no safeguards beyond what the frozen texts require; no new analyses.
