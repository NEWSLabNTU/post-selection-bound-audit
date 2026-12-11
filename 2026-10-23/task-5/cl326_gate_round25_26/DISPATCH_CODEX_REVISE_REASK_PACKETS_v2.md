# Dispatch: revise the round-25 and round-26 packets to v2 (Codex, the session that drafted v1)

Paste only the text below the line into the Codex session that wrote `PACKET_ROUND25_v1.md` and `PACKET_ROUND26_v1.md`.

---

Revise both packets to v2. You write documents only: you do not run study code, connect to any server, edit any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your original dispatch still apply (every fact from an original you opened; neutrality; no WOMD result).

## Inputs (check each SHA-256 first; stop if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The reviewer's gate record on your v1: `cl326_gate_round25_26\GATE_RECORD_ROUND25_26_v1.md` — `79de518f9bade12468a6474b9e083df7af316a97efdfa17ad9febc4a8c327b4e`
- An independent verification of the audit's MUST findings, completed in parallel with your drafting: `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` — `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c`. Read its "Handling" paragraphs for 16.1, 17.1, 17.3, 21.2, 21.3 and 23.3 (the facts each re-ask packet must contain) and its "Cross-check B" section (corrections for the packets). Treat its statements as pointers to check in the originals, as you did with the audit.
- Your own v1 files.

## What to change

1. Make every change listed under "第 25 轮" and "第 26 轮" in the gate record (items 1–7; item 8 is optional). For items 4, 5, 6 and 7, open the original and write what it says; if the reviewer's recollection quoted there is wrong, follow the original and say so in the notes.
2. Compare each packet with the verification report's list of required facts for its re-asks. Add any required fact that is missing, unless it conflicts with the neutrality rule. The reviewer has ruled on one such conflict: the earlier respondents' competing proposals on the held-out hierarchy are **not** to be included (gate record, last paragraph of the round-26 section). List every other required fact you leave out, with the reason.
3. Apply Cross-check B wherever it bears on a packet.
4. Re-run your consistency check on every changed or added sentence.
5. Change nothing else. Keep the questions and answer formats, unless a change above requires otherwise.

## Output

In `D:\Codex\2026-10-23\task-5\cl324_draft_reask_packets\` (do not modify or delete the v1 files), for each round n ∈ {25, 26}:

- `PACKET_ROUND<n>_v2.md`
- `DEPENDENCY_LIST_ROUND<n>_v2.md`
- `SOURCES_ROUND<n>_v2.txt`
- `CONSISTENCY_CHECK_ROUND<n>_v2.md`
- `CHANGES_ROUND<n>_v1_to_v2.md`: one row per gate-record item, per verification-report required fact you added or left out, and per Cross-check B item applied, with the v2 line
- `NOTES_ROUND<n>_v2.md`

Reply with the twelve paths and their SHA-256. Do not send or dispatch anything.
