# CL574 reading notes, part 2 (reviewer; started after the clock reading of 13:13, 2026-11-23)

Continues `NOTES_FULL_READ_CL417_STEP4_part1.md`. Reviewer's record, not a dispatch.

## Read in full since part 1
- Report Appendix F lines 191-451 (redirect_write 214 lines, copy_or_open_for_write 45 lines): every executed Bash line writes into this task's `checks\20261123_cl534` records, or copies a local `ssh_log` record (L5900: #0704, #0877) into them; the rest are text inside files written. No write on 241, no delete, no signal.
- `collect_poststart_my.sh` lines 61-270 (lines 155, 197, 214, 222-224 are name lists longer than my 330-character cut; their tails not seen). Read-only: `sort -T /proc/self` so a sort that needs a temporary file fails; `find -type f` under `my_r2/inputs` does not follow the H5 links, so the 481 GB are not hashed; `base64` of whole event files of M_Y and seed 2.
- `cl417_lib.py` (218 lines). `SPEC_PART5.md` (149 lines; three lines cut at 900 characters: the B table tail at "raw probe text as", none bearing on a check id).
- `verify_poststart.py` (1,189 lines), all.
  - Order 40 / 30 / 20 / checks as the spec. `classify` (574-645) needs no reference; a hold is found before the library loads.
  - The unpinned `cl417_lib.py` is cross-checked item by item against pinned files (`cross_library`, 235-269); `B.stdout.txt` is tied to RB_WANT, M_X v2's saved seeded event and its own mx_v2 line (404-423).
  - P2 needs exactly one `smoke_passed`, an empty leftover list, `smoke_stopped_clean` true, arm rc 0, PIDs agreeing in four places (748-765).
  - D9 expects line 2 `at_entry` = the start script's prefix + `interpreter=` + v31's INTERP (1079). The pre-send query's real probe run shows that value in advance.
  - D7 compares five event kinds with seed 2's leaf by leaf except time keys; it passed in v31 for M_X v2 with the same method (executor's v31: 32 of 33), so those events carry no sample count (inference).
  - Exit 30 when phase is `launched` and a terminal record exists, also after a normal end (604-609).
  - No defect found that would give a false PASS. Possible false FAIL or 20: a snapshot without a loader worker (D2, 938).
- `records\report_facts_01\output.txt` (49 lines), all: 43 PASS. P1: each timing row is one whole line, flushed and fsynced (answers red team 3: narrow race). P2: the success record's checkpoint object has no float field (red team 15). P3: wait limit 86,400 s in all three payloads (red team 6).
- `records\effects_01\output.txt`: header, files 01-06 counts and DENY hits, and the result lines 133-214 by filter: E1-E6 PASS; E3 the 15 rebuild digests equal the 11-22 23:41 read of 241; collector and poll4 probe WOULD_PASS the wrapper's rules; installer WOULD_REFUSE at 61, 260, 268.
- `records\review_harness_v2_01\findings.txt`, all 811 lines (false_fail 1, false_pass 18, compliance_and_safety 12, package_red_team 16, with the covered / not covered / out-of-scope notes).
  - false_pass-1: no rehearsal case has a non-success record whose result says finished; the frozen `watch:152` holds on the state alone (I read that line). An evidence gap of the rehearsal, not a defect of the package.
  - false_pass-2: cases 088/089 exercised the harness's own pin call; the executor's report says r2 now gets the refusal from the watcher's own `run_start` (report 3.1 point 3). Not verified by me in the r2 harness.
  - compliance 1-5 were the harness's confinement, header and lost-observation blockers; the report says they were fixed before the one run (3.1). Not verified by me in the r2 scripts.
- `job_formal_local.py` lines 1-139 and 171-224 added to the earlier ranges (so read: 1-345, 470-520, 740-775, 890-1020; not read: 346-469, 521-739, 776-889). `gpu_lines` (182-188): a query with non-zero rc or cut output is `query_unknown`, an end state.
## Still not read at 13:16 (all on the PC)
harness_v2_r2 six scripts (1,587 lines) and the 136 observation files; `rehearse_poll4.py`, `wsl_watch_states.py`, their outputs; `report_review_01` (four files); correction note lines 97-285 and appendices; `train_entry.py`, the eleven `entry_*.py`; `job_formal_local.py` 346-469, 521-739, 776-889; `build_collect_poststart.py`; `rehearse_verify_poststart.py` and the two post-start rehearsal outputs.
