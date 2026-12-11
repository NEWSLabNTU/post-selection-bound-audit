# Dispatch: completeness pre-check of the round-28 consultation packet (Codex, fresh session)

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered any consultation round of this project, must not be the session that drafted this packet, and must not have reviewed or executed any CL286 code. Paste only the text below the line.

---

You are asked to check one consultation packet before it is sent, unchanged, to two outside respondents who have seen nothing of this project. Each respondent must be able to answer every question from the packet alone, without choosing blind and without being steered. You write one report. You do not edit the packet, run study code, connect to any server, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) in that folder that the packet cites or that its source manifest lists, and any other document needed to check a statement.
- Do not open per-window or per-scene result files, scored tables, ledgers, prediction shards, or `results\` folders beyond `SUMMARY*` aggregates. Never read, list or search for WOMD evaluation labels.
- In the dev-truth access log, read only entry 39 and its notes.
- Do not open any file in `cl350_review_cl286_amendment01\` other than the review itself, or any file in `cl351_cl286_amendment02\`: they contain a value proposed by the reviewer, and your check must not be influenced by it.
- Read the packet first as a respondent would, with nothing else open, and note what you would need. Then check against the sources.

## Inputs

**Under review**, in `cl352_draft_packet_round28\`:
- `PACKET_ROUND28_v1.md` — `169a4d16ef97fa7676b4df8e5ef33b49ff29450964682b87eca36269864cec07`

**Drafter's supporting files** (to check, not to trust):
- `DEPENDENCY_LIST_ROUND28.md` — `9a712ed242575f9731a4205e656d95486612bb490f92294012e0552cee76240c`
- `SOURCES_ROUND28.txt` — `0bde0bdfb03a5c1ef892670877fefb14bbdca490676c70c67364cd9788c2d28b`
- `CONSISTENCY_CHECK_ROUND28.md` — `07d1ac15f2272d780049ae91fce398318f56fb90a468b5f163cf89b7cca6f0f4`
- `NOTES_ROUND28.md` — `9390fb66e7ffd4b292bf60b0b62f1de309bee590b076614e5054568b785f808e`

**What the packet must cover:**
- The drafting dispatch: `cl352_draft_packet_round28\DISPATCH_CODEX_DRAFT_PACKET_ROUND28.md` — `c1c2b6f2f681e5134042f91d3f454569f1b72d4923e69423bc3eb1b47ef8ff9a`
- The standing drafting rules it refers to: `cl324_draft_reask_packets\DISPATCH_CODEX_DRAFT_REASK_PACKETS.md` — `8a923164aa1b00f5ae8b1b689d2ef8d7ddf9d84d58a03af8592431c8a607f7d0`

## What to check

1. **Respondent's view.** For each choice asked, what would a careful respondent need to know to answer? Is each such fact in the packet? List every missing fact, with the source where it exists (`file:line`) and why the answer could depend on it. In particular: what each written statistic is computed from, who can read which file, and what information about individual windows other written files already give.
2. **Accuracy against the code.** Check every statement about what the writer computes and writes, the quantile method, the guard, the order of accesses and the stop behaviour against the code itself (`cl168_cross.py`, `wrap_cl168.py`, `cl286_roles.py`, `cl286_truth.py`), not against the drafter's notes. Check every number, rule, quotation, date and time against its original. List each statement that is wrong, overstated or incomplete in a way that changes its meaning.
3. **Internal consistency.** List any number, rule or term stated two different ways.
4. **Neutrality.** List:
   - any sentence that states or implies a preferred range or a preferred option;
   - any framing that makes one option look like the default answer rather than the current status;
   - any imbalance in how the costs of stopping and the costs of writing are presented.
5. **Answerability.** Is each question unambiguous? Can a complete answer fit within the 700-word limit?

## Output

Write `D:\Codex\2026-10-23\task-5\cl353_precheck_round28\PRECHECK_ROUND28_v1.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity: MUST (a respondent could answer differently because of it, or a statement is wrong), SHOULD (an ambiguity or omission unlikely to change an answer) or NOTE;
- the packet line;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check. End with one line: "No MUST finding" or the count. No praise, no summary of the project, no proposals for new experiments.
