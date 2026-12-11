# Dispatch: Codex review of the CL253 and CL254 specifications (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing two task specifications and their task briefs for logical defects before they are sent to executors. Both bind existing scripts, so you must read those scripts yourself and check every statement the specifications make about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs.

Documents under review (`D:\Codex\2026-10-23\task-5\`):

1. `cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_0.md` — `ac6cafd3d293efbf61f7fd9f1c6dd6b242ee7536b2310860a445d1a744c41c75`
2. `cl253_swap_information_final_and_cg_f1\PROMPT_CL253_swap_information_final_and_cg_f1.md` — `226ba7a8da5a2fb23ac4d025b37eb6f72f8f6940fca3b2058f9bd17144356a71`
3. `cl254_training_split_bias\SPEC_CL254_v1_0.md` — `344f06fa6beb0cbe0e69a2bbec111f6c895e90abdce1f017d075d8284954fdfb`
4. `cl254_training_split_bias\PROMPT_CL254_training_split_bias.md` — `ce76807033166e0c148169b75c21a5b048ee302a54ec7dcec18f9ae3a26cb8d3`

Bound scripts and records (read fully unless a range is given):

5. `cl248_forward_information\code\cl248_run.py` — `c599b5e18785f7e8388db6fb60b10148c2ea14ff4f5ceaf46cd8f209a011c4c9`
6. `cl248_forward_information\code\cl248_core.py` — `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de`
7. `cl248_forward_information\code\cl245_core.py` — `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb`
8. `cl248_forward_information\code\cl244_core.py` — `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c`
9. `cl248_forward_information\code\cl243_core.py` — `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8`
10. `cl248_forward_information\code\cl240_core.py` — `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`; and `cl248_forward_information\code\cl240_run.py`, lines 195–235 only — `59f038e09a86734fa70638f65eb3e9c5f9a0aa9003f74d1f13db55ddc20e10ad`
11. `cl247_bias_audit_native_rerank\code\cl247_core.py` — `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db`
12. `cl248_forward_information\SPEC_CL248_v1_1.md` — `c9493dc0c99b7f191237a95c8c70b8bba306663e6947d2b25d258519e8254db5` (the specification CL253 extends)
13. `cl131_post_seed2_tools\tools\cl131\cache_build.py`, lines 1–30 and 128–190 — `b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3`
14. `cl131_post_seed2_tools\tools\cl131\model_adapter.py` — `24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb`
15. `cl131_post_seed2_tools\tools\cl131\scoring.py`, the class `H5Truth` — `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231`
16. `cl179_ego_preprocessing_parity\REPORT_CL179.md`, section 1 only — `7f8f8375931d4c0b1150dc76abb52a3bbbab2b50943ced932e3b404a94b4e551`

Context in five sentences. A frozen trajectory predictor is audited on a development set; "selection" replaces one context agent and re-runs the predictor, "correction" shifts the output directly. Earlier tasks showed that a one-forward-pass correction by a speed-stratum median error table beats selection, and that features built from the swap forward passes add no clear information under a linear ridge model whose tuning was flawed. CL253 gives the swap forward passes three pre-specified uses (linear features with repaired tuning, voting over native modes, gating) and tests a one-forward-pass gated correction without fitting; its readings are fixed in section 6 before any result exists. CL254 measures, on the training split, the displacement distribution, the model's bias, and whether an error table fitted on the training split transfers to the development set. Development-set ground truth may be read only through `H5Truth` (which calls `check_split`), once per seed, and no feature, gate score, vote or tuning choice for a window may use that window's own ground truth or the ground truth of windows in its own outer fold.

Your job is to find places where following the documents literally would:

(a) call a function, variable, file or field that does not exist in the bound scripts, or use one whose actual behaviour differs from what the specification says it does;
(b) let ground truth leak into a feature, a gate score, a vote, a threshold or a tuning choice, or break the nesting of the five folds;
(c) leave the executor with an ambiguity it would have to guess at (two reasonable readings that give different numbers);
(d) make a pre-written reading in section 6 of either specification undefined, overlapping, or impossible to evaluate from the quantities the specification asks for;
(e) state a number or formula that is arithmetically wrong (for example a count of candidates, a threshold derived from another number, a sign of a correction);
(f) violate a constraint stated in the task briefs themselves (which server, which directories, GPU rule, what may be written to files).

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(f). For each: quote the sentence from the document, state the concrete failure it leads to (which line of which script, or which two readings), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX (the failure would actually occur, or a number would be wrong) or OPTIONAL (clearer, but nothing breaks). If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra arms, extra tests, extra reports, extra logging, extra robustness checks, or process steps that prevent no failure of types (a)–(f). Do not comment on whether the experiments are worth doing, on statistical power, on multiplicity, or on style. Do not restate what the documents already do correctly.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict CL253: sendable as is / sendable after MUST-FIX items / not sendable; Verdict CL254: sendable as is / sendable after MUST-FIX items / not sendable", and nothing after it.
- Answer in Chinese. At most about 1,200 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl255_codex_review_cl253_cl254\REVIEW_CODEX_CL253_CL254.md` and also print it in your reply.
