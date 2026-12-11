# Dispatch: independent review of specification CL306 v0.1 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote this specification). Paste only the text below the line.

---

You are asked to review a draft execution specification against the texts and code it rests on. You do not run anything, connect to anything, rewrite the specification or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables) except header lines; of reports that contain results read only passages the specification cites. Never read or list WOMD evaluation labels.

Under review, in `cl306_womd_wrapper_port_and_window_order\`:
- `SPEC_CL306_v0_1.md` — `b1847216248fa9a99697cf617ffb7f982a4e21aaff5bc0d3420fdbad315ade81`
- `NOTES_FOR_REVIEWER_CL306.md` — `dbe36a88b64a5be1aa57d8219da6545b29dc72ec32973f05d429504ee21e3228`
- `BOUND_FILES_CL306.txt` — `cddbc53fc7d41f0099fa6fa9778f6ba69e9521d98a374fc387d7a7c4cbc2fd20`
- the dispatch it answers: `DISPATCH_CODEX_WRITE_SPEC_CL306.md` — `769c5953698075f4922e9b242d615d2ec2212a96f2427f39a6c4b68b76c7b8c8`
- the reviewer's rulings on its open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`

Read as needed: every file listed in `BOUND_FILES_CL306.txt`; the frozen registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`; the draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_7.md` — `aa154de8a9186b124015d4f5fc2851d733e83b99b4ae709f3ae02e9563693836`; the frozen noise-controls registration and its two addenda in `cl275_noise_controls_v0_2\`; `cl303_codex_review_addendum04_v0_6\REVIEW_CODEX_ADDENDUM04_v0_6.md`.

## What to check

1. Every requirement of the dispatch: met, met in part, or missing. Answer per numbered requirement with the specification line.
2. Every `file:line` citation: does the cited line say what the specification claims. List each mismatch.
3. Label boundary: can any WOMD evaluation label, or any quantity derived from one, be read, listed or reached by a step of this specification before the point at which the draft allows it; can any forbidden quantity (label coordinates, per-frame error vectors, quantiles of cells with at most 4 units) reach disk, including staging and temporary directories.
4. Choices: any place where the executor would have to choose between two readings, or where an outcome is left to be decided after results are seen. Give the two readings and what each changes.
5. Whether the reviewer's rulings are implementable as written, consistent with the frozen texts, and consistent with each other; say so explicitly where you disagree, with evidence.
6. Server safety: any step that could slow or endanger the training run on the same server, touch another user's process, write outside the task's own new directory, fill the SSD, or continue past a failed check.
7. The transitive field inventory of both wrappers and of the original programs they call: is any consumed field missing from it; is any listed WOMD producer unable to supply its field. The window order: verify from the CL196, CL197 and CL250 sources, independently of the specification, that "filter, then renumber in ascending stored superset index" is the order the frozen items 4, 5 and 8 and the bootstrap must use, and that it agrees with the ruling of 2026-11-17 23:26. The threshold rule in ruling 1: is the fallback complete for three, two, one and zero passing seeds, and does any registered N2 quantity depend on it.

## Output

Write `D:\Codex\2026-10-23\task-5\cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL306_v0_1.md` and print it in your reply with its SHA-256. Numbered findings with severity (MUST-FIX: would change a result, a reading or the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage, the evidence (`file:line`), and the smallest wording change that fixes it. Then the per-requirement table for check 1; what you checked and found correct; explicitly what you did not check. End with one line: "No MUST-FIX finding" or the count. No praise, no summary of the specification, no proposals for new experiments.
