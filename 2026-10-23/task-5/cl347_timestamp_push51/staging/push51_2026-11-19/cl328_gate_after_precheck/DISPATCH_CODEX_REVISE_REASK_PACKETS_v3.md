# Dispatch: revise the round-25 and round-26 packets to v3 (Codex, the session that drafted v1 and v2)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND25_v2.md` and `PACKET_ROUND26_v2.md`.

---

Revise both packets to v3. You write documents only: you do not run study code, connect to any server, edit any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your original dispatch still apply (every fact from an original you opened; neutrality; no WOMD result).

## Inputs (check each SHA-256 first; stop if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- An independent completeness pre-check of your v2: `cl327_precheck_round25_26\PRECHECK_REASK_PACKETS_v2.md` — `0f97dda60ee40711cd302b34ef7d49cf6b7f4b4d55d48d45338445a3f90bdcb0`
- The reviewer's gate record after the pre-check: `cl328_gate_after_precheck\GATE_RECORD_AFTER_PRECHECK.md` — `3eb347a71c0052a3cb5f2bda07d3ea5fb835440b98c1c7e1e2f3afc106f80567`
- The reviewer's gate record on v2: `cl327_precheck_round25_26\GATE_RECORD_ROUND25_26_v2.md` — `64821396ddc2a496dade562ffe0c2f3294914fddcc7d7f3464dcea23cc5a2911`
- Your own v2 files.

## What to change

1. Address every finding of the pre-check: all MUST and SHOULD findings and NOTE 26.10. For each, first open the original it cites and confirm it. Where the pre-check is right, make the change, using its wording or an equivalent that the original supports. Where the original contradicts the pre-check, follow the original, leave the packet as the original requires, and explain in the change log.
2. Follow the two qualifications in the reviewer's gate record after the pre-check (25.4: state what the earlier premises were and what they actually are, without evaluating the earlier proposals; 26.8: state that Choice 4 refers to the originally C-eval-fitted N6, M1 and M2 even if a respondent refits N6).
3. Keep the forecast table's per-seed and three-seed-mean columns without naming any model family, and give no key linking them to Proposals 1 and 2.
4. Re-run your consistency check on every changed or added sentence, and check that no number or rule is now stated two ways within or across the packets.
5. Change nothing else. Keep the questions; you may raise each word limit by up to 150 words if the added material requires it, and say so in the notes.

## Output

In `D:\Codex\2026-10-23\task-5\cl324_draft_reask_packets\` (do not modify or delete the v1 or v2 files), for each round n ∈ {25, 26}:

- `PACKET_ROUND<n>_v3.md`
- `DEPENDENCY_LIST_ROUND<n>_v3.md`
- `SOURCES_ROUND<n>_v3.txt`
- `CONSISTENCY_CHECK_ROUND<n>_v3.md`
- `CHANGES_ROUND<n>_v2_to_v3.md`: one row per pre-check finding (applied, applied with different wording, or not applied because the original contradicts it), with the v3 line and the original you opened
- `NOTES_ROUND<n>_v3.md`

Reply with the twelve paths and their SHA-256. Do not send or dispatch anything.
