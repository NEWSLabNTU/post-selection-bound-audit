# Dispatch: completeness pre-check of the round-27 consultation packet (Codex, fresh session)

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered any consultation round of this project, and it must not be the session that drafted this packet. Paste only the text below the line.

---

You are asked to check one consultation packet before it is sent, unchanged, to two outside respondents who have seen nothing of this project. Each respondent must be able to answer every question from the packet alone, without choosing blind and without being steered. You write one report. You do not edit the packet, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder that the packet cites or that its source manifest lists, and any other document needed to check a statement.
- Do not open per-window or per-scene result files, scored tables, ledgers, or `results\` folders beyond `SUMMARY*` aggregates. Never read, list or search for WOMD evaluation labels.
- You may run read-only `git log` and `git show` in `cl141_timestamp_repo\repo\`.
- Read the packet first as a respondent would, with nothing else open, and note what you would need. Then check against the sources.

## Inputs

**Under review**, in `cl338_draft_packet_round27\`:
- `PACKET_ROUND27_v1.md` — `781e302032ddddda3455062b10b9fa78a03e43a3b6108533419f9f6768a5bcba`

**Drafter's supporting files** (to check, not to trust):
- `DEPENDENCY_LIST_ROUND27.md` — `adac468524db1fcae0a4ce874e2db52ce1c952436b8dba5df712057c31c141d3`
- `SOURCES_ROUND27.txt` — `b669542d3b131bfd54cf1c3277182b2b41d932258758dcb6008acba9cfa7954c`
- `CONSISTENCY_CHECK_ROUND27.md` — `572f8d8b844cba8363a105e56fc2e3d0b573a3379666f7a83c8502cea897a4b2`
- `NOTES_ROUND27.md` — `7000d12d32cbad97b7e4a39c3ec33f24ad3f50929d95441c9029a93d3b535462`

**What the packet must cover:**
- The drafting dispatch: `cl338_draft_packet_round27\DISPATCH_CODEX_DRAFT_PACKET_ROUND27.md` — `65c175f3285b22c701e23ab9ab4e3c313b147bd5879becc4114094de4a92df29`. The drafter corrected one chronology error in this dispatch, and that correction is in `NOTES_ROUND27.md`; check which is right.
- The standing drafting rules it refers to: `cl324_draft_reask_packets\DISPATCH_CODEX_DRAFT_REASK_PACKETS.md` — `8a923164aa1b00f5ae8b1b689d2ef8d7ddf9d84d58a03af8592431c8a607f7d0`
- The reviewer's gate record on v1: `cl340_precheck_round27\GATE_RECORD_ROUND27_v1.md`, SHA-256 on the next line.
  `41f1d341750386e732646b6f9c24e51e1feb3c908a691b7009cf70ea671300ca`

## What to check

1. **Respondent's view.** For each choice asked, what would a careful respondent need to know to answer? Is each such fact in the packet? List every missing fact, with the source where it exists (`file:line`) and why the answer could depend on it.
2. **Accuracy.** Check every number, rule, definition, quotation, date and time against its original (`file:line`). List each statement that is wrong, overstated, or incomplete in a way that changes its meaning, and each statement presented as current when a later document amended it. Do not rely on the consistency check; open the originals.
3. **Internal consistency.** List any number, rule or term stated two different ways.
4. **Neutrality.** List:
   - any sentence that states or implies a preference of the authors or the drafter;
   - any framing that makes one option look like the default answer rather than the current status;
   - any imbalance in how evidence for and against an option is presented. Look in particular at the two points in the gate record.
   - any element that could identify the model family behind an earlier answer: wording distinctive of an earlier answer, a round number with a single respondent, or a file name.
5. **Answerability.** Is each question unambiguous? Are the options exhaustive, or open-ended where needed? Can a complete answer fit within the word limit?

## Output

Write `D:\Codex\2026-10-23\task-5\cl340_precheck_round27\PRECHECK_ROUND27_v1.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity: MUST (a respondent could answer differently because of it, or a statement is wrong), SHOULD (an ambiguity or omission unlikely to change an answer) or NOTE;
- the packet line;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check. End with one line: "No MUST finding" or the count. No praise, no summary of the project, no proposals for new experiments.
