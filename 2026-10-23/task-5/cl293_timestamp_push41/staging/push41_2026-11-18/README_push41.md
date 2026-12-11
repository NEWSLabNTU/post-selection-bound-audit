# Push 41 (2026-11-18, UTC+08:00): execution specification of CL290 part 1, before any code

All times are local (UTC+08:00) on 2026-11-18.

- `cl290_own_swap_override/SPEC_CL290_PART1_v0_1.md`, `PROMPT_CL290_PART1_v0_1.md`, `BOUND_FILES_CL290_PART1.txt` and `NOTES_FOR_REVIEWER_CL290_PART1.md` were written by Codex from the design of push 40 after reading the bound scripts. The specification copies the endpoints, flags, readings and predictions of the design verbatim.
- `cl290_own_swap_override/SUPPLEMENT_01_CL290_PART1.md` (17:08) is the reviewer's review and rulings on the ten open points of the notes. It changes no arm, grid, endpoint, flag or reading. One ruling corrects a slip of the design: the corrected baseline has no action flag, so the regression check against the earlier experiment covers seven columns, not eight.
- `cl290_own_swap_override/PROMPT_CL290_PART1_DISPATCH.md` is the dispatch that binds the five files.
- Part 0 of CL290 (a concentration check on stored per-window outputs, thresholds fixed in push 40) was run between push 40 and this push; its report is listed by hash only. Under the pre-written rule neither object is flagged.
- Deviation, recorded here: part 0 was executed 16:41 to 16:50, overlapping push 40 (commit 16:47:25). The file that fixes its thresholds was written at 16:40, its SHA-256 was checked by the executor before it started, and it is byte-identical to the file in push 40; but the external timestamp does not precede the start of part 0. The reviewer had asked for the push to be made first and did not make the brief wait for it.
- At the time of this push no code for part 1 exists and nothing of it has been run.
