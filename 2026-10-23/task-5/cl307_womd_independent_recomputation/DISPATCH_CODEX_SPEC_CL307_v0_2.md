# Dispatch: issue CL307 specification v0.2 (Codex, the session that wrote v0.1)

Paste only the text below the line into the Codex session that wrote `SPEC_CL307_v0_1.md`.

---

Revise your CL307 specification to v0.2. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs (check each SHA-256 first; stop and report if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The independent review of your v0.1: `cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL307_v0_1.md` — `98d85438a4681ac4a8967a948ce6ff33037f87a969be01b547d04496e62d56f0`
- The reviewer's rulings on your open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`
- The reviewer's later rulings, which take precedence where they differ: `cl311_rulings_after_cl309_and_round22\RULINGS_BY_REVIEWER_2026-11-19.md` — `5cf94975594e4d143c49ae6fe4e652b5f745ac37a8de6358f837d04d62e13903`
- The registration draft, now v0.8, which replaces v0.7 as the governing text: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md` — `6bb9a1f2a93d176fc1eb53b8bf70d34f26158594ff3121c9c4d4c8fd1a1b2084`
- Your own v0.1 files and everything they bind (unchanged).

## What to change

1. Apply every finding of the review. MUST-FIX items as the review words them, unless the 2026-11-19 rulings or draft v0.8 settle the point differently; then follow those and say so in the change table.
2. Re-bind every reference to the draft from v0.7 to v0.8 and re-check each cited line number against v0.8.
3. Specific to CL307: bind the CL298 C code at its v3 freeze (the C driver was corrected after v2 stopped at `cl298_c.py:154`). If the v3 freeze record is not yet in `cl298_womd_one_forward_port\`, write the binding as "the v3 freeze record delivered by CL298, verified by the executor against its own SHA list before use" and list it as an open item. For finding 4 choose one of the two routes and write it fully: (a) bit equality, with every shared numerical choice bound in advance (input casts, layout, reduction order, BLAS/LAPACK build and dispatch, batch shapes, singular-vector sign and degeneracy handling); or (b) per-unit tolerances fixed in this specification, never chosen after differences are seen. State why the chosen route is achievable.
4. Where the inputs do not settle a point, do not choose: list it in the notes with the alternatives and what each changes.
5. Change nothing else.

## Output

In `D:\Codex\2026-10-23\task-5\cl307_womd_independent_recomputation\` (do not modify or delete the v0.1 files):

- `SPEC_CL307_v0_2.md`
- `BOUND_FILES_CL307_v0_2.txt`
- `CHANGES_CL307_v0_1_to_v0_2.md`: one row per review finding and per applicable ruling, with the v0.2 section and line that implements it
- `NOTES_FOR_REVIEWER_CL307_v0_2.md`: only items you could not settle; write "none" if there are none
- `PROMPT_CL307_v0_2.md`: the brief for the executor (Claude Code). It must say: no workflow skill, no sub-agents, no multi-agent orchestration; first remote command `nvidia-smi`; no `sudo`; never kill or modify another user's process, especially `nvidia-cuda-mps-server`; write only in a new task directory under `/home/thsxw/cl131/`; `/mnt/evo` read-only; never read or list WOMD evaluation labels; record the clock offset at first connection; stop and report on any doubt.
Reply with the paths and their SHA-256, and the list of open items if any. Do not dispatch anything.
