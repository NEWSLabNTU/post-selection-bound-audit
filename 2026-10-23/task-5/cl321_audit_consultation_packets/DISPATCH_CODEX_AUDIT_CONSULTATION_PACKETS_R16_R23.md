# Dispatch: audit of consultation packets, rounds 16–23 (Codex, fresh session)

Open a fresh Codex session (not one that wrote, reviewed or answered any of these rounds). Paste only the text below the line.

---

You are asked to audit whether eight past consultation packets gave their respondents the facts they needed, and whether any decision still in force rests on an answer that a missing or wrong fact could have changed. You write one report. You do not run any study code, connect to any server, rewrite any document or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Background (from the project lead and the reviewer)

The reviewer writes self-contained packets, sends them to two outside models (a fresh Codex session and Claude Fable 5.2 via the API), and turns their answers into decisions, which the project lead then rules on. The project lead has found that packets repeatedly left out relevant facts. Confirmed cases: the round-17 packet stated no interval level, so the two answers wrote reading thresholds for different levels (one for 95%, one unstated) and the thresholds were later attached to 98.75%; the round-23 packet listed the per-seed noise-control quantities among "descriptive quantities" without stating that they carry frozen readings written at 98.75%. Your job is to find every such gap in rounds 16–23 and its consequence.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check the SHA-256 of every file listed below before using it; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder that is needed to establish what was known when a packet was written: specifications, registrations and drafts, rulings, reviewer handling records, reviews, reports and summaries of aggregate results. Do not open per-window or per-scene result files (`PER_WINDOW*`, scored tables, ledgers, `results\` folders beyond `SUMMARY*` aggregates). Never read, list or search for WOMD evaluation labels.
- You may run read-only `git log`, `git show --stat` and `git show <commit>:<path>` in `cl141_timestamp_repo\repo\` to establish when a document existed. Use file contents and those commit times for chronology; say when the order cannot be established.
- Use only facts that existed **before the packet was sent**. A fact that arose later is not a gap.
- Do not judge whether the decisions were scientifically right. Judge only whether the packet was complete and consistent, and what a gap could have changed.

## Inputs

Packets and answers (round: packet; answers):

- 16: `cl267_external_view_round16\PACKET_ROUND16_v1.md` `2a162ab29faa3a38adb08e29c61ce8392ca754d8e1880733dc41b85ab84c7882`; Codex `response_codex\RESPONSE_ROUND16.md` `447593e55a00af7e5c7b82af8857eb76cec328f7098af7e949b759d847c3263b` (Codex only)
- 17: `cl276_external_view_round17\PACKET_ROUND17_v1.md` `96c4e7618a89af820404eda93c977e6a2d57cc88803c7eee7c7ad86843d96531`; Codex `9f8ea4095f466acbaae44a60de37458e10ce6ba5a1921700a49c67086eb25dda`; Fable `c2312aace920c62fc579f2b621a2cf028a9203c319920c26bad8bc047a629516`
- 18: `cl287_external_view_round18\PACKET_ROUND18_v1.md` `aadb2cf855bfeecfe341b4208741030bb96f95fa1b683064bbb32512c8ec9b62`; Codex `cd7baac829974b7ce192283a33da2d21207b86f5373008e595b214eede006ec2`; Fable `bcae5dd245af2bb184dbabe9d8f6588a02d0ade5a79953f17ff13a179cccfdeb`
- 19: `cl289_external_view_round19\PACKET_ROUND19_v1.md` `ce01507135497c899c361e98bc5d6174094f3d5d2d3ba9192cd1e231f05a641d`; Codex `5a29efc529efda122bfad439bea4fea229476bc29ae317b670f57aab66da7439`; Fable `470419760582c3946c0ab04fa40e45e52c04b9f484ce59dff417bae48604786f`
- 20: `cl291_external_view_round20\PACKET_ROUND20_v1.md` `807678f737aaef5572baf74a5486d93f9f33e13219fe6792d07d3a3e1e7873fa`; Codex `b7c25bea8999e848fe06b584d7d053960c12b17ab8b36597df2f84aaaf6b6e65`; Fable `22c64739a02a0235a66125a69975ce84ba794250bc7e6f391c384ee88c004e9f`
- 21: `cl297_external_view_round21\PACKET_ROUND21_v1.md` `96ca4e48e80b07da2994022819e28002cfd45cd71ed3bd0fde33c9aac4082a73`; Codex `29ddbad8095d063fe124b9603bc812ea4caa9b032fd43b1a6bca66cced88cc20`; Fable `4567ca5dc09f8b12c680bd9957d562b1866f5a561850c04dbea3eddaf8de61ea`
- 22: `cl310_external_view_round22\PACKET_ROUND22_v1.md` `c5e07d9ea84e61587feeee0c3e56d4dbc140f898d419cfcb11e99b26bad04ee6`; Codex `e1f646944c5dcb3c17f1502f3f895c7d64948975f56aaffda361e7096309fa66`; Fable `59788f80013465336f122042af67293c50378b3f28cbee79cf53f0874407cab6`
- 23: `cl313_external_view_round23\PACKET_ROUND23_v1.md` `ae02ccadd9569e18e2605df83aecf32032783010e8a7111b5695cbe7d2e086df`; Codex `579ac66bf0d1e05b9a5b3f7f8b705a2e6e7b5afc4ae3ff1147dcf91838a05cd5`; Fable `cf660f6899bf3d27c2a0ca4ff35568692376907a11511d73913cf1b39f92f845`

Answers sit in each round's `response_codex\` and `response_fable52\` folders as `RESPONSE_ROUND<n>.md`.

Records of the decisions taken (start here; follow their references as needed):

- `cl265_womd_addendum04\RULINGS_2026-11-18_1146_addendum04_four_items.md` `bf878fd729ea6db44870651794b1a09424b8e6d435513336b8758f98716c030b`
- `cl265_womd_addendum04\RULINGS_2026-11-18_1202_baseline_and_sealing.md` `f5a694b7571b7ee65d9305d9cdb683678bc4df2c8f5ca90ea97a5513a7cc012a`
- `cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4`
- `cl265_womd_addendum04\RULINGS_2026-11-18_2250_three_confirmations.md` `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9`
- `cl265_womd_addendum04\RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md` `88b08b5cd32950f1da8de50495970d9717120a16535deac4f458e2182d444154`
- `cl275_noise_controls_v0_2\RULINGS_2026-11-18_1242_1322_noise_controls.md` `5c8b442109ad2b95ec5ff6f149c97fded205f0cb05341ca9361fde8c57e4586e`
- `cl275_noise_controls_v0_2\RULINGS_2026-11-18_1352_noise_controls_freeze.md` `ba056f159026da94737a0bce85900331a753254c6197ce8722855e5b54a00c42`
- `cl275_noise_controls_v0_2\RULINGS_2026-11-18_1538_addendum01_freeze.md` `71fca5d8c73abd0fd294f02a2149095404532b1685440049229b719dd6d9c45b`
- `cl311_rulings_after_cl309_and_round22\RULINGS_BY_REVIEWER_2026-11-19.md` `5cf94975594e4d143c49ae6fe4e652b5f745ac37a8de6358f837d04d62e13903`
- `cl315_rulings_after_round23\RULINGS_BY_REVIEWER_2026-11-19_round23.md` `7e0dc0ea7440e8784ad334fad4fa1ba70ade69a1c3cc354d92041592a3f974cf`
- `cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` `57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468` (the confirmed cases and the reviewer's own account)
- The documents that carry the decisions: `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79` and its drafts and amendments in the same folder; `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`; `cl290_own_swap_override\DESIGN_CL290_v0_1.md` `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`; the WOMD addendum drafts in `cl265_womd_addendum04\` and `cl236_followup_registration_drafts\`, the current one being `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`; the frozen WOMD registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`.

Out of scope: rounds 11–15 (their decisions concerned development-set analyses that are closed) and round 24 (its gaps are already listed in `cl319_rulings_round24_cl307_v0_2\RULINGS_BY_REVIEWER_round24_and_cl307_v0_2.md`).

## What to do, per round

1. **Questions and decisions.** List each question the packet asked and each decision that was taken from its answers, with the record (`file:line`). Mark each decision as still in force, superseded (by what) or concerning a closed analysis.
2. **Gaps.** List every fact that existed before the packet was sent, that bears on a question asked, and that the packet omitted, misstated, or stated inconsistently with another part of the packet or with the then-current documents. For each: the fact, its source (`file:line`) and why it existed at the time, and the packet passage (or its absence).
3. **Consequence.** For each gap, using each answer's own reasoning and its stated "fact that would most change my answer" (or equivalent): could the gap plausibly have changed that answer's choice? Answer "yes", "possibly" or "no", with a one-line reason.
4. **Recommendation** for each decision still in force that has at least one "yes" or "possibly": re-ask (state the question and the facts the new packet must contain), disclose in the registration text, or no action (with reason).

Also check across rounds: a premise stated in one round's packet that a later round's packet contradicted or silently dropped.

## Output

Write `D:\Codex\2026-10-23\task-5\cl321_audit_consultation_packets\AUDIT_PACKETS_R16_R23.md` and print it in your reply with its SHA-256. Structure: one section per round (questions and decisions; numbered gaps with severity; consequence; recommendation); then a cross-round section; then a table of every decision still in force with its verdict (no gap / gap without consequence / re-ask / disclose); then what you could not establish. Severity: MUST (a decision still in force plausibly rests on an answer the gap could have changed), SHOULD (a relevant fact was missing but could not have changed a choice, or the decision is closed), NOTE. End with one line: the count of MUST findings. No praise, no summary of the project, no proposals for new experiments.
