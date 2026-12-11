# Dispatch: completeness pre-check of the round-25 and round-26 consultation packets (Codex, fresh session)

Open a fresh Codex session: not one that drafted, reviewed, audited, verified or answered any consultation round of this project, including the sessions that drafted these two packets and verified the audit. Paste only the text below the line.

---

You are asked to check two consultation packets before they are sent, unchanged, to two outside respondents who have seen nothing of this project. Each respondent must be able to answer every question from the packet alone, without choosing blind and without being steered. You write one report. You do not edit the packets, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder that a packet cites or that its source manifest lists, and any other document needed to check a statement. Do not open per-window or per-scene result files (`PER_WINDOW*`, scored tables, ledgers, `results\` folders beyond `SUMMARY*` aggregates). Never read, list or search for WOMD evaluation labels. You may run read-only `git log` and `git show` in `cl141_timestamp_repo\repo\`.
- Read each packet first as a respondent would, with nothing else open, and note what you would need. Then check against the sources.

## Inputs

Under review, in `cl324_draft_reask_packets\`:
- `PACKET_ROUND25_v2.md` — `99ce2e49dd071a04afd3d11a14454e62ed5660da056c45e2a06eb65f5358e286`
- `PACKET_ROUND26_v2.md` — `52208f54fffaec3a2167bf9354b58b79e52c5377aac02a8c6feaf8aa51d614b6`

Supporting material from the drafter (to check, not to trust):
- `DEPENDENCY_LIST_ROUND25_v2.md` — `dbbe9f4b8311fa40ad1357ed63a507054f8af579fd53b8e700bcd0a938b6a39d`; `DEPENDENCY_LIST_ROUND26_v2.md` — `56fdacc70ad9c39fa9490f6117e5b241dc7a2649a1728f140ca2d30fab88e5f6`
- `CONSISTENCY_CHECK_ROUND25_v2.md` — `4b02f2262dc965808611402b4ff66a79957dde0b72dda2a088ab6ceb45ebffb2`; `CONSISTENCY_CHECK_ROUND26_v2.md` — `8e9b75ccddbf5347374713dcf97f44ad36b5b3a088ef28dcf9045c6eefce37f3`
- `SOURCES_ROUND25_v2.txt` — `8ca6c5429bc3edf0b335131cf4424bb71e05e9c73e73495ab50af87b523d0dfc`; `SOURCES_ROUND26_v2.txt` — `55197c9473be36c666cc007866cd1b6bd0042a4d1d6ae01e1fb2a7ae90282961`
- `NOTES_ROUND25_v2.md` — `b9be3455f86a0ce8ee9269866fc03275a26640ac3d0b28584e09def31e6ce190`; `NOTES_ROUND26_v2.md` — `6ba2aefeb93a6ddcb341101d9755b8137f3f2c6e768063c3743fc875df48ee02`

What the packets must cover:
- The drafting dispatch (questions and completeness standard): `DISPATCH_CODEX_DRAFT_REASK_PACKETS.md` — `8a923164aa1b00f5ae8b1b689d2ef8d7ddf9d84d58a03af8592431c8a607f7d0`
- The audit that motivated the re-asks: `cl321_audit_consultation_packets\AUDIT_PACKETS_R16_R23.md` — `465e9ca0c6248a2dfff3e0779effb287ac738205e013810ee59a5855aa037b2b`
- An independent verification listing, for each re-ask, the facts the packet must contain: `cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` — `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c` (Handling paragraphs of 16.1, 17.1, 17.3, 21.2, 21.3, 23.3; Cross-check B)
- The reviewer's gate records: `cl326_gate_round25_26\GATE_RECORD_ROUND25_26_v1.md` — `79de518f9bade12468a6474b9e083df7af316a97efdfa17ad9febc4a8c327b4e`; `cl327_precheck_round25_26\GATE_RECORD_ROUND25_26_v2.md` (SHA-256 on the next line)
  that file's SHA-256: `64821396ddc2a496dade562ffe0c2f3294914fddcc7d7f3464dcea23cc5a2911`

## What to check, per packet

1. **Respondent's view.** For each choice asked: what would a careful respondent need to know to answer, and is each such fact in the packet? List every missing fact, with the source where it exists (`file:line`) and why the answer could depend on it.
2. **Accuracy.** Every number, rule, definition, quotation, date and time in the packet against its original (`file:line`). List each statement that is wrong, overstated, incomplete in a way that changes its meaning, or stated as current when a later document amended it. Do not rely on the consistency check; open the originals.
3. **Internal consistency.** Any number, rule or term stated two different ways within a packet or across the two packets.
4. **Neutrality.** Any sentence that states or implies a preference of the authors or of the drafter on a question asked; any framing that makes one option look like the default answer rather than the current status; any element that could induce a respondent to align with an earlier answer of its own model family (for example, naming which model made which earlier proposal or forecast). Do not ask for the earlier respondents' competing proposals on the held-out hierarchy to be added; the reviewer has ruled them out.
5. **Answerability.** Is each question unambiguous, are its options exhaustive or open-ended where needed, and does the answer format allow a complete answer within its word limit?
6. **Coverage.** Every required fact in the verification report's Handling paragraphs for the six re-ask findings and every Cross-check B item: present, absent (with whether the drafter's notes justify the absence), or wrongly stated.

## Output

Write `D:\Codex\2026-10-23\task-5\cl327_precheck_round25_26\PRECHECK_REASK_PACKETS_v2.md` and print it in your reply with its SHA-256. Numbered findings per packet, with severity (MUST: a respondent could answer differently because of it, or a statement is wrong; SHOULD: an ambiguity or omission unlikely to change an answer; NOTE), the packet line, the evidence (`file:line`) and the smallest wording change that fixes it. Then the coverage table for check 6. Then what you did not check. End with one line per packet: "No MUST finding" or the count. No praise, no summary of the project, no proposals for new experiments.
