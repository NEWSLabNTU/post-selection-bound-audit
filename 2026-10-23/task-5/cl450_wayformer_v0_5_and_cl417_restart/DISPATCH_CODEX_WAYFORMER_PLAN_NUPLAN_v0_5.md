# Dispatch: revise the Wayformer nuPlan replication plan to v0.5 (to the Codex session that wrote `WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_4_DRAFT.md`)

Written 2026-11-21 01:22 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as before: offline, no server, no label or result, write only the files named below.

## Inputs (check each SHA-256 first; stop if one differs)

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_4_DRAFT.md` — `a4164cf5a18e10b47140a0e5d20dc813e7efdcc27d91c404e3a22264086a15cb`
- `cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md` — `2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3`
- `cl450_wayformer_v0_5_and_cl417_restart\RULINGS_2026-11-21_0121_wayformer_open_2_3_6.md` — `3fb42e1aeb3f61205d297435426b68e5a136d71a812cb1289b1058ee9b5c1bfa`

## Changes

1. **Δ (Open 2): closed.** Δ_WF = 0.01 × the arithmetic mean over the three registered Wayformer systems of the development native S0 Top-1 ADE day-equal mean, in mm, compared at full precision, fixed before any Wayformer policy gain is seen. AutoBot's 3.185 mm is not used for Wayformer. For the supplementary m references and the exposure precision reference, apply the same principle (the frozen definition evaluated on Wayformer's own registered systems); where a frozen definition names AutoBot's seed 2 specifically, use Wayformer's 20261007. If any of these cannot be written without a further choice, keep that one sub-item Open with both sides.
2. **L bands and common support (Open 3): closed.** The two positive-L boundaries are the terciles of positive L over Wayformer's replaceable development windows, computed label-free before any scoring, by the same quantile rule and tie handling that produced 26 / 52 for AutoBot (cite the frozen line; if the frozen text does not state the quantile type or the side of equality, keep exactly that sub-item Open). The held-out set applies the development boundaries. The candidate-count comparison keeps its six rows n = 1, 2, 4, 8, 16, 32 on the common support L ≥ 32; the adaptive "at least 1,000 windows" alternative is dropped. The noise comparison's U32 stays on L ≥ 32.
3. **Ledger (Open 6): closed.** The ego ledger keeps the full six-mode output; the held-out ledger budget is to be computed from the label-free action counts and recorded before the held-out build.
4. **Blind final fit: no longer open.** P_diff interruption: restart from step 0 with the same seed; if any interruption occurred the paper does not say "fitted once per system" without the disclosure sentence. Failure after labels are read and before sealing: relaunch permitted, no cap, under the five conditions of the ruling record (quote them). Repairs: only those that change no numerical operation, reviewed and rehearsed on stand-ins (marked as awaiting the lead's confirmation, as the record marks it).
5. **Scope paragraph.** Replace the sentence on the WOMD module by the ruling: only nuPlan is registered now; WOMD with Wayformer is registered later and separately, stating which results were known at that time. Remove from this document any remaining statement that a WOMD decision is pending within it.
6. **Open 4 (literal English).** Do not close it. Put the sentences to be signed in one table at the end: frozen source `file:line`, the frozen sentence verbatim, the proposed Wayformer sentence verbatim, and the reason the original cannot be printed. Nothing else in this table.
7. **Open 5 (training host and run settings).** Keep open; state that batch size, precision and host are fixed after the label-free pilot of the data build reports measured memory, and before training starts.

Change nothing else.

## Deliver

In `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`: `WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_5_DRAFT.md` and `CHANGES_v0_4_TO_v0_5.md` (one row per change with v0.4 and v0.5 line numbers, and a closing statement, with the command used, that a full-text comparison shows no other difference). Reply with the two SHA-256 values, the remaining Open list and the sentence table of item 6.
