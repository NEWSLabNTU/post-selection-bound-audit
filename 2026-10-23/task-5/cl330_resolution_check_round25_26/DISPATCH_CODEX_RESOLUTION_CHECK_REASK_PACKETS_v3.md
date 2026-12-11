# Dispatch: resolution check of the round-25 and round-26 packets v3 (Codex, the session that wrote the pre-check)

Paste only the text below the line into the Codex session that wrote `PRECHECK_REASK_PACKETS_v2.md`. If that session is no longer available, use a fresh Codex session that has not drafted, reviewed, audited, verified or answered any consultation round of this project, and say so at the top of the report.

---

The drafter has revised both packets to v3 in response to your pre-check. Check whether each of your findings is resolved, and whether the revision introduced new errors or inconsistencies. This is not a fresh pre-check. You write one report only. You do not edit the packets, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

Your original rules still apply:
- Read any document in the project folder that a packet cites or that its source manifest lists, and any other document needed to check a statement.
- Do not open per-window or per-scene result files.
- Never read, list or search for WOMD evaluation labels.
- Read-only `git log` and `git show` in `cl141_timestamp_repo\repo\` are allowed.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

**Under check**, in `cl324_draft_reask_packets\`:
- `PACKET_ROUND25_v3.md` — `a5075d8deeb3ce2e711dfec315c1c863e4e0d3d34345ba9c5910d48f9af0105e`
- `PACKET_ROUND26_v3.md` — `9bd1052af59722210dc2e5796f8dce05d5fc17f3bbee53dc6b51df2c18700cdf`

**Drafter's supporting files** (to check, not to trust):
- `CHANGES_ROUND25_v2_to_v3.md` — `2ce8a047d87f5f758cb65fda99f524d766c97c88888c63aaac2510c16ad870fa`
- `CHANGES_ROUND26_v2_to_v3.md` — `c386ae198f179062b2dd89926cca7d7e3ac1b336b762476f1906766ba7a4b513`
- `CONSISTENCY_CHECK_ROUND25_v3.md` — `99056f5933f5564f9c24e2768bcacb7224fcf194ab08747c5f6bdefe6bb91695`
- `CONSISTENCY_CHECK_ROUND26_v3.md` — `4e1bb639fd73754342d2c1e698b218de4fafa4d9483d8f78177da9c3c479271e`
- `DEPENDENCY_LIST_ROUND25_v3.md` — `acdcb9e46b005e1ce0a7934863b35948f4c2ce152ab43ee6998248cee1c12a3c`
- `DEPENDENCY_LIST_ROUND26_v3.md` — `79494177f2f40fcbee2c5b22c778401885851ee3e14aad4e88b026863b844b45`
- `SOURCES_ROUND25_v3.txt` — `521f22f77422e9b0906e09aac504c673a16cee88d2d54eef47e62f2e120bf3b8`
- `SOURCES_ROUND26_v3.txt` — `c854e6e6ba31b0e52ae428836433c82851d3d8ec19e3f0a47c741204e711307c`
- `NOTES_ROUND25_v3.md` — `3f1744b2433b8c1c303bec752710c3d98648b365b728b8077619bde3fbb65656`
- `NOTES_ROUND26_v3.md` — `95c34898c43a4a03a6ab569a1f933e65e5b01998fc20d6f3cd5f2b04b84e5d3c`

**The v2 packets** (to compare against):
- `PACKET_ROUND25_v2.md` — `99ce2e49dd071a04afd3d11a14454e62ed5660da056c45e2a06eb65f5358e286`
- `PACKET_ROUND26_v2.md` — `52208f54fffaec3a2167bf9354b58b79e52c5377aac02a8c6feaf8aa51d614b6`

**Your pre-check and the reviewer's gate records:**
- `cl327_precheck_round25_26\PRECHECK_REASK_PACKETS_v2.md` — `0f97dda60ee40711cd302b34ef7d49cf6b7f4b4d55d48d45338445a3f90bdcb0`
- `cl328_gate_after_precheck\GATE_RECORD_AFTER_PRECHECK.md` — `3eb347a71c0052a3cb5f2bda07d3ea5fb835440b98c1c7e1e2f3afc106f80567`
- `cl327_precheck_round25_26\GATE_RECORD_ROUND25_26_v2.md` — `64821396ddc2a496dade562ffe0c2f3294914fddcc7d7f3464dcea23cc5a2911`
- `cl328_gate_after_precheck\DISPATCH_CODEX_REVISE_REASK_PACKETS_v3.md` — `978918e1da5eb4918684d21fdb80158f89d39f574fd749d28eda7fe790a742f7`

**Project status that changed after your pre-check** (for check 6 only):
- `cl286_noise_controls_execution\REPORT_CL286.md` — `03d284d229eca81f51b177cbdadc611f7328f945903cc019f91694d20ecb99e1`. The nuPlan noise-control run finished its label-free stage and stopped before any truth read.
- `cl286_noise_controls_execution\CODE_FREEZE_CL286.md` — `c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f`
- `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1.md` — `4e2547800305274843fef7cf4d92b3a5c4c4bd4c2122493b254074d3d8e28fd9`. The WOMD noise-control run stopped mid-gate; nothing was sealed.
- `cl329_cl308_stop_and_cl286b\RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md` — `5634f7cf50ac1bbe7cfdca1302683a529bd826f7fb4e9dad61bbd316d01aaf89`

No truth has been read for any of these runs. No noise-control value exists on either dataset.

## What to check

1. **Each finding.** Classify each of your findings 25.1–25.9 and 26.1–26.10 as resolved, partly resolved, not resolved, or not applied. Give the v3 line and the evidence (`file:line`).
   - For "not applied", or applied with different wording: open the original the drafter cites and say whether the original supports the drafter.
   - Where you now think your own finding was wrong, say so and why.
2. **The reviewer's two qualifications** (gate record after the pre-check):
   - 25.4: the packet states what the earlier premises were and what the facts actually are, without evaluating the earlier proposals.
   - 26.8: the packet states that Choice 4 refers to the originally C-eval-fitted N6, M1 and M2 even if a respondent would refit N6.
3. **Anonymity.** Neither packet may name a model family or model behind any earlier proposal, forecast or answer, or give any key that links the forecast columns to Proposals 1 and 2. This includes indirect leaks: file names or paths quoted in the packet (for example a file name containing a model or vendor name), dates or round numbers that identify a respondent, and wording copied from a known answer.
4. **New errors.** Check every sentence that changed or was added between v2 and v3 against its original: numbers, rules, definitions, quotations, dates and times. Confirm, by comparing v2 and v3, that nothing else changed. List any unlisted change.
5. **Consistency.** Check that no number, rule or term is now stated two ways within a packet or across the two packets. Include the notation collisions of NOTE 26.10. The same respondent will read both packets, one after the other.
6. **Current status.** Every statement about what has or has not been run, read, sealed or scored must be true as of the four status documents above. Report any status statement that is now stale, and give the smallest wording that fixes it. Do not add results: none exist.
7. **Answerability.**
   - The questions must be unchanged from v2.
   - The word limits (900 and 1,200) must still allow a complete answer given the added material. The drafter did not raise them.
8. **Relocated source (25.7).** The drafter cites the Stage A report at its archived path `cl286_noise_controls_execution\stageA\REPORT_CL286_stageA.md`. Confirm that its SHA-256 equals the one in the v2 manifest.

If you see a MUST-level problem outside the changed text, report it, and mark it as outside the scope of the changes. Do not otherwise repeat the full pre-check.

## Output

Write `D:\Codex\2026-10-23\task-5\cl330_resolution_check_round25_26\RESOLUTION_CHECK_REASK_PACKETS_v3.md`, then print it in your reply with its SHA-256.

The report contains, in this order:
1. One table per packet, with one row per pre-check finding: finding, status, v3 line, evidence.
2. New findings, numbered per packet, each with:
   - severity: MUST (a respondent could answer differently because of it, or a statement is wrong), SHOULD or NOTE;
   - the packet line;
   - the evidence (`file:line`);
   - the smallest wording change that fixes it.
3. What you did not check.
4. One closing line per packet: "No MUST finding" or the count.

No praise, no summary of the project, no proposals for new experiments.
