# Dispatch: independent review of the CL286 execution specification v0.2 (Codex, fresh session)

Open a fresh Codex session (not the one that wrote the specification). Paste only the text below the line.

---

You are asked to review an execution specification that another session wrote. You review documents against definitions and scripts; you do not run anything, connect to anything, rewrite the specification or write code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## What to read

All paths are under `D:\Codex\2026-10-23\task-5\`. Check each SHA-256 first and stop if one differs. Read nothing else; do not open result files of any experiment; do not connect to any server; run no code other than computing SHA-256 values.

Under review (in `cl286_noise_controls_execution\`):
- `SPEC_CL286_v0_2.md` — `d97c9de083fb9cf515ca98a0d6f311bdc03127b94872de159fa7afb960722177`
- `PROMPT_CL286_v0_2.md` — `6c1d0f6401061e8ffc7d75281d111eeeb933f288b00797076f956e0bbfa1731e`
- `BOUND_FILES_CL286_v0_2.txt` — `8c3e3111a921f5b0d27a601a0c4e891c1878a3d51e9b71cc3808c01f8d595d97`

What it must implement (binding, in `cl275_noise_controls_v0_2\`):
- `NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` — `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- `NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` — `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`
- `NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` — `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`

The reviewer's partial review, so you know what has and has not been checked:
- `cl286_noise_controls_execution\REVIEW_BY_REVIEWER_CL286_v0_2.md` — `7b7798ad9c5ffbc951d19ff6338b4e293902641cb45c1f26f593a16a546b1bfb`

The scripts the specification binds (read what you need to verify its statements): the twelve `.py` files in `cl131_post_seed2_tools\tools\cl131\`; `cl189_cross_seed_wrappers\wrap_cl168.py`; `cl168_cross_seed_s2_s3\cl168_cross.py`; and any other file listed in `BOUND_FILES_CL286_v0_2.txt`.

## What to check

Priority 1, not yet reviewed by anyone: section 7 of the specification (tables, intervals, the registered readings) and sections 2, 3, 5 and 8.

1. Section 7 against registration section 5 and addendum 01 item 5: every quantity (ρ, ρ_b, R, T, S_B, the count-matched variant next to U32), its numerator, denominator, window support and aggregation; the order of the reading rules and their thresholds, including equality cases, NA handling and "any u < 0"; that all ratios are recomputed on the same bootstrap indices; percentiles 0.00625 and 0.99375; three-seed means as points only. Report any place where the specification's rule would give a different reading from the registration on some possible outcome, with a concrete numerical example.
2. Section 7.2 (the six wrapper calls) against `wrap_cl168.py` and `cl168_cross.py`: argument names, which side is the original and which the perturbed ledger, what the wrapper refuses, which output columns the later statistics read.
3. Section 3 and 5 against registration sections 1 to 3 and addendum 01 items 2 and 3: the random stream (seed sequence entries, draw order, window numbering), which fields and frames are shifted, float64 arithmetic then cast, batching, row counts.
4. Every `file:line` reference in sections 2, 3, 5 and 7: does the cited line say what the specification claims? List each mismatch.
5. Whether anything in the specification or the brief changes a definition, amplitude, random stream, threshold or reading, adds a test or reported quantity that neither the registration nor the addenda ask for, or lets a development label reach code before the eight gates and the code freeze.
6. Section 4, 6 and 9 were read by the reviewer; check them only for internal contradictions with the sections above.

## Output

Write `D:\Codex\2026-10-23\task-5\cl294_codex_review_cl286_v0_2\REVIEW_CODEX_CL286_v0_2.md` (create the folder) and print it in your reply, with its SHA-256.

- Numbered findings, each with: severity (MUST-FIX: would change a result, a reading or the label boundary; SHOULD-FIX: ambiguity an executor could resolve two ways; NOTE), the passage of the specification (section and line), the evidence (`file:line` of the registration, addendum or script), and the smallest wording change that fixes it.
- Then a list of what you checked and found correct, by section, so the reviewer knows the coverage. State explicitly anything you did not check.
- No praise, no summary of the specification, no suggestions for new experiments. If you find nothing in a category, say "none found".
