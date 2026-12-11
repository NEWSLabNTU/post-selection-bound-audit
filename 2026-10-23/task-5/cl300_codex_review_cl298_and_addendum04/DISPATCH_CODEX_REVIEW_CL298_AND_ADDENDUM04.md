# Dispatch: independent review of the CL298 specification v0.1 and of addendum 04 draft v0.4 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote the CL298 specification). Paste only the text below the line.

---

You are asked to review two documents against the definitions and scripts they rest on. You do not run anything, connect to anything, rewrite the documents or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Read nothing else. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`) except header lines; of reports that contain results read only the passages a document under review cites. Do not connect to any server; run no code other than computing SHA-256 values.

Document 1, under review (in `cl298_womd_one_forward_port\`):
- `SPEC_CL298_v0_1.md` — `287e9a6273f7feda3076fa704bed1a74db8040d86ad8b39b3d69ceda88d1ad46`
- `PROMPT_CL298_v0_1.md` — `7aae0ead273eca82f7629d3ab6fb3442e7c219ca48c4ad133f82826c97cb6474`
- `BOUND_FILES_CL298.txt` — `f3206f07ae8bd6d4c29625fda59d4028a4a70b38d0e986db4ad8c038a626d29b`
- `NOTES_FOR_REVIEWER_CL298.md` — `fd3c2c29c466318059834b05195447830f0528ecdc6009dfda73b48134753572`
- the reviewer's rulings on its six open points: `cl300_codex_review_cl298_and_addendum04\RULINGS_BY_REVIEWER_CL298_v0_1.md` — `a21a5ff28bbe3915e3f10c1bea5a1583fcb5809c7481bb1c68e6feec165fa160`

Document 2, under review:
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_4.md` — `51b3525449b7b16414096f47327f36f8d1a9604ef62cb92d57f76d66ba9f44cf` (a registration draft: arms, endpoints, readings and predictions for a second dataset whose evaluation labels have not been read)

What they rest on:
- `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` — `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`
- `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md` — `5305fcec716cddabd71233431f662a64f49ff5e2eceec75557888a812b76baf7`, and the two rulings files `RULINGS_2026-11-18_1202_baseline_and_sealing.md` and `RULINGS_2026-11-18_2152_endpoints_after_cl290.md` in the same folder
- `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`, with `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` and `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md`
- `cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md` — `08a7952389460b127dbbcc46b84dbcdf0b567b3d187305b47a3cdf404f98f2d7`
- `cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` and every `.py` in its `code\` folder
- `cl290_own_swap_override\DESIGN_CL290_v0_1.md`, `SPEC_CL290_PART1_v0_1.md`, `SUPPLEMENT_01_CL290_PART1.md`, `part1\CODE_FREEZE_CL290_PART1.md` and the code files it lists
- `cl279_womd_analysis_port\SPEC_CL279_v1_1.md`, `PROMPT_CL279_SUPPLEMENT_01.md` and every file in `port\`
- any other file listed in `BOUND_FILES_CL298.txt`

## What to check

Part 1: the CL298 specification.
1. Each new arm (N1–N6, S_donor, M1, M2, N6-1se) against the definition in addendum section 6 and against the code of CL259 and CL290: inputs, exclusion sets, tuning grid, tie rule, what is reused and what is new. Report any place where the ported arm could differ from the delivered nuPlan arm on some window, with the file and line that shows it.
2. The back-test: for each arm, do the reference columns exist with the stated names, is the comparison exact, are the chosen per-fold parameters compared, and can the back-test pass while the WOMD path is wrong (a branch that only the WOMD adapter takes and no test covers)? List every such branch.
3. The WOMD adapter: what replaces vehicle-day in donor pools, aggregation and bootstrap; whether any reused function silently assumes several windows per day, a recording level, or nuPlan identifiers.
4. N6-1se: is the definition implementable without ambiguity; give a small numerical example in which two reasonable readings of the definition choose different thresholds, if one exists.
5. Label boundary: can any development or evaluation label reach a score, gate, menu or parameter choice other than through the nested inner-holdout tuning; is any WOMD evaluation label read or any code path that reads one specified.
6. Every `file:line` reference: does the cited line say what the specification claims. List each mismatch.
7. Whether the six rulings are consistent with the specification and with each other.

Part 2: addendum 04 draft v0.4.
8. Internal consistency: endpoints, roles, interval level, readings and the table of predictions against the two rulings files; anything still written for three endpoints or 98.33%.
9. Section 5 and 6 against the definition memo and the CL259 and CL290 specifications: any definition that differs from what was run on nuPlan without the draft saying so (the reviewer has already found two: the handling of a stratum empty at both levels, and the unit of the axis normalisation in N6).
10. Sections 1–3 against the noise-controls registration and its addenda: do the five WOMD-specific changes leave any registered quantity, random stream or reading undefined on WOMD (for example the window numbering before the final window set is known, or the comparison that has no counterpart there)?
11. The readings of W1–W4 and of the descriptive arms: an outcome for which no reading applies, two readings apply, or a reading claims more than its contrast can show. Give a concrete numerical example for each.
12. Honesty of timing: every statement of the form "written before / after result X" that you can check against the SHAs and times given in the documents; flag any that cannot be true.
13. What a hostile referee would say is still chosen after seeing development-set results, beyond what the draft already discloses.

## Output

Write two files in `D:\Codex\2026-10-23\task-5\cl300_codex_review_cl298_and_addendum04\` and print both in your reply with their SHA-256:
- `REVIEW_CODEX_CL298_v0_1.md` (part 1)
- `REVIEW_CODEX_ADDENDUM04_v0_4.md` (part 2)

In each: numbered findings with severity (MUST-FIX: would change a result, a reading or the label boundary; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage (section and line), the evidence (`file:line`), and the smallest wording change that fixes it. Then what you checked and found correct, by section, and explicitly what you did not check. No praise, no summary of the documents, no proposals for new experiments. If a category has no finding, write "none found".
