# Dispatch: Codex revises the execution specification for the noise controls to v0.2 (CL286)

Use the Codex session that wrote v0.1 if it is still open; otherwise open a fresh session. Paste only the text below the line.

---

You wrote `SPEC_CL286_v0_1.md` and `PROMPT_CL286_v0_1.md`. The seven open questions you raised have been settled, and the set of pre-truth checks has been replaced by a frozen addendum to the registration. Revise both documents to v0.2. As before you write documents only: you do not run anything, connect to anything, or write analysis code.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs.

1. `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`. This is binding. Where it and your v0.1 differ, it wins.
2. `cl286_noise_controls_execution\REVIEW_BY_REVIEWER_CL286_v0_1_REV2.md` — `38da5967da52bbd804f19a20f4fcc6c7e46e61f187fdd1b21705e8758d3dad6b`. The reviewer's answers to Q1–Q7 and the seven requirements for v0.2. An older review file in the same folder (`REVIEW_BY_REVIEWER_CL286_v0_1.md`) is superseded; do not use it.
3. `cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79` (unchanged).
4. Your own four v0.1 files in `cl286_noise_controls_execution\`, and `DISPATCH_CODEX_WRITE_SPEC_CL286.md` (`e5006265ad4748235b7920ccd2c33b284d3dc2f6a8cc4c4a0818fcc353f6b042`) in the same folder: its reading list, hard constraints and "your own rules" all still apply, with the two exceptions stated next.
5. The scripts and records named in that dispatch's reading list, as far as you need them again to write the eight checks against the real code paths.

Two sentences of the first dispatch are withdrawn because they were stricter than the project's rule and caused Q1 and Q2: "only gains and aggregates are [written]" and the limit of one truth read per perturbed ledger. The rule that replaces them is item 6 of the addendum.

You may read nothing else. Do not search the disk, do not open result files of any experiment, do not connect to any server, do not run code other than computing SHA-256 values.

## What to write

In `D:\Codex\2026-10-23\task-5\cl286_noise_controls_execution\` (keep the v0.1 files unchanged):

1. `SPEC_CL286_v0_2.md` — the full specification, not a patch. Apply the seven requirements of the review file exactly. Sections that the requirements do not touch stay word for word as in v0.1.
2. `PROMPT_CL286_v0_2.md` — the brief for the executor, updated to match.
3. `BOUND_FILES_CL286_v0_2.txt` — the bound files with SHA-256; add the addendum.
4. `CHANGES_CL286_v0_1_to_v0_2.md` — every changed passage: section, old wording in one line, new wording in one line, and which requirement or which item of the addendum it rests on. The reviewer will check v0.2 against this list, so a change that is not listed counts as an error.
5. `NOTES_FOR_REVIEWER_CL286_v0_2.md` — anything you could not settle. If an item of the addendum cannot be done as written or does not match a script, do not rewrite it: list it as an open question with the file and line where it fails.

## Points that need care

- Each of the eight checks (P, T, U, K, R, V, the pseudo-truth test of the scoring code, the sealing of prediction hashes) becomes one gate in the specification with: inputs, procedure, pass criterion, the record file it writes, and where execution stops if it fails. None of them reads truth. All of them pass before the code is frozen.
- For T and U the "independent" computation must be separately written code that does not call the production functions that draw the vectors, compute the shift or build the tensors. Say in the specification which production functions are meant (file and line), so the executor cannot satisfy the check by calling them.
- For R, state how the executor shows that N1 and N1b share the batching and storage code path if R is to be run only once per seed; if that cannot be shown from the design, R is run for both.
- Give the zero-amplitude workload (rows and batches for R and V, per seed and in total) next to the positive-amplitude rows, derived from the same counts you used in v0.1; show the arithmetic.
- State the order of the gates and which need a GPU (R, V) and which need only the caches and ledgers.
- Truth reads: 3 + 12 = 15, each with its own access-log entry; add the entry type for the descriptive tables.
- Nothing may change a definition, an amplitude, a random stream, a threshold or a reading of the registration. Do not add tests, checks or reported quantities that neither the registration nor the addendum asks for.

## Your own rules

- Every factual statement about a script, a path or a number carries its source as `file:line` (or `file` for a record). Unknown means "待核"; do not invent paths, hashes, counts or timings.
- Do not use any workflow skill, sub-agent or multi-agent orchestration, and write into the brief that the executor must not either.
- When done, print the SHA-256 of the five files and the list of open questions (or "none") in your reply.
