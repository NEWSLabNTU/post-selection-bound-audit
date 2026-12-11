# Dispatch: issue CL308 specification v0.2 (Codex, the session that wrote v0.1)

Paste only the text below the line into the Codex session that wrote `SPEC_CL308_v0_1.md`.

---

Revise your CL308 specification to v0.2. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs (check each SHA-256 first; stop and report if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The independent review of your v0.1: `cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL308_v0_1.md` — `87253cdc01c785f21b817f86e8fdf59ddd1d8c766372092c0c3885053ef380d0`
- The reviewer's rulings on your open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`
- The reviewer's later rulings, which take precedence where they differ: `cl311_rulings_after_cl309_and_round22\RULINGS_BY_REVIEWER_2026-11-19.md` — `5cf94975594e4d143c49ae6fe4e652b5f745ac37a8de6358f837d04d62e13903`
- The registration draft, now v0.8, which replaces v0.7 as the governing text: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md` — `6bb9a1f2a93d176fc1eb53b8bf70d34f26158594ff3121c9c4d4c8fd1a1b2084`
- Your own v0.1 files and everything they bind (unchanged).

## What to change

1. Apply every finding of the review. MUST-FIX items as the review words them, unless the 2026-11-19 rulings or draft v0.8 settle the point differently; then follow those and say so in the change table.
2. Re-bind every reference to the draft from v0.7 to v0.8 and re-check each cited line number against v0.8.
3. Specific to CL308: the time limits are 18 hours of active time per seed wave and 36 hours for the first two seeds together, checked before each wave and during it, waiting for an eligible card excluded, a single wait over 12 hours reported (2026-11-19 rulings and the earlier rulings, CL308 item 1). The WOMD seed-20261008 training runs on GPU 1 of the same server (PID 588710 at the time of writing; checkpoints under `/home`); the server is CPU-saturated by another user. The specification must protect that training on both GPU and CPU (finding 8): an idle card first; otherwise at least 8 GiB free re-checked immediately before each launch; low CPU priority and fixed worker and BLAS thread limits; never touch another user's process; never change batch size; stop on out-of-memory. The N2 exception at zero mean oracle gain is fixed in draft v0.8, sections 1–3, point 5.
4. Where the inputs do not settle a point, do not choose: list it in the notes with the alternatives and what each changes.
5. Change nothing else.

## Output

In `D:\Codex\2026-10-23\task-5\cl308_womd_noise_controls_presealing\` (do not modify or delete the v0.1 files):

- `SPEC_CL308_v0_2.md`
- `BOUND_FILES_CL308_v0_2.txt`
- `CHANGES_CL308_v0_1_to_v0_2.md`: one row per review finding and per applicable ruling, with the v0.2 section and line that implements it
- `NOTES_FOR_REVIEWER_CL308_v0_2.md`: only items you could not settle; write "none" if there are none
- `PROMPT_CL308_v0_2.md`: the brief for the executor (Claude Code). It must say: no workflow skill, no sub-agents, no multi-agent orchestration; first remote command `nvidia-smi`; no `sudo`; never kill or modify another user's process, especially `nvidia-cuda-mps-server`; write only in a new task directory under `/home/thsxw/cl131/`; `/mnt/evo` read-only; never read or list WOMD evaluation labels; record the clock offset at first connection; stop and report on any doubt. The first wave covers seeds 20261006 and 20261007 only.
Reply with the paths and their SHA-256, and the list of open items if any. Do not dispatch anything.
