# Dispatch: Codex review of the CL279 specification v1.0 (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing one task specification and its task brief for logical defects before they are sent to an executor. The specification binds existing scripts, so you must read those scripts yourself and check every statement the specification makes about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

Documents under review:

1. `cl279_womd_analysis_port\SPEC_CL279_v1_0.md` — `847033cac6a67bfb916b7d20fd08f91ae2ebcc03a2b7d4f7f78542d5022216d6`
2. `cl279_womd_analysis_port\PROMPT_CL279_v1_0.md` — `87a0255975df88b47220afa2849fd33d61b39f39b28ea6862d758af98d043783`

Bound scripts and records:

3. `cl253_swap_information_final_and_cg_f1/code\cl253_run.py` — `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f`
4. `cl253_swap_information_final_and_cg_f1/code\cl253_core.py` — `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2`
5. `cl253_swap_information_final_and_cg_f1/code\cl245_run.py`, functions `features` and `i0_of` and the part of `run` that builds residuals and ridge predictions — `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096`
6. `cl253_swap_information_final_and_cg_f1/code\cl245_core.py` — `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb`
7. `cl253_swap_information_final_and_cg_f1/code\cl244_core.py` — `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c`
8. `cl253_swap_information_final_and_cg_f1/code\cl244_run.py`, function `load_env` only — `667a4efa702d9881910ef8a16e8c8def8113cd775e458ce90f3556516bef1702`
9. `cl253_swap_information_final_and_cg_f1/code\cl243_core.py` — `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8`
10. `cl253_swap_information_final_and_cg_f1/code\cl248_core.py` — `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de`
11. `cl253_swap_information_final_and_cg_f1/code\cl240_core.py` — `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`
12. `cl253_swap_information_final_and_cg_f1/code\config_real.json` — `b5aa34317069aff1b9d58fdd2899530bc2f9a0218c73a46589fceadcc03f5bff`
13. `cl253_swap_information_final_and_cg_f1/results\real\out\PER_WINDOW_s20261007.csv`, header line only, and `cl253_swap_information_final_and_cg_f1/results\real\out\SUMMARY.json`, the keys under `results.per_fold` only
14. `cl162_policy_pipeline_code\code\cl162\features_v1.py` — `aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5`
15. `cl131_post_seed2_tools\tools\cl131\cache_build.py` — `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3`
16. `cl250_womd_eval_ledger_forward\forward_cl250_r3.py` — `c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21` (what each ledger shard of the second dataset contains)
17. `cl250_womd_eval_ledger_forward\prepare_inputs_cl250.py` — `9265474637ccda3cdd702de644c0b7108b54938a7cdd481488cc7f194c738da4` (what each input-cache window of the second dataset contains)
18. `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_3_SKELETON.md`, sections 5 to 8 — `5305fcec716cddabd71233431f662a64f49ff5e2eceec75557888a812b76baf7` (the analyses the code must serve)

Context in five sentences. On a first dataset (nuPlan), task CL253 computed, for a frozen trajectory predictor, a speed-stratified median correction and three uses of a ridge prediction of the remaining residual from one-forward-pass features F0: an always-on correction C, a gated correction CG and a selection S among input swaps. The authors want the same computation on a second dataset (WOMD) whose evaluation ground truth has never been read and must not be read until a registration addendum is frozen. CL279 therefore builds the label-free inputs for WOMD (a fold table and the F0 features), ports the computation behind a dataset-independent core, proves the port by reproducing the delivered per-window results of CL253 on nuPlan, and runs the whole pipeline on WOMD with a stand-in truth made only from history. No comparator arms, placebo analyses or real WOMD truth are in scope. The second dataset has one window per scenario, scenario-equal weights and a scenario bootstrap instead of the day-level aggregation of the first.

Your job is to find places where following the documents literally would:

(a) call a function, variable, file, field or CSV column that does not exist in the bound scripts and records, or use one whose actual behaviour differs from what the specification says (feature columns and their order, which windows get which feature set, what a ledger shard and a cache window contain on the second dataset, where the selected parameters are stored);
(b) make the back-test unable to pass for a reason other than a porting error (for example a quantity in the reference files that depends on something outside the three F0 arms and their baseline, on run order, or on the F1/F3 parts that the specification leaves out), or able to pass while the WOMD path still computes something different (a part of the computation the back-test does not exercise);
(c) read, or require reading, any future frame of the second dataset's evaluation scenarios, or let the stand-in truth or the synthetic correction table depend on one;
(d) leave the executor with an ambiguity it would have to guess at (two reasonable readings that give different numbers), in particular in the fold rule, the bootstrap, the window set, zero extension, and what "the same computation" means for the nesting of folds when folds are scenarios instead of days;
(e) state a number, path or formula that contradicts the bound files;
(f) violate a constraint stated in the task brief itself.

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(f). For each: quote the sentence from the document, state the concrete failure it leads to (which line of which script, or which two readings), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX or OPTIONAL. If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra arms, extra tests, extra reports, extra logging or process steps that prevent no failure of types (a)–(f). Do not comment on whether the task is worth doing or on style. Do not restate what the documents already do correctly.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict CL279: sendable as is / sendable after MUST-FIX items / not sendable", and nothing after it.
- Answer in Chinese. At most about 1,200 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl280_codex_review_cl279\REVIEW_CODEX_CL279_v1_0.md` and also print it in your reply.
