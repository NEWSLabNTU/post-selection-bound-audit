# Dispatch: issue CL307 specification v0.3 (Codex, the session that wrote v0.1 and v0.2)

Paste only the text below the line into the Codex session that wrote `SPEC_CL307_v0_2.md`.

---

Revise your CL307 specification to v0.3. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs (check each SHA-256 first; stop and report if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The independent review of your v0.2: `cl318_rulings_resampling_round24_cl307\REVIEW_CODEX_CL307_v0_2.md` — `ff6a9e4ce203c449e3c57d8959add075dfeef837e6d2f90ebc0caee02f123cd7`
- The reviewer's handling of that review (section 二): `cl319_rulings_round24_cl307_v0_2\RULINGS_BY_REVIEWER_round24_and_cl307_v0_2.md` — `cf13bde98ca8d1833ed4f5cf3951036c0f3174cc68933ec426cdbd1f8f083d68`
- The reviewer's ruling on your open item (section 四): `cl318_rulings_resampling_round24_cl307\RULINGS_2026-11-19_1151_resampling_round24_cl307.md` — `935f69d8746984610c84d3d3cf23ade2985032005d7a5eb3ea0e76875e63921d`
- Your own v0.2 files and everything they bind (unchanged). The governing draft stays v0.8 (`6bb9a1f2a93d176fc1eb53b8bf70d34f26158594ff3121c9c4d4c8fd1a1b2084`).

## What to change

1. Apply every finding of the review (13). MUST-FIX items as the review words them, except where section 二 of the handling settles a point differently; then follow section 二 and say so in the change table. In particular:
   - finding 1: the task writes only in its new directory under `/home/thsxw/cl131/` (allowed; the training checkpoints on `/home` stay read-only); delete "Never write on the training volume"; reserve headroom for the training's checkpoint writes; stop if free space on `/home` is below 1,000,000,000,000 bytes or the projected peak would cross it; keep the separate 70 GB floor on `/mnt/evo`;
   - finding 8: per-window primitive scalars (scene keys, ADE, per-window arm increments and act flags) may be written; the small-cell rule applies to distribution summaries (quantiles, medians, half-sample modes) of cells with at most 4 distinct units;
   - finding 12: carry the ruling into the brief and the verdict with the sentence "Historical v3 parity only. Registration-level interval certification belongs to the unified entry." and remove the pending registration decision from the notes and the brief.
2. Keep route (a), exact bit comparison, and the v3 binding.
3. Where the inputs do not settle a point, do not choose: list it in the notes with the alternatives and what each changes.
4. Change nothing else.

## Output

In `D:\Codex\2026-10-23\task-5\cl307_womd_independent_recomputation\` (do not modify or delete the v0.1 or v0.2 files):

- `SPEC_CL307_v0_3.md`
- `BOUND_FILES_CL307_v0_3.txt`
- `CHANGES_CL307_v0_2_to_v0_3.md`: one row per review finding (13) and per point of section 二, with the v0.3 section and line that implements it
- `NOTES_FOR_REVIEWER_CL307_v0_3.md`: only items you could not settle; write "none" if there are none
- `PROMPT_CL307_v0_3.md`: the brief for the executor (Claude Code). It must say: no workflow skill, no sub-agents, no multi-agent orchestration; first remote command `nvidia-smi`; no `sudo`; never kill or modify another user's process, especially `nvidia-cuda-mps-server`; write only in a new task directory under `/home/thsxw/cl131/`; `/mnt/evo` read-only; never read or list WOMD evaluation labels; record the clock offset at first connection; stop and report on any doubt.

Reply with the paths and their SHA-256, and the list of open items if any. Do not dispatch anything.
