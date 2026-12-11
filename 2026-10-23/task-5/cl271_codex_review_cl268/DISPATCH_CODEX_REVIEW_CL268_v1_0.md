# Dispatch: Codex review of the CL268 specification v1.0 (fresh session)

Open a fresh Codex session. Paste only the text below the line.

---

You are reviewing one task specification and its task brief for logical defects before they are sent to an executor. The specification binds existing scripts, so you must read those scripts yourself and check every statement the specification makes about them.

Read these files, in this order, and nothing else. For each file with a SHA-256 given, check it first and stop if it differs. All paths are under `D:\Codex\2026-10-23\task-5\`.

Documents under review:

1. `cl268_womd_training_ego_bias\SPEC_CL268_v1_0.md` — `ad93ac850cf5b96da3b0a628077d616adea2d3fcd6e0af34f70088c93983f9bc`
2. `cl268_womd_training_ego_bias\PROMPT_CL268_v1_0.md` — `fd58154f0034d244f1571a2455dc32f2c77a6f3551954724919e00dd9086a837`

Bound scripts and records:

3. `cl254_training_split_bias\code\cl254_train.py` — `3a64d931162a7516dc5fbe8b340863501ee5ac13b2cc2335d3785e27376b6cf3`
4. `cl254_training_split_bias\code\cl254_core.py` — `e1457b229ba90e058362e79421c04207270e4c36fcec9d8fe7c874f270171ec0`
5. `cl254_training_split_bias\code\cl247_core.py` — `4234d407a9d2a1a5632e5a5c21efb92f440e7ce5d563216a3a700adf1b65a4db`
6. `cl254_training_split_bias\code\cl240_core.py` — `00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40`
7. `cl254_training_split_bias\SPEC_CL254_v1_1.md`, section 1 only — `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb` (the definitions CL268 reuses)
8. `cl250_womd_eval_ledger_forward\forward_cl250_r3.py` — `c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21` (how WOMD checkpoints are loaded)
9. `cl131_post_seed2_tools\tools\cl131\model_adapter.py` and `cache_build.py` (function `ego_features` and `build_window` lines 160–190 only) — hashes in `cl268_womd_training_ego_bias\SHA256SUMS_BOUND.txt`
10. `cl211_womd_train_repilot\convert_training_pilot.py` (how each training scenario's ego id was recorded at conversion)
11. `cl213_womd_training\config_actual_20261006.json`, field `train_roots` only — `5650fa23968fdf334a376f26ccf08363070a80d288702a6ef634734302df44e8`

Context in five sentences. A trajectory predictor was trained on a second dataset (WOMD) with three seeds; its evaluation ground truth has not been read. Before it is read, the authors need, from the training set only, per-record errors of the model on ego-centred training records, so that a bias table can later be fitted without evaluation labels. CL268 computes these per-record quantities with code written for the first dataset (CL254) and stores them on the server. All error and displacement numbers are sealed: neither the executor nor the authors may see them until a registration addendum is frozen, because that addendum contains predictions about them. Only counts, the distribution of current speed and two yes/no checks may be reported.

Your job is to find places where following the documents literally would:

(a) call a function, variable, file or field that does not exist in the bound scripts, or use one whose actual behaviour differs from what the specification says it does (including field names and shapes of the training H5 records as `cl254_train.py` reads them, and the way `forward_cl250_r3.py` builds `bound`);
(b) let a sealed quantity reach a report, a log, standard output, an exception message, a test output or the local machine; or make a reportable quantity reveal a sealed one (check the two yes/no checks, the position check and the speed profile);
(c) touch evaluation data, or use a state of any object at frame 21 or later other than the ego record's own training future;
(d) leave the executor with an ambiguity it would have to guess at (two reasonable readings that give different records or different numbers), in particular in the rule that identifies ego records and in the order of rows;
(e) state a number, path or formula that contradicts the bound files;
(f) violate a constraint stated in the task brief itself.

Rules:

- Do not open, list or search any other file or folder. Do not run code or commands other than reading those files, computing the SHA-256 values, and writing your answer. Do not connect to any server.
- Report only defects of types (a)–(f). For each: quote the sentence from the document, state the concrete failure it leads to (which line of which script, or which two readings), and give the replacement wording. One defect per item.
- Mark each item MUST-FIX (the failure would actually occur, or a sealed number would leak) or OPTIONAL (clearer, but nothing breaks). If you cannot name the concrete failure, do not list the item.
- Do not propose new experiments, extra tests, extra reports, extra logging, extra robustness checks, or process steps that prevent no failure of types (a)–(f). Do not comment on whether the task is worth doing or on style. Do not restate what the documents already do correctly.
- Do not use any workflow skill, sub-agent or multi-agent orchestration.
- If you find no defect of some type, write "none" for that type.
- End with one line: "Verdict CL268: sendable as is / sendable after MUST-FIX items / not sendable", and nothing after it.
- Answer in Chinese. At most about 1,000 Chinese characters excluding quotations.
- Write your answer to `D:\Codex\2026-10-23\task-5\cl271_codex_review_cl268\REVIEW_CODEX_CL268_v1_0.md` and also print it in your reply.
