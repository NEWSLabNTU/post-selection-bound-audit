# Dispatch: resolution check of WOMD Addendum 04, draft v0.13 (to the session that reviewed v0.12)

Written 2026-11-20, after 12:44 (UTC+08:00), by the reviewer. Send to the same Codex session that wrote `REVIEW_WOMD_ADDENDUM04_v0_12.md`. If that session is gone, open a fresh Codex session that has not drafted or reviewed any version of this addendum, and have it read the v0.12 review first. Do not use the workflow skill, sub-agents or multi-agent orchestration.

---

The drafter revised the addendum in response to your review. Check whether each finding is resolved and whether the revision introduced new faults. After freeze, this text fixes every reading of the WOMD evaluation labels, which are read once per seed.

## Rules

All rules of your review dispatch still apply: an offline document review. Do not run study code, connect to any server, or open WOMD evaluation labels, prediction shards, per-window or per-scene result files, split lists, or held-out or sealed data. Write only your output file. Check each SHA-256 below first; stop if one differs.

## Inputs

All under `D:\Codex\2026-10-23\task-5\`.

- Your review `cl395_reviews_three_drafts\REVIEW_WOMD_ADDENDUM04_v0_12.md` — `9e24676375db6bc2115ed1b62bf25be46b417a2aef7ba26754e265cfc9b1b795`
- The revise dispatch `cl398_gate_three_reviews\DISPATCH_CLAUDE_CODE_REVISE_WOMD_ADDENDUM04_v0_13.md` — `fa7d4ea9cedff9e80a570eb622cce87114cbf45deabbbcee49273a77ede0476f`
- The questions put to the lead `cl398_gate_three_reviews\QUESTIONS_FOR_LEAD_2026-11-20_1204.md` — `07486342044f709265206f614b607b368f7fc151e6183b65b8e8cc38507c03d6`
- The lead's rulings of 11:36 `cl396_rulings_six_items_and_gate_cl250_seed3\RULINGS_2026-11-20_1136_six_items.md` — `5e3a161a4e0c3e12dfac4d987f6c383582c2e966bcd00c1e952d0e6b7a2b1c5b`
- The lead's rulings of 12:19 `cl399_rulings_1219_gate_cl268\RULINGS_2026-11-20_1219_thirteen_items.md` — `12e739dc7c3bb50bf4386825670df4a368700ef8612fbb31bbcb9ca3f2c7cc15`
- The reviewer's gate record `cl402_gate_womd_v0_13\GATE_RECORD_WOMD_ADDENDUM04_v0_13.md` — `ad98187870dce06500591e134edf850aba85477cea0413595efdabe2f0ebe188`

In `cl366_draft_womd_addendum04_v0_11\out\`:
- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_13.md` — `b3620f8919338c55b5181d86e5db703af7d7a22d4171267b93ca83cd7512d072`
- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_12.md` — `ddb2ea099d878ae991cc24f6e9f110ac97f7ad37702e16418fa17b668199bdd3`
- `CHANGES_v0_12_to_v0_13.md` — `741a1b7042668b81cd60686c047d77684235f940cc3f2ef071a639ed035a6c34`
- `PENDING_CONFIRMATIONS_v0_13.md` — `906fede5ee25dd307a2ae61e88778bd4e6ff846b0517abfc59580a59caeae3dd`
- `REPORT_CL398_WOMD.md` — `cd91a00ee4e8a112192e451feed5a7e4f3e8feb7cfaef62dfa5dc2885e5fee71`

You may open any source the draft cites, as in your review, except the CL268 stage-2 report.

## Status of the "pending" paragraphs

- **Q12** (scope of declared input absence): adopted by the lead at 12:19 as written. Treat as ruled.
- **Q10** (when the training-side tables are computed) and **Q11** (milestone of each remaining section-9 row): under external consultation. The draft follows the gatekeeper's suggestion, which on Q10 differs from your finding 1. Do not count the open choice as a finding. Do say whether the text as written is internally consistent and executable under that choice, and what in it would have to change if your finding-1 edit were adopted instead.
- The six items listed in the gate record under "留给 v0.14" are already scheduled; do not repeat them as findings unless you disagree with one.

## What to check

1. **Each finding, 1–11.** One status each: resolved; partly resolved, with what is missing; not resolved; or resolved differently from your edit, with whether the difference is sound. Give the v0.13 line.
2. **Notes 12–17.** Say whether the edits you asked for in notes 12, 15, 16 and 17 were made.
3. **Step 1a after the edits (lines 180–194).** Redo your partition of the retest patterns on the v0.13 text. Is there now exactly one outcome for every combination of: declared absence of an input; an integrity failure at 0.01 m or at 0.1 m; a fault traced to an original ledger; and the six 0.1 m bands? Is any case still able to release an item-9 reading that depends on a faulty input?
4. **The equality table (lines 474–513).** For each of the 23 rows, does the cited line say what the table says? For the four rows marked unsourced, the gate record gives a source for each; check those four sources.
5. **Section 9, column "何时必须".** Under the five-step order, is any row assigned to a milestone later than a step that needs it, or earlier than it can exist? Treat the Q11 rows as proposals.
6. **Scope.** The draft says no arm, endpoint (W1–W4), state rule, interval level or registered threshold changed. Check that claim against the 21 changed blocks. Check that no nuPlan-only rule entered and that the approved English sentences and the eight appendix disclosures are byte-identical to v0.12.
7. **New faults.** Anything the revision broke or made ambiguous.

## Output

Write `D:\Codex\2026-10-23\task-5\cl402_gate_womd_v0_13\RESOLUTION_WOMD_ADDENDUM04_v0_13.md`, then print it in your reply with its SHA-256.

1. A resolution table, one row per finding 1–11, then notes 12–17.
2. New findings: severity (MUST, SHOULD or NOTE), section and line, evidence with file:line, the smallest edit.
3. Your answers to items 3–6.
4. What you did not check, and why.
5. A last line: "Ready to freeze after the listed edits: N MUST" (N may be 0).
