# Dispatch: Codex review of the CL259 specification v1.1 (fresh session; replaces the v1.0 dispatch)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing one task specification and its task brief for logical defects before they are sent to an executor. The specification binds existing scripts, so you must read those scripts yourself and check every statement the specification makes about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

Documents under review:

1. `cl259_direction_prior_selection_controls\SPEC_CL259_v1_1.md` — `136b30f839db3b864ed353f4be23e3a87cb6a10910aa0bc44504c67754dce9be`
2. `cl259_direction_prior_selection_controls\PROMPT_CL259_v1_1.md` — `29ea27737d0dbf1adcd69f3763b2f1212a4a75ac48e964594a36f37b82e9d10d`

Bound scripts and records:

3. `cl253_swap_information_final_and_cg_f1\code\cl253_run.py` — `d3890adef2f7920abf4160db68b0e9a3bf1f93316ce10233e5ca29b55490205f`
4. `cl253_swap_information_final_and_cg_f1\code\cl253_core.py` — `e04ffb3f232609ebbd24c65346b313816028de9789edaed4accb54ccb8e0b9b2`
5. `cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_1.md` — `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154` (the specification CL259 extends)
6. `cl253_swap_information_final_and_cg_f1\code\cl248_core.py` — `2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de`
7. `cl253_swap_information_final_and_cg_f1\code\cl244_core.py` — `97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c`
8. `cl253_swap_information_final_and_cg_f1\code\cl243_core.py` — `5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8`
9. `cl253_swap_information_final_and_cg_f1\code\cl245_core.py` — `d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb`
10. `cl253_swap_information_final_and_cg_f1\code\cl245_run.py`, lines 300–400 only — `8619be90f12af7eee460009605e424b8761cacce2ed049e4eb45ffbe9be2b096`
11. `cl253_swap_information_final_and_cg_f1\code\cl247_core.py` — `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db`
12. `cl253_swap_information_final_and_cg_f1\code\cl240_core.py` — `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`

Context in five sentences. A frozen trajectory predictor is audited on a development set; "selection" (S) replaces one context agent, re-runs the predictor and takes the stored output of the best-scored swap, while "correction" shifts the output directly. A ridge model predicts the residual error r of a bias-corrected baseline from one-forward-pass features (F0); the prediction r̂ can be used for an always-on correction (C), a gated correction (CG) or as the prior for selection (S). In the previous task (CL253), with every use tuning its own parameters, S(F0) gained much more than C(F0) and CG(F0). CL259 asks whether one-forward corrections that use the same r̂ with a bounded step, a projection or a sign step (N1–N6) can match S(F0), whether selection still works with another window's swap menu, another window's prediction or a random subset of swaps, whether it gains more with a larger or direction-only prior, and how much a cheap action set keeps; its readings are fixed in section 6 before any result exists. Development-set ground truth may be read only through `H5Truth` (which calls `check_split`), once per seed, and no direction field, gate score or tuning choice for a window may use that window's own ground truth or the ground truth of windows in its own outer fold.

Your job is to find places where following the documents literally would:

(a) call a function, variable, file or field that does not exist in the bound scripts, or use one whose actual behaviour differs from what the specification says it does;
(b) let ground truth leak into a direction field, a gate score, a threshold or a tuning choice, or break the nesting of the five folds (N6 fits a principal axis and a step size on training residuals: check that its exclusion sets are the ones the ridge fit uses);
(c) leave the executor with an ambiguity it would have to guess at (two reasonable readings that give different numbers);
(d) make a pre-written reading in section 6 undefined, overlapping, or impossible to evaluate from the quantities the specification asks for;
(e) state a number or formula that is arithmetically wrong (for example a count of forward passes, the sign of a correction, a normalisation that does not give the stated step size, a limit that the direction-only score does not actually equal);
(f) violate a constraint stated in the task brief itself.

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(f). For each: quote the sentence from the document, state the concrete failure it leads to (which line of which script, or which two readings), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX (the failure would actually occur, or a number would be wrong) or OPTIONAL (clearer, but nothing breaks). If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra arms, extra tests, extra reports, extra logging, extra robustness checks, or process steps that prevent no failure of types (a)–(f). Do not comment on whether the experiment is worth doing, on statistical power, on multiplicity, or on style. Do not restate what the documents already do correctly.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict CL259: sendable as is / sendable after MUST-FIX items / not sendable", and nothing after it.
- Answer in Chinese. At most about 1,000 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl260_codex_review_cl259\REVIEW_CODEX_CL259_v1_1.md` and also print it in your reply.
