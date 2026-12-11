# Dispatch: completeness pre-check of the round-29, round-30 and round-31 consultation packets (Codex, fresh session)

Written 2026-11-20 00:20 (UTC+08:00) by the reviewer.

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered any consultation round of this project. It must not be the session that drafted these packets. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

You are asked to check three consultation packets before they are sent, unchanged, to two outside respondents who have seen nothing of this project. Each respondent must be able to answer every question from the packet alone, with no access to any file.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\` unless they start with `D:\Codex\NewsLab RTX5090\`. Check each SHA-256 below first; stop if one differs.
- You may read any document (`.md`, `.txt`, `.json`, `.py`) that the packets cite, that the source list or the drafting dispatch lists, or that you need to check a statement.
- **Do not read:**
  - the folder `cl372_reviewer_views_pending_items\`. It holds the reviewer's own leanings; your check must not be influenced by them.
  - the online index or ledger Google Docs. Use only the 21:47 local snapshots that the drafting dispatch lists.
  - any held-out (confirmation) or sealed list, data or result, or any file under `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\`.
  - WOMD evaluation labels; never read, list or search for them.
  - per-window or per-scene result files, prediction shards, or `results\`, `remote\` or `wave1\` folders.
- Do not edit the packets or any existing file. Write only your output file.
- Read each packet first as a respondent would, with nothing else open, and note what you would need. Then check it against the sources.

## Inputs

**Under review**, in `cl373_draft_packets_rounds_29_31\out\`:
- `PACKET_ROUND29.md` — `eca5801bb1c313ea1f7d173d77a4925e7101d64727abce476a160252e0b1d6ef`
- `PACKET_ROUND30.md` — `d82ea2d77ea5a0192036d3385c65fb9443e3331dc5c11f774889757df98dda98`
- `PACKET_ROUND31.md` — `5f5e705ad7f7547a50b92ce9a80815db56d812b06b42c839a5afa0be59e1e7e8`

**Drafter's supporting files** (to check, not to trust), same folder:
- `SOURCES_R29_R31.md` — `582c555ed6c1040e659adaa48c0920d86c450df1bb683515557b186bf6490704`
- `CONSISTENCY_CHECK_R29_R31.md` — `8e3de7939b10148837f641ec4bbcde602d4ef96122e412ba0b31f57d5f52da93`
- `NOTES_R29_R31.md` — `0bc31aef4dc9f3e6f25769285167b6f0e3f172153addd1a49301a24095625d15`

**What the packets must cover:** the drafting dispatch `cl373_draft_packets_rounds_29_31\DISPATCH_CODEX_DRAFT_PACKETS_ROUNDS_29_31.md` — `d983980d8f9eae07a418f910ed7869b7d1703c8ee6115c8f224c7ba87194533c`. It lists every source file with its SHA-256 (sections 2.1–2.6), the question list (section 0), the required structure (section 3) and eight facts that must be stated correctly (section 4).

## What to check

1. **Question coverage.** Each packet has exactly the questions in section 0 of the drafting dispatch:
   - round 29: O1, O3–O21;
   - round 30: D1–D8, T1–T4;
   - round 31: P3.1, P3.3, P4, P5, P6, P9.

   For each question, are all the options listed in the source item (`OPEN_ITEMS_HELDOUT_ROUND2_v0_3.md`, section 5 of `REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md`, `PENDING_ITEMS_v0_11.md`) present?
2. **Respondent's view.** For each choice asked, what would a careful respondent need to know to answer, including the relevant frozen rules and their thresholds? Is each such fact in the packet? List every missing fact, with the source where it exists (`file:line`) and why the answer could depend on it.
3. **Accuracy.** Check every factual statement, number, quoted rule and quoted ruling against its source `file:line`. In particular, check the eight facts in section 4 of the drafting dispatch.
4. **Scope errors.** List any place where a rule is carried from one dataset or set to another without a ruling that says so: WOMD to nuPlan, nuPlan to WOMD, or development set to held-out set. Also list any place where the structure of the development set is used to reason about the held-out set. For example, the held-out set has one recording per vehicle-day; the development set has 146 recordings over 40 vehicle-days.
5. **Already decided versus open.** List any item presented as open that a ruling has already settled, and any item presented as settled that no ruling covers.
6. **Internal consistency.** List any number, rule or term stated two different ways, within a packet or across the three packets.
7. **Neutrality.** List:
   - any sentence that states or implies a preferred option;
   - any attribution of an option to a proposer (Codex, Fable, the reviewer, the user);
   - any framing that makes one option look like the default rather than the current status;
   - any imbalance in how the costs and benefits of the options are presented.
8. **Answerability.** Is each question unambiguous? Do the threshold questions (T1–T4 and any other numeric cut-off) ask for a value, the side that equality falls on, and the handling at the boundary and when the quantity cannot be computed? Do the packets respect the length limits (about 900 words per question, about 15,000 words per packet)?

## Output

Write `D:\Codex\2026-10-23\task-5\cl379_precheck_rounds_29_31\PRECHECK_R29_R31_v1.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity:
  - MUST: a respondent could answer differently because of it, or a statement is wrong;
  - SHOULD: an ambiguity or omission unlikely to change an answer;
  - NOTE;
- the packet and line;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check and why. End with one line per packet: "No MUST finding" or the count. No praise, no summary of the project, no proposals for new experiments.
