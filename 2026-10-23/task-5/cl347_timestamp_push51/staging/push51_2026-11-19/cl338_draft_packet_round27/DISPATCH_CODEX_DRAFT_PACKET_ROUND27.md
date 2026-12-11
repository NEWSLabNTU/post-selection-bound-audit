# Dispatch: draft consultation packet round 27 (Codex, the session that drafted rounds 25 and 26)

Paste only the text below the line into the Codex session that drafted `PACKET_ROUND25_v1`–`v5` and `PACKET_ROUND26_v1`–`v4`. If that session is unavailable, open a fresh session that has not answered, reviewed, audited or verified any consultation round of this project.

---

You are asked to draft one more self-contained consultation packet. It will later be sent, unchanged, to two outside respondents who have seen nothing of this project: a fresh Codex session, and Claude Fable 5.2 through the API. You write documents only: you do not run study code, connect to any server, edit any existing document, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

The rules, completeness standard and neutrality rule of your round-25/26 drafting dispatch apply unchanged:

`cl324_draft_reask_packets\DISPATCH_CODEX_DRAFT_REASK_PACKETS.md` — `8a923164aa1b00f5ae8b1b689d2ef8d7ddf9d84d58a03af8592431c8a607f7d0`

In particular:
- every fact must come from an original you opened;
- no WOMD result;
- no preference of the authors or of you on the questions asked;
- earlier respondents' choices on these questions are not reported;
- current status is stated as status and labelled as not yet decided.

The lessons of the round-25/26 checks also apply:
- avoid wording distinctive of any earlier answer;
- avoid round numbers that identify a single respondent;
- write every status statement with its cutoff time and its reason, for example why a run stopped.

## The two questions

The lead has asked for outside views on two planned nuPlan development items that were agreed before the first-round policy result and have not been run.

**1. Policy addendum 05 — conditional analyses and a difficulty-only reference.**

- **What was planned.** Conditional analyses controlling native error (S0 ADE) and N − K, and a "predicted difficulty only" reference policy. These were to be registered as a later addendum, never by changing the frozen policy stage.
- **What has happened since.**
  - The first-round policy stage failed its positive control.
  - The development work moved to the one-forward correction N6 and the selection policy S.
  - On development, N6's net gain is highly concentrated in a small share of windows.
  - The held-out endpoints are now N6 − calibration and S − N6.
- **Ask:** whether this item should be:
  - run on development as drafted;
  - adapted, for example into the held-out report or as a reference arm for N6 and S, specifying how;
  - dropped with disclosure; or
  - handled in some other way.
- **Also ask:** what each option could and could not establish for the paper.

**2. Information upper-bound experiment B (levels L0–L4).**

- **What was planned.** The same learner given progressively more information, up to privileged future information.
- **What has happened since.**
  - The donor-placebo findings (CL240).
  - The closure of swap-forward information (CL253).
  - CL259 and CL290.
  - The lead's 18 November 21:52 ruling that closed new development experiments on the selection / one-forward-correction line.
- **Ask:** whether B should be:
  - run as drafted;
  - reduced, specifying which levels and why;
  - dropped with disclosure; or
  - handled in some other way.
- **Also ask:** what each option could and could not establish.

## Current status to state as fact

On 19 November at 15:46 the lead provisionally adopted:
- for item 1: no separate development run; fold the conditional analyses into the held-out report;
- for item 2: do not run.

Both are pending this consultation. State this as current status, not as the expected answer. Also state, as context, the other two items of the same list, which are being carried out:
- the exposure test;
- the frozen non-ego oracle-layer experiment.

## Sources to open (at least)

- `cl234_prereg_drafts_before_cl231_results\POLICY_ADDENDUM_05_DRAFT_v0_1.md` — `5a819ce91b11107e15048525559ae12adc1e4b32e6012eb3c99346580017a540`
- `cl234_prereg_drafts_before_cl231_results\RULINGS_2026-11-16_2356_four_followups.md` — `4871d7831ed9d45accd79e6418c5ca43150ad940b34a576434d47564559e3e97`
- `cl238_post_policy_rulings_and_B\INFO_UPPER_BOUND_REGISTRATION_v0_1_DRAFT.md` — `a1a03f1128692cf5e8abe555779e5c33eddd967d080d51e25004000dcb602b8e`
- `cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0931_0933_venue_and_AB.md` — `610d12c64a2a8bc136d2ff6da62fcb143b841dd8081453087c8a99d27942c37a`
- `cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md` — `0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff`
- `cl236_followup_registration_drafts\RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md` — `9aaf5a8fc34fb28dee02851b314649e9b58f23a848d5336ea73965a4fb4416cb`
- `cl236_followup_registration_drafts\RULINGS_2026-11-17_0026_four_layers_and_backup.md` — `5cab3cf3aebef0983cd6eb8a64cbb273f836d627b7cb43017dab4c0968a801be`
- `cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` — `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493`
- `cl240_placebo_truth_and_round2\RULINGS_2026-11-17_1037_1040_round2_start.md` — `3c50351bcd94a32392f76edf9bee76a12f9d48a84130b52dfb1b9c120d362533`
- `cl240_placebo_truth_and_round2\FINDINGS_CL240_2026-11-17.md` — `c6721f6f070d9cfbb18d80c3751ad91c3bdef6047f9b64f76abb7c541c687964`
- `cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md` — `5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf`
- `cl253_swap_information_final_and_cg_f1\REPORT_CL253.md` — `45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540`
- `cl290_own_swap_override\part0\REPORT_CL290_PART0.md` — `ab280feb7b33d7e7ea4dc9cd8fcf64e3814ab03b997899ff6f6372746a20cefa`
- `cl290_own_swap_override\part1\REPORT_CL290_PART1.md` — `16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`
- `cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` — `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4`
- `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` — `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`
- `cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` — `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`
- the frozen policy-stage registration and its addenda in `cl156_policy_stage_registration\`, and `cl231_policy_stage_real_run\REPORT_CL231.md`
- the dev-truth access log `cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md`: entry count and how dev-truth reads are governed only; do not copy it

Open others as needed. Check each listed SHA-256 first; stop if one differs.

## Output

In `D:\Codex\2026-10-23\task-5\cl338_draft_packet_round27\`:
- `DEPENDENCY_LIST_ROUND27.md`
- `PACKET_ROUND27_v1.md`, in English. It ends with the two standing questions: for each choice, the one fact absent from the packet that would most change the answer; and every fact needed and not found. Set a word limit.
- `SOURCES_ROUND27.txt`
- `CONSISTENCY_CHECK_ROUND27.md`
- `NOTES_ROUND27.md`

These have the same contents as for rounds 25 and 26. Reply with the five paths and their SHA-256. Do not send or dispatch anything.

The packet then goes through the same steps as rounds 25 and 26: a fresh-session completeness pre-check, the reviewer's gatekeeping, and resolution checks.
