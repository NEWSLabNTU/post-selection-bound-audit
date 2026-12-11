# Dispatch: resolution check of round-27 packet v4 (Codex, the round-27 pre-check session)

Paste only the text below the line into the Codex session that wrote `PRECHECK_ROUND27_v1.md` and `RESOLUTION_CHECK_ROUND27_v2.md`.

---

The drafter has added three groups of facts to the round-27 packet (v3 → v4). The reviewer found that v3 omitted them, although question 1 depends on them. Check the additions. You write one report. Do not edit any file, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. Your earlier rules still apply.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

In `cl338_draft_packet_round27\`:
- `PACKET_ROUND27_v4.md` — `9022640097e2ebb1e580eef1ca77b32843aab6a50507ac3f1159be9d372c31e1`
- `PACKET_ROUND27_v3.md` — `cd7a3c10b9e8ba62358ff4890b654e8ba8284d2aed4a45c58304e388fe7cbe51`
- `CHANGES_ROUND27_v3_to_v4.md` — `3828c5861e0c98ac0d2791904805e4cb8fcc10c32ee42bbdae6df4f4f1fd9296`
- `CONSISTENCY_CHECK_ROUND27_v4_ADDITIONS.md` — `86217bb64632db81a61094d4f1c6ff1bd6408866c15526f5a73d3aaebbbc05a0`

Also:
- the request for these additions: `cl349_gate_round27_v3\DISPATCH_CODEX_REVISE_ROUND27_v4.md` — `8a2a33c6022998628a4d494c6915f9af26a9d4e812500c0f08abb92c6b061164`, and its gate record `cl349_gate_round27_v3\GATE_RECORD_ROUND27_v3.md` — `df8ee8963a875517f85da0c7fdb1f5790fbdaf9ac0ae7a98e94213e08b522213`
- the reviewer's check of v4: `cl361_gate_round27_v4\GATE_RECORD_ROUND27_v4.md` — `6591b9d1ad12d254fef5857f93a0053b667136ef82d2d0919f84f640f3d7b1b7`
- your earlier reports: `cl340_precheck_round27\PRECHECK_ROUND27_v1.md` — `929844b9a275003466d403dfaf6a3672c552e138fb4580fbaad6cbc18724192c`, and `cl346_resolution_check_round27\RESOLUTION_CHECK_ROUND27_v2.md` — `e11bf572d5d24dbd169dd44b10cd8f53592361c40650ac9d852d14752902c2b5`

## What to check

1. **Accuracy.** Check every number and definition in the added sentences against the original (`file:line`), not against the drafter's consistency file. In particular:
   - the meaning of the A.7 infinite thresholds;
   - the baseline and weighting of the acted-window increments and win rates;
   - the stratum weighting;
   - the speed variable and its unit.
2. **Completeness for question 1.** With these additions, can a respondent specify how a difficulty reference would match action counts or rates, for G_direct and for N6 and S? Is any fact still missing that the answer depends on?
3. **Neutrality.** Does any added sentence, or its placement, favour an option? In particular, does the N6 win rate or the L-bin table read as an argument rather than a fact?
4. **No other change.** Confirm that v3 and v4 differ only in the three additions.
5. **Answerability.** Does the 1,100-word limit still fit?

## Output

Write `D:\Codex\2026-10-23\task-5\cl361_gate_round27_v4\RESOLUTION_CHECK_ROUND27_v4.md`, then print it in your reply with its SHA-256. Give numbered findings with severity (MUST, SHOULD, NOTE), packet line, evidence (`file:line`) and the smallest fix. End with one line: "No MUST finding" or the count. No praise, no summary.
