# Push 42 (2026-11-18, UTC+08:00): execution specification v0.3 of the noise controls (CL286), before any code

All times are local (UTC+08:00) on 2026-11-18.

- `cl286_noise_controls_execution/SPEC_CL286_v0_3.md`, `PROMPT_CL286_v0_3.md` and `BOUND_FILES_CL286_v0_3.txt` implement the frozen noise-controls registration (push 38) with its addendum 01 (push 39) and erratum 02 (push 40). They were written by Codex after reading the bound scripts (v0.1, v0.2) and revised after an independent review by a second Codex session (fourteen findings, three of them must-fix).
- `RULINGS_BY_REVIEWER_ON_CODEX_REVIEW_CL286_v0_2.md` (17:50) records the reviewer's acceptance of all fourteen findings; `CHANGES_CL286_v0_2_to_v0_3.md` lists every changed passage. No definition, amplitude, random stream, threshold or reading of the registration is changed.
- `PROMPT_CL286_DISPATCH_STAGE_A.md` authorises only the stage that needs no GPU and reads no labels (code, synthetic tests, five of the eight pre-truth gates).
- What the reviewer checked personally: sections 4, 6 and 9 of v0.2 against addendum 01; the three must-fix findings and findings 6, 7 and 10 against the frozen registration text; the change-log entries for findings 1, 2, 3, 4, 9 and 14. The remaining sections rest on the independent Codex review.
- At the time of this push none of the three experiments has been run, no code for them exists, and the number of development-set label reads related to them is 0.
