# Dispatch: independent review of addendum 04 draft v0.5 before freezing (Codex, fresh session)

Open a fresh Codex session (not one that wrote or reviewed any earlier version). Paste only the text below the line.

---

You are asked to review a registration draft before it is frozen. Freezing fixes arms, endpoints, readings and predictions for a second dataset whose evaluation labels have not been read. You do not run anything, connect to anything, rewrite the draft or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Read nothing else. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`) except header lines; of reports that contain results read only the passages the draft cites. Do not connect to any server; run no code other than computing SHA-256 values.

Under review:
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_5.md` — `4e078a7102cd19964ac69274026588f3c92991f28f666e9c384901549cf85448`

What changed and why:
- the previous draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md` — `51b3525449b7b16414096f47327f36f8d1a9604ef62cb92d57f76d66ba9f44cf`
- the review of it `cl300_codex_review_cl298_and_addendum04\REVIEW_CODEX_ADDENDUM04_v0_4.md` — `872e6aff5b2d29dac18aabbdf3d98404ff852ffea07019f0fbab499b71b88449`
- the author's handling of that review `cl300_codex_review_cl298_and_addendum04\RULINGS_BY_REVIEWER_ON_CODEX_REVIEWS_CL298_AND_ADDENDUM04.md` — `659bf34d6787febffdfacc1ccce6a17cd9116e5af54d3a9b423e7b6f30e8c297`
- the user's rulings in `cl265_womd_addendum04\`: `RULINGS_2026-11-18_1146_addendum04_four_items.md`, `RULINGS_2026-11-18_1202_baseline_and_sealing.md`, `RULINGS_2026-11-18_2152_endpoints_after_cl290.md`, and `RULINGS_2026-11-18_2250_three_confirmations.md` — `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9`

What the draft rests on:
- `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`, with `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md`
- the earlier drafts: `cl236_followup_registration_drafts\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_1.md` — `6cfe8b41f7c57ba1da00bbc7e52c464819cb84610e3e87c79bc1b6f6ee6b5ead`; `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_2_SKELETON.md` and `..._v0_3_SKELETON.md`
- `cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md` (section 3 only: the definitions the frozen registration cites)
- `cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md` — `08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7`
- `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md`, `CODE_FREEZE_CL259.md` and every `.py` in its `code\` folder
- `cl290_own_swap_override\DESIGN_CL290_v0_1.md`, `part1\CODE_FREEZE_CL290_PART1.md`, `part1\code\cl290_run.py`, `part1\code\cl290_core.py`
- `cl279_womd_analysis_port\SPEC_CL279_v1_1.md`, `PROMPT_CL279_SUPPLEMENT_01.md` and every file in `port\`
- `cl297_external_view_round21\PACKET_ROUND21_v1.md` (question 7 only: the wording of the events that were forecast)

## What to check

1. Each of the 16 findings of the previous review: is it resolved in v0.5, resolved only in part, or resolved in a way that introduces a new problem? Answer per finding, with the v0.5 line.
2. Text that is new in v0.5. For each of the following, say whether it is defined completely, whether it contradicts a frozen document, and whether it can be carried out before any evaluation label is read where the draft says so:
   - the six WOMD-specific points for items 9 and 10 (aggregation and bands; window numbering on the label-free superset; ledger format and the ranges of gates R and V; the count-matched variant shown beside item 5's U32; the cross-seed wrapper; the single read per seed);
   - the rules for seeds that fail the usability gate (section 7);
   - the state tables and readings for W1–W4, the three descriptive contrasts, the bias direction and item 12a;
   - the scoring rule for the forecasts (a 98.33% band computed only to score forecasts that were asked at that level);
   - item 11 as copied from draft v0.1.
3. The single read per seed (section 8, and point 6 of items 9–10). List every registered quantity (frozen registration items 1–8 and addendum items 9–15) that needs something a single in-memory pass per seed cannot supply: a second seed's labels-derived quantity inside the pass, a quantity that needs the eligibility filter before predictions are sealed, a table the cross-seed wrapper reads that would have to be written with fields the draft forbids writing.
4. The count-matched variant: the author overrode the previous review's suggestion ("report perturbation-only values") and restored the frozen text (side by side with U32 as defined in CL197 section 3 D). Is that consistent with the frozen noise-controls registration and its addenda, and is the stated difference from the nuPlan quantity (100 against 200 draws per window) the only one?
5. Sections 5 and 6 against the code: any arm whose description in v0.5 would produce a different value on some window from the delivered CL259 or CL290 code. Give file and line.
6. Readings: an outcome for which no reading applies, two readings apply, or a reading claims more than its contrast can show. Give a concrete numerical example for each you find.
7. Timing statements: every "written before / after X" and every time in the version table and the forecast table that you can check against the documents; flag any that cannot be true or cannot be established.
8. What a hostile referee would still say was chosen after seeing development-set results, beyond what the section "哪些内容是看到 nuPlan 开发集结果之后定的" already discloses.

## Output

Write `D:\Codex\2026-10-23\task-5\cl302_codex_review_addendum04_v0_5\REVIEW_CODEX_ADDENDUM04_v0_5.md` and print it in your reply with its SHA-256.

Numbered findings with severity (MUST-FIX: would change a result, a reading, the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage (section and line of v0.5), the evidence (`file:line`), and the smallest wording change that fixes it. Then the per-finding table for check 1; then what you checked and found correct, by section; then explicitly what you did not check. End with one line: either "No MUST-FIX finding" or the count of MUST-FIX findings. No praise, no summary of the draft, no proposals for new experiments. If a category has no finding, write "none found".
