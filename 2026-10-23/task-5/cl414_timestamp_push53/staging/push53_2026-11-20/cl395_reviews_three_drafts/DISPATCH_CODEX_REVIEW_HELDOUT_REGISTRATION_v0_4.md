# Dispatch: independent review of the nuPlan held-out registration, second round, draft v0.4 (Codex, fresh session)

Written 2026-11-20 11:31 (UTC+08:00) by the reviewer.

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered anything in this project. Paste only the text below the line.

---

You are asked for one independent review before a document is frozen. This registration fixes, before any held-out data is opened, what will be computed and reported in the single read of the nuPlan held-out recordings. Once frozen, it cannot be corrected by looking at the data.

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

Under review, in `cl365_draft_heldout_registration_v0_2\out\`:
- `HELDOUT_ROUND2_REGISTRATION_v0_4_DRAFT.md` — `0a1e78010ffff288cc9a595448cb7062c366516aebeb0ec79dd20ec985509f29`
- `BINDINGS_HELDOUT_ROUND2_v0_4.md` — `817e4430b249db195b0db39b4722055de51b95d1ff92d279accb81d7c89f98d4`
- `CHANGES_v0_3_to_v0_4.md` — `a8e25399ef6dea284abb952f88d49c6d29fd75794f6f32287114ac5aa23e5863`
- `PENDING_CONFIRMATIONS_v0_4.md` — `0879e1c17e9b3f6475302fc01b6d6268838fd773752a540f5feff7920ce1962d`

The previous draft: `HELDOUT_ROUND2_REGISTRATION_v0_3_DRAFT.md` — `142013f3510e29b976893e76c874c63b1b7c810fa6a9382d3d7d02bb02699f12`

What the draft must implement:
- the drafting dispatch `cl392_draft_heldout_registration_v0_4\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_4.md` — `8bb95ef8eda13557500451e0d4b8ac5e88c3f39c1cfef6f7f848b522ba913e63`
- the lead's ruling `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` — `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23`
- the answer whose wording the ruling adopted, `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND29.md` — `48d9240e7c61cb718c8a9a84a8edef97e22b969bb5215034ff9e6ea743e8c92e`, only at the lines the drafting dispatch names
- the earlier rulings and frozen registrations listed in the bindings file.

## What to check

1. **Rulings.** For each of O1 and O3–O21, G1 and G2: is the ruling implemented exactly, with every number, unit, denominator, equality side and missing-value case? List anything added that no ruling covers.
2. **Frozen texts.** Does any clause contradict the frozen Stage 2 amendment, the frozen policy-stage registration or its addenda, or an earlier ruling? Give `file:line`.
3. **Executability.** Walk through the single read from 7b approval to the last table. At each step, is everything needed already fixed: inputs, code binding, order, what is sealed before labels, and what happens on a missing or non-finite value? List every step where an executor would have to choose.
4. **Code bindings.** Section 2.1 says that when both the P10 bin and its P3 fallback are empty the calibration slice becomes NaN and the code does not stop. Section 11.19 describes the donor-matching code. Check both against the cited code. For the NaN case, say what the registration must state so that the outcome is defined.
5. **Scope.** List any place where a development-set structure or result is used to reason about the held-out set, or where a WOMD rule is applied to nuPlan without a ruling.
6. **Internal consistency.** List any number, rule or term stated two different ways, including between sections 1–10 and section 11.
7. **English sentences.** Check the fixed English sentences against the answer file, and check that every case (positive, negative, zero, missing band, one band) has exactly one sentence.
8. **Pending confirmations.** Are the four listed items the only open choices? List any other.

## Output

Write `D:\Codex\2026-10-23\task-5\cl395_reviews_three_drafts\REVIEW_HELDOUT_REGISTRATION_v0_4.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity:
  - MUST: a rule is wrong, missing, contradicts a ruling or a frozen text, or cannot be executed as written;
  - SHOULD: an ambiguity or omission unlikely to change execution;
  - NOTE;
- the section or line of the draft;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check and why. End with one line: "Ready to freeze after the listed confirmations" or "Not ready: N MUST". No praise, no summary of the project, no new experiments.
