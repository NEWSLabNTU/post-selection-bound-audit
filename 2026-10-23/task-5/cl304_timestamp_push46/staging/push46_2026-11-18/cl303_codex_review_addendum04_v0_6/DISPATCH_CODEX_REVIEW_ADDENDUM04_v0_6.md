# Dispatch: independent review of addendum 04 draft v0.6 (Codex, fresh session)

Open a fresh Codex session (not one that wrote or reviewed any earlier version). Paste only the text below the line.

---

You are asked to review a registration draft that will later be frozen. Freezing fixes arms, endpoints, readings and predictions for a second dataset whose evaluation labels have not been read. You do not run anything, connect to anything, rewrite the draft or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Read nothing else. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`) except header lines; of reports that contain results read only the passages the draft cites. Do not connect to any server; run no code other than computing SHA-256 values.

Under review:
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_6.md` — `99eabdd3b85ea81eb6a59774a0c870c882c5293f39422b0296bcfdf77f6249f2`

What changed and why:
- the previous draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_5.md` — `4e078a7102cd19964ac69274026588f3c92991f28f666e9c384901549cf85448`
- the review of it `cl302_codex_review_addendum04_v0_5\REVIEW_CODEX_ADDENDUM04_v0_5.md` — `b6e9edbdbaa4d48f3fde32ebfb227e03da234bf0a146ad2df586686305758fde`
- the author's handling of that review `cl302_codex_review_addendum04_v0_5\RULINGS_BY_REVIEWER_ON_CODEX_REVIEW_ADDENDUM04_v0_5.md` — `e27d39b94cdfa4fe73b587f12e8fe73ec7b1336c18ef0340e2be7c8ff6deeae7`
- the user's rulings in `cl265_womd_addendum04\` (the four `RULINGS_2026-11-18_*.md` files)

What the draft rests on:
- `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`, with `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md`
- the earlier drafts v0.1 (`cl236_followup_registration_drafts\`), v0.2, v0.3, v0.4 (`cl265_womd_addendum04\`)
- `cl197_womd_probe_stage1\PROMPT_CL197_womd_probe_stage1.md` (section 3 only)
- `cl189_cross_seed_wrappers\` (the two wrapper scripts `wrap_cl168.py`, `wrap_cl176.py` and any specification in that folder; no result files)
- `cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md`
- `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md`, `CODE_FREEZE_CL259.md` and every `.py` in its `code\` folder
- `cl290_own_swap_override\DESIGN_CL290_v0_1.md`, `part1\code\cl290_run.py`, `part1\code\cl290_core.py`
- `cl279_womd_analysis_port\SPEC_CL279_v1_1.md`, `PROMPT_CL279_SUPPLEMENT_01.md` and every file in `port\`
- `cl297_external_view_round21\PACKET_ROUND21_v1.md` (question 7 only)

## What to check

1. Each of the 13 findings of the previous review: resolved, resolved in part, or resolved in a way that introduces a new problem. Answer per finding, with the v0.6 line.
2. The edits made for v0.6 (listed under "v0.6 相对 v0.5 的改动"): does any of them contradict a frozen document, another passage of the draft, or the delivered code? In particular: the list of what a seed's process may write for cross-seed use; the scope of the superset numbering; the list of quantities with and without bands and the small-cell rule; the rules for zero, one and two passing seeds read against every reading and every forecast row; the supports of numerator and denominator in item 12a against `cl253_run.py`; the added rules of item 11.
3. The draft now defers three things to execution specifications that must exist before freezing (the WOMD ports of the two cross-seed wrappers; the ordering of the final window set and the window ordinals of frozen items 4, 5 and 8 and the bootstrap row order; the single-read entry point). For each, state exactly what the specification must fix so that nothing in the registered analysis is left to a choice made after labels are read. From `wrap_cl168.py` and `wrap_cl176.py`, list every input field each wrapper reads and say whether any of them is a quantity the draft forbids writing.
4. Walk the whole draft once for each of these situations and report any passage that then has no applicable rule or two conflicting ones: three seeds pass; exactly two pass; exactly one passes; none passes; a donor pool is empty for some windows; the high-speed cell is empty for one seed; a descriptive contrast has a missing band; an endpoint is NA.
5. Sections 5 and 6: confirm or refute that no arm description differs from the delivered CL259 or CL290 code on any window (the previous review found none).
6. Timing statements and the disclosure of what was chosen after development-set results: anything that cannot be true, cannot be established, or is still missing.

## Output

Write `D:\Codex\2026-10-23\task-5\cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md` and print it in your reply with its SHA-256.

Numbered findings with severity (MUST-FIX: would change a result, a reading, the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage (section and line of v0.6), the evidence (`file:line`), and the smallest wording change that fixes it. For each MUST-FIX say whether it has to be fixed in this draft or can only be fixed in one of the three execution specifications. Then the per-finding table for check 1; then what you checked and found correct, by section; then explicitly what you did not check. End with one line: either "No MUST-FIX finding" or the count of MUST-FIX findings. No praise, no summary of the draft, no proposals for new experiments. If a category has no finding, write "none found".
