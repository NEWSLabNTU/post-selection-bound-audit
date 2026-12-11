# Dispatch: independent review of specification CL307 v0.2 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote this specification, and not the one that reviewed v0.1). Paste only the text below the line.

---

You are asked to review a revised execution specification against the review of its previous version and the texts and code it rests on. You do not run anything, connect to anything, rewrite the specification or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration. All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Do not open result files (`results\`, `PER_WINDOW*`, `SUMMARY*`, scored tables, stand-in outputs) except header lines; of reports that contain results read only the passages the specification cites. Never read or list WOMD evaluation labels.

Under review, in `cl307_womd_independent_recomputation\`:
- `SPEC_CL307_v0_2.md` — `216156d7c7a46708aafde2a0fdadbde25d6a88dbdbd7d25705205844dfe4daab`
- `BOUND_FILES_CL307_v0_2.txt` — `d7ff5b1f76fb28a2ef5026a565dfb53932d084f32130b9e2d43948a70d10d819`
- `CHANGES_CL307_v0_1_to_v0_2.md` — `c2309e7a224e9ad24a7764f3ef37101aef43db309410a3c53d7bd4fa43c4e552`
- `NOTES_FOR_REVIEWER_CL307_v0_2.md` — `09dde1a3d56cc3d41299b765e853326eeb920e00574370f212f5f1833da68b33`
- `PROMPT_CL307_v0_2.md` — `dda5b79d463f295af2153dc38079ead74b67d550861afce2819cc1b329f0e472`

What it answers:
- the previous version `SPEC_CL307_v0_1.md` — `ff13d9c1b324c1d623e36267630a1615fb7edc22a3dba46b043bd4150cf7008d`
- its review `cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL307_v0_1.md` — `98d85438a4681ac4a8967a948ce6ff33037f87a969be01b547d04496e62d56f0`
- the dispatch for v0.2 `DISPATCH_CODEX_SPEC_CL307_v0_2.md` — `62822cf895f56ebc02959c6d736df0dc3e21af43aad7b3c4809e49716d2c97cc`
- the reviewer's rulings: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`; `cl311_rulings_after_cl309_and_round22\RULINGS_BY_REVIEWER_2026-11-19.md` — `5cf94975594e4d143c49ae6fe4e652b5f745ac37a8de6358f837d04d62e13903`; `cl318_rulings_resampling_round24_cl307\RULINGS_2026-11-19_1151_resampling_round24_cl307.md` (section 四 only; its SHA-256 is in the line below)
  that file's SHA-256: `935f69d8746984610c84d3d3cf23ade2985032005d7a5eb3ea0e76875e63921d`

Read as needed: every file listed in `BOUND_FILES_CL307_v0_2.txt`, in particular `cl298_womd_one_forward_port\CODE_FREEZE_CL298_v3.md`, `REPORT_CL298.md`, `SHA256SUMS_CL298.txt` and the v3 code; the governing draft `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md` — `6bb9a1f2a93d176fc1eb53b8bf70d34f26158594ff3121c9c4d4c8fd1a1b2084`; the frozen registration `cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md`.

## What to check

1. Each of the 11 findings of the v0.1 review: resolved, resolved in part, or resolved in a way that introduces a new problem. Answer per finding with the v0.2 line.
2. Text that is new in v0.2: any place where the executor would have to choose between two readings; any `file:line` citation that does not say what the specification claims; anything that cannot be carried out as written.
3. The binding to CL298 v3: is the comparison target fully identified (archive, members, config, the one completed run and which of its outputs), and can the observation hooks change any value the comparison reads.
4. The numerical contract (route (a), exact bit comparison): is every source of non-identical binary64 results between two independently written programs (casts, summation order, BLAS and threading, SVD sign and degenerate cases, batching) pinned, or else named as a hold. Name any comparison that, as written, would fail for a reason other than a real disagreement.
5. Label boundary and disk: can any WOMD evaluation label or quantity derived from one be reached; can any forbidden quantity (label coordinates, per-frame error vectors, quantiles of cells with at most 4 units) reach disk, including staging, temporary files, logs and failure paths.
6. Server safety: any step that could slow or endanger the training run on the same server, touch another user's process, write outside the task's own new directory, or continue past a failed check.
7. The reviewer's ruling in section 四 of the cl318 rulings (comparison target unchanged; no registration-level certification): is it consistent with v0.2 as written; does any v0.2 passage claim more.

## Output

Write `D:\Codex\2026-10-23\task-5\cl318_rulings_resampling_round24_cl307\REVIEW_CODEX_CL307_v0_2.md` and print it in your reply with its SHA-256. Numbered findings with severity (MUST-FIX: would change a result, a verdict or the label boundary, or cannot be carried out as written; SHOULD-FIX: an ambiguity that could be resolved two ways; NOTE), the passage, the evidence (`file:line`), and the smallest wording change that fixes it. Then the per-finding table for check 1; what you checked and found correct; explicitly what you did not check. End with one line: "No MUST-FIX finding" or the count. No praise, no summary of the specification, no proposals for new experiments.
