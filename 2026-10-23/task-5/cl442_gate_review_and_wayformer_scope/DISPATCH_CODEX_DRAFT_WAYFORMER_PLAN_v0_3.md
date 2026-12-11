# Dispatch: draft the Wayformer replication plan v0.3 (to a fresh Codex session)

Written 2026-11-20 23:45 (UTC+08:00) by the reviewer. Open a fresh Codex session. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is for

The study audits agent selection under a fixed input budget with AutoBot (K = 14) as the sole primary model, on nuPlan (primary) and WOMD (cross-dataset). Wayformer (K = 31) is the pre-registered secondary replication. Its plan exists only as a draft of 2026-11-14 (v0.2), written before the second round of arms was designed. The lead has now ruled that Wayformer replicates **everything**. Both rounds on nuPlan are certainly included. WOMD with Wayformer is the reviewer's reading of the lead's words and awaits his confirmation: write it as a separable part (item 4 below) so that the nuPlan part can be frozen on its own if needed. The plan must be frozen and timestamped before AutoBot's held-out result is revealed, and before any Wayformer label exists. On Wayformer, every arm designed after seeing AutoBot's development results becomes specified in advance; that is the value of this document, so it must leave no choice to be made after Wayformer labels exist.

You write the draft. You write no code and run nothing.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. Connect to no server. Open no development label, per-window or per-day result table, ledger payload, split-list entry, held-out or sealed data, and no WOMD data. Specifications, registrations, code and reports may be read; where a report states AutoBot results, you may read it but carry no such number into the plan except where a frozen text already fixes a constant by it (then cite the frozen line). Write only the output files named below. Check each SHA-256 given here first and stop if one differs; record the SHA-256 of every other file you rely on.

## Sources

1. `cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md` — `ac4365c715d394b55473c610d5906bf0a12449d476ae7fbed93942781aefb3af` (the base; its decided items stay decided), and the three ruling records in that folder.
2. `cl122_wayformer_readiness\WAYFORMER_READINESS.md` and the two ruling records in that folder.
3. `cl442_gate_review_and_wayformer_scope\RULINGS_2026-11-20_2343_wayformer_scope_and_host.md` (today's ruling).
4. nuPlan, frozen: `cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md` — `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`; `cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md` — `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`; `cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` — `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`; the specifications they bind for C-med, N6, N6-1se, M1, M2, S, P_diff and the noise controls.
5. WOMD, frozen: `cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md` — `73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff`; the WOMD training registration in `cl205_womd_training_registration\`; `cl425…\WOMD_PREDICTIONS_v1_0.md` if you can locate it by name (record its SHA).
6. `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_1.md` — `56e8065cb28fcb949061f2da35f32fb7777d32f0e84372105d05748d1943a289` (shows which constants of the fit are tied to the predictor: feature columns, S0 summaries, slots).

## What the plan must contain

1. **Replication inventory.** One row per registered arm, reference, endpoint, reading, descriptive table, noise control and exposure analysis of AutoBot — nuPlan first round, nuPlan second round, WOMD — with: the frozen clause that defines it; whether Wayformer repeats it unchanged, repeats it with a rewritten constant, or cannot repeat it as written (say why); and whether on Wayformer it is specified before any Wayformer label.
2. **Every predictor-specific constant**, as a table: where the frozen texts or bound code say 14, slots 1–14, 111 or 43 or 36 feature columns, six modes, the L bands 26 / 52, Δ, the speed strata, the action counts, the grids — what each becomes for K = 31 and Wayformer's own output format, and from which label-free quantity it is derived. Where the frozen text gives no rule for deriving the Wayformer value, do not invent one: list it under Open.
3. **What is refitted on Wayformer's own labels and what is carried over.** Selection grids, tie orders, tolerances, band levels, criteria and readings are carried over unchanged. Fitted quantities (calibration tables, axes, ridge fits, thresholds, P_diff) are refitted on Wayformer's own development data by the same procedure. State this per item.
4. **WOMD with Wayformer.** What the WOMD registration and addendum 04 would require of a second model: training set and fraction, seeds, evaluation set, sealing, the pre-sealing noise controls, the one-read reader, the W states and forecasts. For each: inherited as is, inherited with a rewritten constant, or needs a decision. Do not decide scale or seed count.
5. **Order and locks.** What must be frozen before what: this plan before AutoBot's held-out reveal and before any Wayformer label; Wayformer's nuPlan development-stage fits before its own held-out read; whether the exposure retraining applies to Wayformer; the WOMD read order. Cite the frozen clause for each lock; where none exists, list under Open.
6. **Readings.** Keep section 6 of v0.2 as the base and extend it to the second-round contrasts and to WOMD, using only the wording classes already frozen for AutoBot. No new threshold.
7. **Open**, each with both sides and `file:line`: everything the lead must rule before freezing. Include at least: Δ for Wayformer; items Q3–Q7 of v0.2; seed count on each dataset; whether the exposure test and the noise controls are repeated in full; training batch size and precision (the readiness report estimates a peak of about 28.5 GB at the upstream setting, and the candidate hosts have one shared 32 GB card each).

Nothing in the plan may add, drop or alter an arm, grid, tie order, tolerance, level, criterion or English sentence of the frozen AutoBot texts.

## Deliver

Write to `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\` (create it): `WAYFORMER_REPLICATION_PLAN_v0_3_DRAFT.md` (in Chinese, like v0.2, with a Source register) and `NOTES_FOR_REVIEWER_WAYFORMER_PLAN_v0_3.md` (what you could not establish; the five places where a choice is most likely to be made after seeing Wayformer labels). Reply with the two SHA-256 values and the Open list only.
