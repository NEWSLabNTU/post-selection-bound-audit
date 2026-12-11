# Dispatch: independent review of specification CL307 v0.1 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote this specification). Paste only the text below the line.

---

You are asked to review a draft execution specification against the texts and code it rests on. You do not run anything, connect to anything, rewrite the specification or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables) except header lines; of reports that contain results read only passages the specification cites. Never read or list WOMD evaluation labels.

Under review, in `cl307_womd_independent_recomputation\`:
- `SPEC_CL307_v0_1.md` — `ff13d9c1b324c1d623e36267630a1615fb7edc22a3dba46b043bd4150cf7008d`
- `NOTES_FOR_REVIEWER_CL307.md` — `c0cd2143a646fdd50df387869d9954da9fe0eee1340123b9ad96f84692bb8aaa`
- `BOUND_FILES_CL307.txt` — `66180c85a91f980e051443418eda65f8c1826f38fb4f49b39831cb76877a38e5`
- the dispatch it answers: `DISPATCH_CODEX_WRITE_SPEC_CL307.md` — `028b4fdae4c3a8437468cb358277f6a8b0acd1b0b7d25579335ac30736235448`
- the reviewer's rulings on its open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`

Read as needed: every file listed in `BOUND_FILES_CL307.txt`; the frozen registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`; the draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_7.md` — `aa154de8a9186b124015d4f5fc2851d733e83b99b4ae709f3ae02e9563693836`; the frozen noise-controls registration and its two addenda in `cl275_noise_controls_v0_2\`; `cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md`.

## What to check

1. Every requirement of the dispatch: met, met in part, or missing. Answer per numbered requirement with the specification line.
2. Every `file:line` citation: does the cited line say what the specification claims. List each mismatch.
3. Label boundary: can any WOMD evaluation label, or any quantity derived from one, be read, listed or reached by a step of this specification before the point at which the draft allows it; can any forbidden quantity (label coordinates, per-frame error vectors, quantiles of cells with at most 4 units) reach disk, including staging and temporary directories.
4. Choices: any place where the executor would have to choose between two readings, or where an outcome is left to be decided after results are seen. Give the two readings and what each changes.
5. Whether the reviewer's rulings are implementable as written, consistent with the frozen texts, and consistent with each other; say so explicitly where you disagree, with evidence.
6. Server safety: any step that could slow or endanger the training run on the same server, touch another user's process, write outside the task's own new directory, fill the SSD, or continue past a failed check.
7. Independence: list every input, function, constant or intermediate file that the recomputation shares with the code under test, and for each say whether an error in it would make both sides agree while being wrong. For each of the four groups of uncovered WOMD-only paths in `cl298_womd_one_forward_port\SPEC_CL298_v0_2.md` section 7, state whether the specified comparison would fail if that path were wrong, and give a concrete fault the check would NOT detect, if one exists. Is the sample rule fixed without reference to any output, and are 45 scenes per seed enough to reach every speed stratum, fold, donor case and forced-off case the arms distinguish. Is exact binary64 equality attainable for independently written code (order of summation, BLAS, SVD sign), and if not, which comparisons need a stated tolerance.

## Output

Write `D:\Codex\2026-10-23\task-5\cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL307_v0_1.md` and print it in your reply with its SHA-256. Numbered findings with severity (MUST-FIX: would change a result, a reading or the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage, the evidence (`file:line`), and the smallest wording change that fixes it. Then the per-requirement table for check 1; what you checked and found correct; explicitly what you did not check. End with one line: "No MUST-FIX finding" or the count. No praise, no summary of the specification, no proposals for new experiments.
