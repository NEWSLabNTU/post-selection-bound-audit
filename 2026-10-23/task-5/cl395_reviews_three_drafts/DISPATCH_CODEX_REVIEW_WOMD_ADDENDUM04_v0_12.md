# Dispatch: independent review of WOMD registration addendum 04, draft v0.12 (Codex, fresh session)

Written 2026-11-20 11:31 (UTC+08:00) by the reviewer.

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered anything in this project. Paste only the text below the line.

---

You are asked for one independent review before a document is frozen. This addendum fixes the endpoints, bands, readings and order of operations for the WOMD replication before any WOMD evaluation label is read. Each seed's labels are read once.

## Rules

- All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 below first; stop if one differs.
- You may read any `.md`, `.txt`, `.json` or `.py` file that the draft cites or that you need to check a statement.
- Do not read, list or search for:
  - held-out (confirmation) or sealed lists, data or results, or any file under `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\splits\`;
  - WOMD evaluation labels;
  - per-window or per-scene result files, prediction shards, or `results\`, `remote\` or `wave1\` folders;
  - the folder `cl372_reviewer_views_pending_items\`.
- Do not edit any existing file, run study code or connect to any server. Write only your output file.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- Read the sources yourself. The drafter's change table and bindings tell you where to look; they are not evidence.

## Inputs

Under review, in `cl366_draft_womd_addendum04_v0_11\out\`:
- `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_12.md` — `ddb2ea099d878ae991cc24f6e9f110ac97f7ad37702e16418fa17b668199bdd3`
- `CHANGES_v0_11_to_v0_12.md` — `6d812f0d01905343e3a4850e72a0f4286e9b23a5aa1eb10060121c9b939c47ea`
- `PENDING_CONFIRMATIONS_v0_12.md` — `053854bf6c8bb8d12cff4b8fd67c0b525051e2e667ce5079b37d15968cf4a015`

The previous draft: `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md` — `233a4916f90f810a9a781f981acd09dc346d2c2ecf282b3ef84cfa539e02c774`

What the draft must implement:
- the drafting dispatch `cl394_draft_womd_addendum04_v0_12\DISPATCH_CLAUDE_CODE_DRAFT_WOMD_ADDENDUM04_v0_12.md` — `774e6916726dc1488383a0ba0e022eb070fc79337fdef2b5ea9c7ac8da93875e`
- the lead's rulings `cl384_rulings_womd_p1_p2_p32_p7_p8\RULINGS_2026-11-20_0102_womd_P1_P2_P32_P7_P8.md` — `fa0bf273126a4539d97ac867f6853cdc61095544a6148827b2897f3aa92eaa6a` and `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` — `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23`
- the answer whose wording the ruling adopted, `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND31.md` — `df776fed5ddda2d63898d5c3d3d8ddde57dcd9315c74f7a3a9b9662066a31a1d`, only at the lines the drafting dispatch names
- the frozen WOMD registration, the frozen noise-control registration and its addenda, and the CL308 specification, at the paths and SHA-256 values the draft itself cites.

Review the whole of v0.12, not only what changed since v0.11.

## What to check

1. **Rulings.** For each of P1–P9, K1 and K2: is the ruling implemented exactly? List anything added that no ruling covers. In particular, section 8 item 9 gives a five-step order of operations; say which of its steps follow from existing rules and which are new.
2. **Frozen texts.** Does any clause contradict the frozen WOMD registration, the frozen noise-control registration or its addenda? A rule frozen for nuPlan only may be used for WOMD only where a ruling says so; list any place where that is not the case.
3. **Decision rules.** For the search reading and the retest reading, enumerate every combination of band states (pass, fail, missing) and check that the text gives exactly one outcome for each. Do the same for the missing-key cases of step 1a, and for the two uses of "depends on level".
4. **Order of operations.** From today to the last label read: is the order of sealing, addendum freeze, gates, producer pin and reader release fixed and executable? What must exist before the addendum can be frozen? The third seed finished training on 20 November at 10:45:36; nothing else about execution state is asserted here.
5. **Assumptions stated.** The bands are scenario-resampling bands. Is the assumption that scenarios are independent stated once for all of them, or only inside some sentences? Say what the smallest addition would be.
6. **Numerical conventions.** Are threshold comparisons defined on rounded or unrounded values, and is equality assigned at every threshold?
7. **Internal consistency.** List any number, rule, version or status stated two different ways. The version table still describes v0.11 as not pushed, although it was included in push 52 (commit `276cac77ee07fda7d0ace3cb5c5eefe533391f5f`, 20 November 01:11:31).
8. **Pending confirmations.** Are C1–C9 the only open choices? List any other.

## Output

Write `D:\Codex\2026-10-23\task-5\cl395_reviews_three_drafts\REVIEW_WOMD_ADDENDUM04_v0_12.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity:
  - MUST: a rule is wrong, missing, contradicts a ruling or a frozen text, or cannot be executed as written;
  - SHOULD: an ambiguity or omission unlikely to change execution;
  - NOTE;
- the section or line of the draft;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check and why. End with one line: "Ready to freeze after the listed confirmations" or "Not ready: N MUST". No praise, no summary of the project, no new experiments.
