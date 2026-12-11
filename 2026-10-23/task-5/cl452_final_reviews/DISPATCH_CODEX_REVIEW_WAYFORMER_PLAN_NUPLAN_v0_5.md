# Dispatch: pre-freeze review of the Wayformer nuPlan replication plan v0.5 (to a fresh Codex session)

Written 2026-11-21 11:39 (UTC+08:00) by the reviewer. Open a **fresh** Codex session — not the one that drafted the plan and not one that reviewed v0.3. Do not use the workflow skill, sub-agents or multi-agent orchestration.

## What this is

The plan fixes, before any Wayformer label exists, everything Wayformer (K = 31, three seeds) repeats of the registered AutoBot study on nuPlan. It is about to be frozen and timestamped. After that, an item missing from it cannot be claimed as specified in advance. An independent review of v0.3 made eighteen MUST findings; v0.4 and v0.5 claim to have applied them and nine rulings. Nobody has yet checked that claim line by line. You do.

## Rules

Offline, on files of `D:\Codex\2026-10-23\task-5\` only. No server. Open no development label, per-window or per-day result, ledger payload, split-list entry, held-out or sealed data, no WOMD data. Carry no AutoBot result into your review. Write only the output file named below. Check each SHA-256 first; stop if one differs.

## Files

- Under review: `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_5_DRAFT.md` — `39610b223b82a2262b5e6d1ea36bdf03a2ad8abc8e0da70a0b14d325c44a4556`
- Change logs in the same folder: `CHANGES_v0_3_TO_v0_4.md` — `ba33c594c4b9548ecaeacd15e61b04bf5992421007e1dbe40d3b6737bffbadea`; `CHANGES_v0_4_TO_v0_5.md` — `7f4a9b3d51ba11239f4de61c274a4551ff16f1e6a98df2ab6e7d6ad2af37b5dd`
- The v0.3 review: `cl445_gate_spec_v0_2_survey_wayformer_plan\REVIEW_WAYFORMER_PLAN_v0_3.md` — `fcf3f28a049549d715230854ca63de09d120be9419431634df10d32e922a6887`
- Ruling records cited in the plan's Source register, and every frozen text in that register (verify the digests you rely on). Where the plan and a frozen text differ, the frozen text is right.

## What to do

1. **Resolution check.** For each of findings 1–12 and 18 of the v0.3 review (13–17 concern WOMD and are out of scope), open the v0.5 lines the change log names and the frozen lines the finding cites. State: resolved; resolved differently but equivalently; not resolved; or resolved wrongly — with `file:line` and the exact replacement text. The reviewer of this dispatch verified only findings 1–5 and 12 at the level of their factual basis; treat none as checked.
2. **Rulings.** For each ruling written in (three seeds; no exposure retraining; noise controls in full; early data build on 243; Δ and L bands by the same rule; six-row common support L ≥ 32; full six-mode ledger; blind-fit seal and interruption rules; nuPlan-only registration), confirm the plan's text says exactly what the ruling record says, attributes it to the right record and line, and does not present a reviewer's supplement as the lead's ruling.
3. **Completeness, from the frozen texts outward.** Take the frozen held-out registration clause by clause (sections 2–7 and every item of section 11), the policy-stage registration P2–P8, and the noise-control registration with its addenda. For each registered arm, reference, endpoint, contrast, band, table, count and failure branch: is there a row in the plan? List every one without a row.
4. **No WOMD residue, no choice left for later.** List any sentence in the plan that still depends on a WOMD decision, and any quantity whose value, support, grid, threshold, tie rule, level or wording could still be chosen after a Wayformer label exists and is not in the plan's Open list.
5. **The remaining Open items.** (a) Positive-L terciles: do the frozen texts or the bound AutoBot code determine the quantile algorithm that produced 26 / 52 (`REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:164,320`)? Cite what decides it, or say nothing does. (b) The six sentences of the signing table: is each frozen original quoted verbatim, is each proposed sentence true of Wayformer under the rulings, and is any other frozen English sentence unprintable for Wayformer but missing from the table? (c) The O17 history column and the attribution of the nuPlan noise predictions: state the two sides with `file:line`.

## Deliver

Write `D:\Codex\2026-10-23\task-5\cl452_final_reviews\REVIEW_WAYFORMER_PLAN_NUPLAN_v0_5.md`, in English: verdict in three lines (freeze / freeze after listed fixes / do not freeze); the resolution table; findings numbered, MUST or SHOULD, with replacement text; what you did not check. Reply with the SHA-256 and the MUST list only. No style commentary; no safeguards beyond the frozen texts; no new analyses.
