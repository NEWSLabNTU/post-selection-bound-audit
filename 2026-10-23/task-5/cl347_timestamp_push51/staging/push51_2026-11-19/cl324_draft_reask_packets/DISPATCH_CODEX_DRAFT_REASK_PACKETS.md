# Dispatch: draft the re-ask consultation packets, rounds 25 and 26 (Codex, fresh session)

Open a fresh Codex session: not one that wrote, reviewed, answered or audited any earlier consultation round, and not the session verifying the audit. Paste only the text below the line.

---

You are asked to draft two self-contained consultation packets. Each will later be sent, unchanged, to two outside respondents (a fresh Codex session and Claude Fable 5.2 through the API) who have seen nothing of this project. You write documents only: you do not run study code, connect to any server, edit any existing document, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Why you are drafting

An audit found that earlier packets repeatedly omitted facts the respondents needed, so that some decisions in force may rest on answers that a missing fact could have changed. The project lead has ruled that every re-ask the audit recommends is re-asked in full, and that the packets are drafted by an independent Codex session rather than by the reviewer who wrote the earlier ones. The reviewer will gatekeep your drafts against the requirements below before anything is sent. A completeness standard applies: for everything asked, the packet must supply the full background and premises, so that no respondent chooses blind.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 listed below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder: packets, answers, specifications, registrations and drafts, rulings, handling records, reviews, reports and aggregate summaries. Do not open per-window or per-scene result files (`PER_WINDOW*`, scored tables, ledgers, `results\` folders beyond `SUMMARY*` aggregates). Never read, list or search for WOMD evaluation labels. You may run read-only `git log` and `git show` in `cl141_timestamp_repo\repo\`.
- **Every fact must come from an original you opened.** Do not take a fact from the audit, a handling record or an earlier packet without opening its source. Earlier packets are known to contain errors.
- **Neutrality.** A packet states facts and asks for choices. It states no preference or prediction of the authors, and no preference of yours. It does not report what earlier respondents chose or argued on the question now being asked. It may state the origin of a rule in force, including who proposed it and under what premises, where that origin is itself a fact a respondent needs; record each such inclusion and its reason in the dependency list. The current rule in force and the current draft text are stated as facts and labelled as not yet decided.
- No WOMD evaluation label has been read. No packet may contain any WOMD result. nuPlan development results may be stated where relevant, with their population, aggregation and band method.

## Inputs

- The audit: `cl321_audit_consultation_packets\AUDIT_PACKETS_R16_R23.md` — `465e9ca0c6248a2dfff3e0779effb287ac738205e013810ee59a5855aa037b2b`. Its findings 16.1, 17.1, 21.2, 21.3 and 23.3 and their "Re-ask" paragraphs define what must be re-asked; its other findings in the same rounds list facts that were missing. Treat every audit statement as a pointer to check, not as a fact.
- The audit dispatch, which lists every earlier packet and answer with SHA-256: `cl321_audit_consultation_packets\DISPATCH_CODEX_AUDIT_CONSULTATION_PACKETS_R16_R23.md` — `e1bf6040c123c16bb90c51ec68f2f3a76e0a3c556b11f3297f9e3ce74f21db9d`
- The packet procedure adopted after the gaps were found (section "规程"): `cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` — `57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468`
- The gaps of the latest packet (round 24), as an example of what was still missed: `cl319_rulings_round24_cl307_v0_2\RULINGS_BY_REVIEWER_round24_and_cl307_v0_2.md` — `cf13bde98ca8d1833ed4f5cf3951036c0f3174cc68933ec426cdbd1f8f083d68` (section 一, last table)
- Documents that carry the rules in question (open others as needed):
  - frozen noise-controls registration `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`; its addenda `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` — `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`; its drafts, amendments and rulings in the same folder and in `cl236_followup_registration_drafts\`
  - current WOMD addendum draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` — `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`, its earlier drafts and the rulings in that folder
  - frozen WOMD registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313` and its addenda
  - frozen nuPlan Stage 2 amendment `cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` — `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`; held-out split facts `cl234_prereg_drafts_before_cl231_results\EXPOSURE_TEST_DESIGN_v0_1_DRAFT.md` — `f4a3908fa4690dc9e52209519b877e5ab683015a444878654d21be92e9c1054b` and later versions in `cl236_followup_registration_drafts\`; round-2 draft `cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md` — `5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf`
  - the CL253, CL254, CL259 and CL290 specifications, designs and reports, for nuPlan development results and arm definitions

## What to draft

**Round 25 — first priority; deliver it before starting round 26.** The noise-control reading rules (frozen for nuPlan; applied on WOMD through the addendum). Ask whether the paper sentences and the exact thresholds of the frozen readings for N1, N1b and N2 are supported at the nominal 98.75% level with which they were frozen, and, if not, what thresholds or level should replace them; separately for nuPlan (city-stratified day-level resampling) and for WOMD (scenario resampling on 20,000 shared rows), if the answer differs. The nuPlan noise-control labels have not yet been read; a change is still possible through a new addendum before that read. Include at least: the full frozen rules with their order, prerequisites, all-three-seed requirement, undefined-band handling and the 0.01 m / 0.1 m wording; every quantity's definition, denominator, support and paired resampling; how the thresholds arose (the original round-17 question, its premises including the absence of a stated level, what each proposal specified, the original alternatives, how they were merged, the lead's approval and the freeze); the nuPlan and WOMD band methods; the transfer, winner, abstention and rank-correlation definitions that the readings rely on; the scale evidence that existed before round 17 (audit 17.3, 17.4); the forecasts on record and their two scoring targets (audit 17.2); and the decision just taken on WOMD (98.75%, 20,000 rows) as a fact.

**Round 26.** Four questions, which may share background:
1. The baseline of WOMD endpoint W1 (selection minus a correction), with both fit populations, both speed gates as actually written in the drafts at the time, the nested residual fitting, and which gains were measured and which were reconstructed by arithmetic (audit 16.1).
2. The WOMD endpoint hierarchy: whether W4 = N6 − C-eval should be the primary positive endpoint and W2 = S − N6 the key secondary, alongside W1 and W3, given the facts in audit 21.2 and the history of how N6 was designated and when the ordering was adopted.
3. The nuPlan held-out primary and key secondary endpoints and the scope of their readings, given the actual held-out split (vehicle-days, vehicle-ID and date overlap with training and development, unknown eligible count), the frozen Stage 2 nominal-band rules, the earlier challenger/reference and unlock provisions, and the CL290 carry rule and its outcome (audit 21.3, 21.1).
4. The band level for the two descriptive contrasts that have their own three-way sign/zero readings, N6 − M1 and M2 − C-eval, with those readings, the handling of a missing band, the earlier 98.75%, the separation from endpoint states and the scoring rule for the two forecasts on these contrasts (audit 23.3).

Each packet ends with two standing questions: for each choice, the one fact not stated in the packet that would most change the answer; and a list of every fact the respondent needed and did not find.

## Output

In `D:\Codex\2026-10-23\task-5\cl324_draft_reask_packets\` (create it), for each round n ∈ {25, 26}:

- `DEPENDENCY_LIST_ROUND<n>.md` (not sent): for every option asked, the items of the procedure — definition and computation; every rule, threshold and reading that uses it, quoted with `file:line`; the origin of those rules (who proposed, the premises given, who approved, when frozen); current draft text and its history; what independent reviews said; precedents in the same documents; practical consequences and direction of each option; what is known and unknown. Mark each item with the source you opened.
- `PACKET_ROUND<n>_v1.md`: the packet, in English, self-contained, with an answer format (choice, reason in at most five sentences, the change-condition fact, then the missing-facts list; a word limit).
- `SOURCES_ROUND<n>.txt`: every source file used, with path and SHA-256.
- `CONSISTENCY_CHECK_ROUND<n>.md`: every number and every quoted rule in the packet, with its source `file:line`, and whether a later document amended it (and if so, how the packet states that).
- `NOTES_ROUND<n>.md`: choices you made in drafting (grouping, framing of each question, facts excluded and why, inclusions of rule origins under the neutrality rule), and anything you could not establish.

Reply after round 25 with its five paths and SHA-256, then continue to round 26 and reply again with its five paths and SHA-256. Do not send or dispatch anything.

## How the reviewer will gatekeep

The drafts will be checked for: each requested question present and answerable; every procedure item covered in the dependency list; every factual sentence of the packet traceable through the consistency check to an opened source; internal consistency (no number or rule stated two ways); no statement of anyone's preference on the question asked; respondents told the current status without being told it is settled. A further fresh Codex session may be asked to check completeness before the packets are sent.
