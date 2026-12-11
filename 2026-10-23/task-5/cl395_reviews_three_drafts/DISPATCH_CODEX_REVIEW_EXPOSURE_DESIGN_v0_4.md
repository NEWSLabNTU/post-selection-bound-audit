# Dispatch: independent review of the nuPlan training-exposure test design, draft v0.4 (Codex, fresh session)

Written 2026-11-20 11:31 (UTC+08:00) by the reviewer.

Open a fresh Codex session. It must not have drafted, reviewed, audited, verified or answered anything in this project. Paste only the text below the line.

---

You are asked for one independent review before a document is frozen. This design fixes two new predictor trainings on nuPlan and the analyses around them, before any of it is run. Each training takes days, and the readings cannot be redefined after the values are seen.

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

Under review, in `cl393_draft_exposure_design_v0_4\out\`:
- `EXPOSURE_TEST_DESIGN_v0_4_DRAFT.md` — `a052139053bfbb07479e8c08bf7c50920210b16d8eab53a2269f7a45e94afb3a`
- `CHANGES_v0_3_to_v0_4.md` — `45f1f8d568209aeeb12b79ca4847caa6107601774f408fba3f8362c31d58d018`
- `BINDINGS_EXPOSURE_v0_4.md` — `16a53caad0ac0019c9cf26a1860043d9ac3dba39985549f811a7ff9bcfafb6b7`
- `PENDING_CONFIRMATIONS_EXPOSURE_v0_4.md` — `687a7f876a5d4ab93edef080590f907b205f830f52f61f576be075916df661a3`

What the draft must implement:
- the previous draft `cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` — `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493`
- the independent review of it `cl367_review_exposure_test_design_v0_3\out\REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md` — `8d4c31ee4a56d440ae56f42ea8fdda2bd941a2d58fe3f1d8fb3692a24f70bbf9` (18 opinions: 16 MUST, 1 SHOULD, 1 NOTE)
- the drafting dispatch `cl393_draft_exposure_design_v0_4\DISPATCH_CODEX_DRAFT_EXPOSURE_DESIGN_v0_4.md` — `0770b855b6f6ff2e8aaf67d6a3eb778509fc615b526e2ea01a79b88de9ecdb7e`
- the lead's ruling `cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` — `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23`
- the answer whose wording the ruling adopted, `cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND30.md` — `88307c53c8386388eff638a228a6ffc3095158f550c4bf4f5b0a842e49bded3d`, only at the lines the drafting dispatch names.

Take all counts from section 4 of the earlier review; do not recount from split lists.

## What to check

1. **Earlier review.** For each of the 18 opinions: resolved, partly resolved or not resolved, with the section of v0.4.
2. **Rulings.** For each of D1–D8 and T1–T4: is the ruling implemented exactly, with every number, unit, denominator, equality side and missing-value case? List anything added that no ruling covers.
3. **Estimators.** Re-derive the algebra of section 5.5: the block weights, the standard error of e, the linear-contrast coefficients for δ and c − δ, and what remains under unequal weights. Check the combination rule after a second seed pair.
4. **The trigger (T3).** Is the sequence executable without anyone seeing a point estimate before the decision is sealed? List every state the decision table does not cover. Say what is still undefined in the band computation (section 10 lists two items) and give, for each, the options and what each would change.
5. **Executability.** Walk through from the census to the last reading. At each step, is everything needed already fixed? List every step where an executor would have to choose, and every prerequisite in section 9 that cannot be checked as written.
6. **Frozen texts and closure.** Does any step compute a policy score, refit or threshold on the development set, which the 18 November 21:52 ruling closed? Does any clause contradict the frozen Stage 2 amendment or the frozen policy-stage registration?
7. **Protection of existing artefacts.** Can any step overwrite, move or delete a formal checkpoint, ledger or list?
8. **Scope and wording.** List any sentence that reads an observational difference as a causal one, or that carries a rule between datasets or between the development and held-out sets without a ruling.

## Output

Write `D:\Codex\2026-10-23\task-5\cl395_reviews_three_drafts\REVIEW_EXPOSURE_DESIGN_v0_4.md`, then print it in your reply with its SHA-256.

Give numbered findings, each with:
- severity:
  - MUST: a rule is wrong, missing, contradicts a ruling or a frozen text, or cannot be executed as written;
  - SHOULD: an ambiguity or omission unlikely to change execution;
  - NOTE;
- the section or line of the draft;
- the evidence (`file:line`);
- the smallest wording change that fixes it.

Then state what you did not check and why. End with one line: "Ready to freeze after the listed confirmations" or "Not ready: N MUST". No praise, no summary of the project, no new experiments.
