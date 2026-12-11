# Dispatch: independent review of specification CL308 v0.1 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote this specification). Paste only the text below the line.

---

You are asked to review a draft execution specification against the texts and code it rests on. You do not run anything, connect to anything, rewrite the specification or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables) except header lines; of reports that contain results read only passages the specification cites. Never read or list WOMD evaluation labels.

Under review, in `cl308_womd_noise_controls_presealing\`:
- `SPEC_CL308_v0_1.md` — `5778a48b7640132c7685e7bf27692282b541493715c0ae9ff741301d517c1c5a`
- `NOTES_FOR_REVIEWER_CL308.md` — `7eb8826f1794ef4611258745ee30ceb0fa129445c03588212f5d4da9d7c2061a`
- `BOUND_FILES_CL308.txt` — `f8120f95434c94d7ee0d1b49e1dafbf0271babc6fd626cace54ce79a6dca745d`
- the dispatch it answers: `DISPATCH_CODEX_WRITE_SPEC_CL308.md` — `99ebe09545069e0ab0b7488514e2660e8c2c89f019b947ecf135b4bf7344ef73`
- the reviewer's rulings on its open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`

Read as needed: every file listed in `BOUND_FILES_CL308.txt`; the frozen registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`; the draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_7.md` — `aa154de8a9186b124015d4f5fc2851d733e83b99b4ae709f3ae02e9563693836`; the frozen noise-controls registration and its two addenda in `cl275_noise_controls_v0_2\`; `cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md`.

## What to check

1. Every requirement of the dispatch: met, met in part, or missing. Answer per numbered requirement with the specification line.
2. Every `file:line` citation: does the cited line say what the specification claims. List each mismatch.
3. Label boundary: can any WOMD evaluation label, or any quantity derived from one, be read, listed or reached by a step of this specification before the point at which the draft allows it; can any forbidden quantity (label coordinates, per-frame error vectors, quantiles of cells with at most 4 units) reach disk, including staging and temporary directories.
4. Choices: any place where the executor would have to choose between two readings, or where an outcome is left to be decided after results are seen. Give the two readings and what each changes.
5. Whether the reviewer's rulings are implementable as written, consistent with the frozen texts, and consistent with each other; say so explicitly where you disagree, with evidence.
6. Server safety: any step that could slow or endanger the training run on the same server, touch another user's process, write outside the task's own new directory, fill the SSD, or continue past a failed check.
7. Against the frozen noise-controls registration and its addendum 01: each of the eight pre-label checks, the random streams, the draw order, the batching of positive-amplitude forwards and the arithmetic of the displacement: identical, or changed, and if changed whether the draft v0.7 authorises the change. The forward count and storage estimate: recompute them from the delivered action counts and say whether the 26–29 hour figure follows. Whether what is sealed is sufficient for the later single read per seed to score N1, N1b and both N2 ledgers without regenerating anything, and whether sealing two seeds before the third leaves any way for the third seed to be produced by different code. Compare with `cl286_noise_controls_execution\SPEC_CL286_v0_3.md` and its supplement 01: any safeguard of the nuPlan specification that was dropped without a stated reason.

## Output

Write `D:\Codex\2026-10-23\task-5\cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL308_v0_1.md` and print it in your reply with its SHA-256. Numbered findings with severity (MUST-FIX: would change a result, a reading or the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage, the evidence (`file:line`), and the smallest wording change that fixes it. Then the per-requirement table for check 1; what you checked and found correct; explicitly what you did not check. End with one line: "No MUST-FIX finding" or the count. No praise, no summary of the specification, no proposals for new experiments.
