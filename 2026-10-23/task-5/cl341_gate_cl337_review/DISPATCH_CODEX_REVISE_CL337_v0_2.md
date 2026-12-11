# Dispatch: revise the CL337 drafts to v0.2 (Codex, the session that drafted v0.1)

Paste only the text below the line into the Codex session that wrote the CL337 v0.1 drafts.

---

Revise the three CL337 drafts to v0.2. You write documents only: do not run study code, connect to any server, edit or delete any existing file, dispatch anything or contact anyone. Do not use any workflow skill, sub-agent or multi-agent orchestration. The rules of your original dispatch still apply.

## Inputs

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first; stop if one differs.

- The independent review: `cl339_review_cl337\REVIEW_CODEX_CL337_v0_1.md` — `8a285f4590d782853c639678cf8aea5b0b9a55d33038f5d9b6dc6b233fea78bf`
- The reviewer's gate record: `cl341_gate_cl337_review\GATE_RECORD_CL337_REVIEW_AND_CL307.md` — `a4c2b38855ded6d57166b7ae1eaa38d9f4685423c2c73d69cbe428b2cfa6beb3` (section 一)
- Your v0.1 files in `cl337_noise_addendum03\`

## What to change

Address every MUST and SHOULD finding of the review, as specified in the gate record:

1. **A1 / B2 — branch-2 diagnostic.** Insert the two literal sentences and the ordering rule from gate record item 1 into the addendum and into the amendment's renderer section. Mark them "approved by the lead on 19 November 2026 at [time]". The reviewer will fill in the time after the lead's approval; leave the bracket as written.
2. **B1 — truth-stage driver.** Add the orchestration-entry contract, its responsibility map (a)–(d), and the whole-driver stub run with its assertions, as in gate record item 2. Add the new module to the deployment and freeze manifest requirements. Give proposed names only; final names, lines and hashes belong to the executor's re-freeze.
3. **B3 — tests.** Add the listed cases, and replace the reversed-interval fixture at `cl286_constructed.py:308` with a valid one.
4. **C1 — WOMD list.** Add v0.10 section 10 ("已裁定") to the carry-over list, with entries for the 15:46 and 15:53 rulings.

For each change, first open the code or text the review cites and confirm it. Where the original contradicts the review, follow the original and explain why in the change log. Change nothing else.

## Output

In `D:\Codex\2026-10-23\task-5\cl337_noise_addendum03\`; do not modify or delete the v0.1 files.
- `NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_DRAFT_v0_2.md`
- `SPEC_CL286_AMENDMENT_01_v0_2.md`
- `WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md`
- `CONSISTENCY_CHECK_v0_2.md`
- `SOURCES_v0_2.txt`
- `CHANGES_v0_1_to_v0_2.md`: one row per review finding (applied, applied with different wording, or not applied because the original contradicts it), with the v0.2 line and the source you opened. Also list every other difference; there should be none.

Reply with the six paths and their SHA-256. Do not send or dispatch anything.
