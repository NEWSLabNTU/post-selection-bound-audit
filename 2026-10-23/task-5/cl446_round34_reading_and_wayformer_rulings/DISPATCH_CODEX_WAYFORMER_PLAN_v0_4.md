# Dispatch: revise the Wayformer replication plan to v0.4 (to the Codex session that wrote `WAYFORMER_REPLICATION_PLAN_v0_3_DRAFT.md`)

Written 2026-11-21 00:32 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as the drafting dispatch (`cl442_gate_review_and_wayformer_scope\DISPATCH_CODEX_DRAFT_WAYFORMER_PLAN_v0_3.md`, `51bf9e90ee56770927add1aa8c8d61f35a33e47a64b32416d6f8a123cc5f4ce9`): offline, no server, no label or result, write only the files named below.

## Inputs (check each SHA-256 first; stop if one differs)

- Your v0.3: `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_v0_3_DRAFT.md` — `614021e335de39e7c5efe42b44c8512d3457a8b9ce84be9938fa1b5eb8fa896d`
- Independent review: `cl445_gate_spec_v0_2_survey_wayformer_plan\REVIEW_WAYFORMER_PLAN_v0_3.md` — `fcf3f28a049549d715230854ca63de09d120be9419431634df10d32e922a6887`
- Blind final-fit specification v0.2: `cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md` — `032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252`
- Rulings: `cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md` — `e0eae715be6c04c318774fdafc783b5bcae4b465e93cd7230dc099cb7af25e82`; `cl446_round34_reading_and_wayformer_rulings\RULINGS_2026-11-21_0030_wayformer_seeds_exposure_noise_build.md` — `b065cd2c8d33b14d90b4ad6200c4188e3cc458c683ba2e3ab593df12ec7b3ca7`
- Host survey: `cl441_wayformer_host_survey\REPORT_CL441.md` — `3587145f267fa02ae3c8a5c64d7a5e91e01fe78edfeabfd7e168e841e526b686`

## 1. Split the plan into two documents

The nuPlan part will be frozen first. Produce:

- **`WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_4_DRAFT.md`**: sections 1–3 and 5–7 restricted to nuPlan, with every WOMD clause removed (the review's check 4 lists them: plan lines 225, 227, 234, 238–242, the WOMD portions of 267, 272–274, 281, all of 280, the WOMD parts of 414, 418, 421–423, 447, 449, and the WOMD halves of Open 2, 4, 6–10). In its scope paragraph state: Wayformer replicates on both datasets; nuPlan is signed and run first; the WOMD module is a separate document, not frozen with this one; whether and how it proceeds is not yet ruled, and no rule making it depend on Wayformer's nuPlan result has been approved.
- **`WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md`**: section 4 and the removed WOMD clauses, with findings 13–17 applied, clearly marked as not frozen and pending a separate ruling. Do not decide scale, seed count, prediction attribution or read order.

## 2. Apply the review

Apply all eighteen MUST findings, with the review's replacement text or an equivalent that binds the same rule. The reviewer of this dispatch verified the factual basis of findings 1, 2, 3, 4, 5 and 12 against the cited lines. Findings 6–11 and 13–18 are taken on the review's citations: open every cited line as you apply them. If you find a finding wrong against the sources, do not apply it; list it in the change log with both `file:line` citations.

Replace every reference to the blind-fit specification v0.1 by v0.2 (path and digest above) and re-check each line number you cite into it.

## 3. Write the rulings in

Cite the ruling record and the quoted sentence for each.

1. **Three seeds on nuPlan**: 20261006, 20261007, 20261008, the same identities as AutoBot (the identities are the reviewer's reading, marked as awaiting the lead's confirmation). Close Open 1. Remove the single-system branches the review introduced for the case of one seed (in findings 8, 12 and 16 as far as they concern nuPlan); keep whatever those findings require for three seeds. Non-ego arm, the 403-record comparison and the seed-2-only tables: write them for the registered seeds as the frozen texts define them.
2. **No exposure retraining for Wayformer.** Only the layers that need no training are repeated: the history census and the held-out stratification by exposure. Write an explicit statement that the retraining layer (M_X, M_Y, placebo, T3) is not replicated on Wayformer, by ruling of 2026-11-21 and for lack of time, not because of any result. Mark every row of section 2.3 accordingly (repeated / not replicated), list what cannot be reported as a consequence, and state the consequence for Wayformer's own held-out release: it is not gated by a Wayformer retraining. Apply finding 10 only to the layers that remain.
3. **Noise controls in full on nuPlan**: every registered amplitude of N1, N1b, N2, scheme C, all zero-amplitude checks and positive-amplitude seals; close the nuPlan half of Open 8. Apply finding 11.
4. **Training data built early, on 243.** In section 5 write the three gates of finding 2 and record that the lead's approval of 2026-11-21 00:30 is a ruled timing deviation from the cache-lifecycle clause (cache timing only, sampling unchanged), with the unchanged space limits (Wayformer train+dev H5 ≤ 2.25 TB; `/mnt/disk1` free ≥ 4.00 TB), the fixed-sample gate before full production, and the duplicate batch 0006 input to be resolved against the original build identity before building. The training host is still to be ruled.
5. **Blind final fit**: O2 is settled (process boundary, read permission removed after sealing, digest timestamped, the paper states the seal was not opened). The fallback-count convention is settled as in v0.2. Interruption cases (a) and (d) are settled; (b) and (c) await a ruling after consultation round 34 — keep exactly that sentence, propose nothing.

## 4. What stays Open in the nuPlan document

Open 2 (Δ for Wayformer and the m references), Open 3 (L bands; common support — with finding 18's complete statement of what each alternative can deliver), Open 4 (the literal English sentences: give the complete list of frozen sentences that cannot be printed for Wayformer with three seeds, each with its proposed replacement from finding 12, for the lead to sign sentence by sentence), Open 5 (training host; batch size, precision and the other run settings; the training-order scheme), Open 6 (ledger fields and capacity), and the two remaining items of the blind fit. For each, both sides with `file:line`. Do not choose.

Change nothing else. No new safeguards, no new analyses, no restructuring beyond the split.

## Deliver

In `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`: the two documents above and `CHANGES_v0_3_TO_v0_4.md` (one row per finding and per ruling: v0.3 line, where it went, what changed; a row for every finding not applied, with the reason). Reply with the three SHA-256 values and the remaining Open list of the nuPlan document only.
