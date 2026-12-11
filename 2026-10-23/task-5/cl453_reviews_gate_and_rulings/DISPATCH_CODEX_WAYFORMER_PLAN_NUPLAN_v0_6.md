# Dispatch: revise the Wayformer nuPlan replication plan to v0.6 (to the Codex session that wrote `WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_5_DRAFT.md`)

Written 2026-11-21 11:59 (UTC+08:00) by the reviewer. Do not use the workflow skill, sub-agents or multi-agent orchestration. Same rules as before: offline, no server, no label or result, write only the files named below.

## Inputs (check each SHA-256 first; stop if one differs)

- `cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_5_DRAFT.md` — `39610b223b82a2262b5e6d1ea36bdf03a2ad8abc8e0da70a0b14d325c44a4556`
- Pre-freeze review: `cl452_final_reviews\REVIEW_WAYFORMER_PLAN_NUPLAN_v0_5.md` — `817a9a9d0e8b149aca770e13e584ef54510956ea9800459ff4a8cf6bfa6bfa2e`
- Ruling record: `cl453_reviews_gate_and_rulings\RULINGS_2026-11-21_1157_wayformer_sentences_L_O17_forecasts.md` — `faf9d8d6d2ef460a5ffb394109db8173b7ac9a7bfb2fa652af8c95857d5c4171`

## Changes

1. **Apply M1–M8 of the review**, with its replacement text or an equivalent that binds the same rule, and every "Not resolved" row of its resolution table (findings 6, 7, 9, 12, 18). Open each cited frozen line as you apply it. If you find a finding wrong against the sources, do not apply it; list it in the change log with both `file:line` citations. The reviewer of this dispatch verified only: that the six frozen originals are verbatim; that P7.6 (`POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:185`) defines the concentration rule the review proposes to reuse; and the ruling attributions.
2. **Rulings of 2026-11-21 11:57** (cite the record and the quoted sentence):
   - The six sentences of the signing table are signed. Mark them signed, with the date.
   - The nuPlan noise forecasts belong to AutoBot only. Write the review's sentence: "These are the originally attributed AutoBot forecasts. For Wayformer they are historical benchmarks only." Remove every statement that their status for Wayformer is pending. No Wayformer hit tally is computed.
   - Positive-L terciles: window-equal Hyndman–Fan type 7 at p = 1/3 and 2/3 on positive L of Wayformer's replaceable development windows, unrounded, equality in the lower tier, as in the review's replacement for line 358; plus the label-free reproduction check stated in the record (the same code on AutoBot's positive-L counts must give 26 and 52 and tiers 837 / 818 / 800; otherwise stop and report). Record it as done by the reviewer under the lead's authorisation, as the record does. Close Open 3.
   - O17: the original development-history column is kept only as AutoBot's registered benchmark, attributed; the Wayformer entry reads "no corresponding development-history value".
3. **The additional English of M8** (the five noise-disclosure cells at NC3:85, 91, 97, 103, 109 and any other frozen English the review lists as unprintable): add them to the signing table as *proposed, not yet signed*, each with the frozen original verbatim. Rewrite the NC3:85 and NC3:91 cells consistently with the forecast ruling (no "explicitly signed Wayformer forecast" remains possible in this plan).
4. **Held-out N6 gain concentration (M2).** Write the review's proposed definition (reuse of P7.6 applied to the N6-versus-C-med gain, per system and for the three-system mean, q = 0.01, 0.05, 0.10; positive-day count over eligible days) as *proposed, awaiting the lead's confirmation*, in the Open list. First check whether `HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md:36` or `EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md:226` already fixes any part of it; cite what they fix and keep open only the remainder.
5. **Open list (M1).** It must contain exactly what still awaits the lead: the seed identities 20261006 / 20261007 / 20261008; the non-numerical-repair rule of the blind fit; the concentration definition of item 4; the unsigned English of item 3; training host, batch size, precision and run settings (after the pilot, before training). Nothing already ruled may appear there, and nothing awaiting a signature may be missing from it. Where the plan uses a reviewer's supplement operationally (the 7b interpretation, noise scope elaboration, H5 coexistence interpretation), attribute it as such.

Change nothing else.

## Deliver

In `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`: `WAYFORMER_REPLICATION_PLAN_NUPLAN_v0_6_DRAFT.md` and `CHANGES_v0_5_TO_v0_6.md` (one row per review item M1–M8, per unresolved finding, per ruling: v0.5 line, v0.6 line, what changed; a row for anything not applied with the reason; a closing statement, with the command used, that a full-text comparison shows no other difference). Reply with the two SHA-256 values, the Open list, and the unsigned rows of the signing table.
