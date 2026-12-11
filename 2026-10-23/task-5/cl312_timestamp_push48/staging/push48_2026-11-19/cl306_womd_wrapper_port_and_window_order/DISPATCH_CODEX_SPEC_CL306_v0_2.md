# Dispatch: issue CL306 specification v0.2 (Codex, the session that wrote v0.1)

Paste only the text below the line into the Codex session that wrote `SPEC_CL306_v0_1.md`.

---

Revise your CL306 specification to v0.2. You write documents only: you do not run anything, connect to any server, or write implementation code. Do not use any workflow skill, sub-agent or multi-agent orchestration.

## Inputs (check each SHA-256 first; stop and report if one differs)

All under `D:\Codex\2026-10-23\task-5\`.

- The independent review of your v0.1: `cl309_reviews_cl306_cl307_cl308\REVIEW_CODEX_CL306_v0_1.md` — `1606422caff0f4e911e08b06f23abe4dc4d5c812f90d8344e407a9661982fbb0`
- The reviewer's rulings on your open points: `cl309_reviews_cl306_cl307_cl308\RULINGS_BY_REVIEWER_CL306_CL307_CL308_v0_1.md` — `90dec8d0bdff404aaa86212dbcee3a4a16ac7876759d41a84de5829cf3442b14`
- The reviewer's later rulings, which take precedence where they differ: `cl311_rulings_after_cl309_and_round22\RULINGS_BY_REVIEWER_2026-11-19.md` — `5cf94975594e4d143c49ae6fe4e652b5f745ac37a8de6358f837d04d62e13903`
- The registration draft, now v0.8, which replaces v0.7 as the governing text: `cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_8.md` — `6bb9a1f2a93d176fc1eb53b8bf70d34f26158594ff3121c9c4d4c8fd1a1b2084`
- Your own v0.1 files and everything they bind (unchanged).

## What to change

1. Apply every finding of the review. MUST-FIX items as the review words them, unless the 2026-11-19 rulings or draft v0.8 settle the point differently; then follow those and say so in the change table.
2. Re-bind every reference to the draft from v0.7 to v0.8 and re-check each cited line number against v0.8.
3. Specific to CL306: the threshold `m_mm`, the two bands of the ordinary item-7 pairs (95% primary and 98.75% companion in separate fields of one row) and the N2 exception at zero mean oracle gain are now fixed in draft v0.8, sections 1–3, point 5. The rule "any undefined draw makes the band NA" governs only quantities the draft defines; frozen items 1–8, including the usability gate, keep the CL197 bootstrap behaviour (draft v0.8, point 1 and section 7). Implement these exactly; do not reopen them.
4. Where the inputs do not settle a point, do not choose: list it in the notes with the alternatives and what each changes.
5. Change nothing else.

## Output

In `D:\Codex\2026-10-23\task-5\cl306_womd_wrapper_port_and_window_order\` (do not modify or delete the v0.1 files):

- `SPEC_CL306_v0_2.md`
- `BOUND_FILES_CL306_v0_2.txt`
- `CHANGES_CL306_v0_1_to_v0_2.md`: one row per review finding and per applicable ruling, with the v0.2 section and line that implements it
- `NOTES_FOR_REVIEWER_CL306_v0_2.md`: only items you could not settle; write "none" if there are none

Reply with the paths and their SHA-256, and the list of open items if any. Do not dispatch anything.
