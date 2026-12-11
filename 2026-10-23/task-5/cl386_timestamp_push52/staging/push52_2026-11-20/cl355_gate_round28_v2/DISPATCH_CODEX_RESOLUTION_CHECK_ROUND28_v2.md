# Dispatch: resolution check of round-28 packet v2 (Codex, the pre-check session)

Paste only the text below the line into the Codex session that wrote `PRECHECK_ROUND28_v1.md`.

---

The drafter has revised the round-28 packet in response to your pre-check and the reviewer's gate record. Check the revision. You write one report. Do not edit any file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. Your earlier rules still apply. In particular, do not open any file in `cl351_cl286_amendment02\`, and in `cl350_review_cl286_amendment01\` open only the review.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

In `cl352_draft_packet_round28\`:
- `PACKET_ROUND28_v2.md` — `59d215080a912a3dddc76e05c9bd3d44128eecacc9e5c04b2474a42003c497b2`
- `PACKET_ROUND28_v1.md` — `169a4d16ef97fa7676b4df8e5ef33b49ff29450964682b87eca36269864cec07`
- `CHANGES_ROUND28_v1_to_v2.md` — `77999eded2db2666302ebc8fa21ef7a8689321a230e445fd6d192abca4728dce`
- `CONSISTENCY_CHECK_ROUND28_v2.md` — `c5a8b9744d09b60de6e6ec43a494f1403ebd9fda115f8d665d691590baeea511`
- `SOURCES_ROUND28_v2.txt` — `10dfd31ab1f228f4ecc3740dba74a76684466ee7a2bae7432e1f1ef519e41a48`
- `NOTES_ROUND28_v2.md` — `901cd022b04a3911b7e4408813a4f77f403565aee723a4640bd4e8e41deba3be`

Also:
- `cl353_precheck_round28\PRECHECK_ROUND28_v1.md` — `d3f6adea59e8c3db7e5783a5dd0b0c2db8f179da18e7efe445ce11ad0d8abfa7`
- `cl354_gate_round28_v1\GATE_RECORD_ROUND28_v1.md` — `45c9842aa5c08e2815e8f4f2e0fb870d3dd5aec9abf8b4a4a5e120607e7bf323`
- `cl355_gate_round28_v2\GATE_RECORD_ROUND28_v2.md`; its SHA-256 is on the next line.
  `a67d5d2ba18cf6d715ca4c5723b775c322a1f7a142a05283d0742846d358fc24`

## What to check

1. **Resolution.** For each of your ten findings and the gate's added point, is it resolved, partly resolved or unresolved in v2? Quote the v2 line.
2. **Accuracy of new text.** Check every sentence added or changed in v2 against the original (`file:line`) and the code, not against the drafter's consistency check. The reviewer has checked most new lines (see the v2 gate record); check them independently anyway. In particular, check:
   - the band description in line 25 against `stat_inference.py` and the CL168 band call;
   - the claim in line 43 that passing C implies `ts` ≥ 5;
   - the description of the boundary swap in line 41.
3. **No other change.** Confirm that v1 and v2 differ only where the change table says.
4. **Neutrality and answerability.** Does any new text favour a range or an option? Does question 2, which now covers three kinds of reader, still fit with the other answers in 700 words? If not, propose the smallest change.
5. **New problems.** Report anything the revision introduced.

## Output

Write `D:\Codex\2026-10-23\task-5\cl355_gate_round28_v2\RESOLUTION_CHECK_ROUND28_v2.md`, then print it in your reply with its SHA-256. Give numbered findings with severity (MUST, SHOULD, NOTE), packet line, evidence (`file:line`) and the smallest fix. End with one line: "No MUST finding" or the count. No praise, no summary.
