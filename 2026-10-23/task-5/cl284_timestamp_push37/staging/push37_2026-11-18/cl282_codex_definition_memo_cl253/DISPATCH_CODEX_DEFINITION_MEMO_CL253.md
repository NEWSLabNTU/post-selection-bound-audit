# Dispatch: Codex definition memo for the F0 arms of CL253 (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are asked to read code and write down, exactly, what it computes. No judgment of the research is wanted. The memo will be used as the written definition of an analysis that is about to be carried to a second dataset, so every statement in it must be something the code actually does, with the file and line where it does it.

Read these files and nothing else. For each, check the SHA-256 first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

1. `cl253_swap_information_final_and_cg_f1\code\cl253_run.py` — `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f`
2. `cl253_swap_information_final_and_cg_f1\code\cl253_core.py` — `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2`
3. `cl253_swap_information_final_and_cg_f1\code\cl245_run.py` — `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096`
4. `cl253_swap_information_final_and_cg_f1\code\cl245_core.py` — `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb`
5. `cl253_swap_information_final_and_cg_f1\code\cl244_core.py` — `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c`
6. `cl253_swap_information_final_and_cg_f1\code\cl243_core.py` — `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8`
7. `cl253_swap_information_final_and_cg_f1\code\cl248_core.py` — `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de`
8. `cl253_swap_information_final_and_cg_f1\code\cl240_core.py` — `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`
9. `cl162_policy_pipeline_code\code\cl162\core.py` — `44d0ecd497666e39da15241f794acdd37fc676ac73e54ea621d8b1ce041e1eca`
10. `cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_1.md` — `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`
11. `cl279_womd_analysis_port\SPEC_CL279_v1_1.md` — `cc7bb5639572b36140b1dd0602b940d95e26069f270a3d2dbe8988b9457556b7`

File 9 is the local copy of the policy-pipeline core that file 1 imports as `PC` (functions `agg3`, `grid_thresholds`, constant `SEL_TOL_MM`, class `Dev`); the copy on the server may be a later version, so for anything you take from file 9 say so. File 10 is the specification file 1 implements. File 11 is the new specification whose sections "基线修正 C-eval 的定义" and "调参时的聚合" claim to describe file 1.

Scope: only the three uses of the feature set F0 in section 3 (B) of file 1, namely the always-on correction C, the gated correction CG and the selection S, and the baseline they are measured against. Ignore F1, F3, votes, sections A, C2 and D, the section-1 regression checks, and all reporting code.

Write the memo in Chinese with these parts, each statement followed by `file:line`:

A. Windows and folds: which windows enter each step (all, replaceable only), how `allowed`, `elig` and the key sets K are built.
B. The baseline: how the stratified median table is fitted for a key set K (which windows, how the speed strata are cut, what happens with an empty stratum), which table is applied to which window, and how the baseline gain of a window is computed.
C. Residuals: the exact rule that picks the table used for the residual of window g under key set K, for the outer evaluation and for the inner hold-out.
D. The ridge model: inputs, targets, standardisation, intercept, penalty, which windows are in each fit, and which fit predicts which window in the outer and inner steps.
E. For each of C, CG and S separately: the score or increment formula for one window; the parameter grids; how inner candidates are evaluated (which windows, which aggregation, what counts as acting); the selection and tie rules; how the chosen parameters are applied to the outer fold. For S, state exactly how a swap is scored from the prediction and the stored swap outputs, what the threshold is compared with, and what the realised gain of the chosen swap is.
F. Totals: how the per-window total of each arm is formed from the baseline gain and the increment, and what is recorded for windows that do not act or are not replaceable.
G. Every place in A to F where a quantity specific to the first dataset enters (day, recording, city, three-level aggregation, a file of that dataset), with the line.
H. Check of file 11: for each sentence of the two named sections that the code contradicts or that omits something needed to reproduce the numbers, quote the sentence, give the line, and give the corrected wording. If a section is correct and complete, say so.

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Describe only what the code does. Where the code and file 10 differ, describe the code and note the difference in one line.
- If you cannot determine something from these files (for example because it is defined in a file you were not given), write "not determinable from the files given" and name the missing file. Do not guess.
- No recommendations, no new experiments, no comments on design, statistics or style.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- At most about 2,500 Chinese characters excluding quotations and line references.
- Write the memo to `D:\Codex\2026-10-23\task-5\cl282_codex_definition_memo_cl253\DEFINITION_MEMO_CL253_F0.md` and also print it in your reply.
