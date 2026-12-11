## 6 The two pre-launch files: rows I know to be wrong or incomplete (CL574 section 0 item 4)

Read in full: `WALK_CL417_MY_2026-11-23.md` (16,265 bytes, `2bf36c61…`) and `EVIDENCE_CL417_MY_2026-11-23.md` (7,657 bytes, `c41155a2…`). **The lead's message carried no SHA for them** (the ruling says "SHAs in the lead's message"); these are the SHAs of the files I read. Please confirm they are the intended ones.

How the points were found: a workflow (`wf_2bc8e7e1-dde`, 36 agents, read-only, named files only, rule 13 in every prompt) checked every row against the cited lines; each point was then attacked by a second agent. 30 points stood, 2 fell, 19 could not be checked from local files (`records\walk_check_02\summary.txt`). **No point is used on the agents' word:** the fifteen below were re-derived by `check_walk_rows.py`, which prints each cited line beside the text that must stand there (`records\walk_rows_01\output.txt`: 15 of 15 confirmed). The expected texts in that script are the agents' quotations, written before it ran. The remaining 15 standing points are line-number slips or wording (for example row 11's encoded range ends at 7674, not 7675, and leaves out the manifest copy at 7675); they are listed in `summary.txt` and not repeated here.

None of these points touches a release byte, and none changes the order of the release. Six affect what a reader of the WALK would expect to happen:

| no. | row | what the row says | what the lines show (cited lines confirmed by script) |
|---|---|---|---|
| P2 | WALK 13 (job gate) | MPS, owner unreadable, too little free: waits up to 86,400 s | only `free_short_wait` waits (`job:47`); MPS, an unreadable owner and the other stop states end the job `stopped_card` at once (`job:299, 316-317`) |
| P1 | WALK 10 and 5 (6b STOP) | `my_r2/prestart` stays | a SHA mismatch stops at `start:154`, before `mkdir` at `:155`: no `prestart`. The arm still cannot start again (`install:15`, `ctl/watch4` exists) |
| P3 | WALK 5a | the listed stops give `stopped_card` after a finished run | also `card_mismatch` and this run's own leftovers (`own_process`) (`job:945, 965-966`) |
| P5 | WALK 6 and 8 | card wait: "never qualifies, no alarm" | also: `nvidia-smi` runs with a 60 s limit (`watch:60`) and the card wait runs after the gate's `try` (`watch:349`), so a time-out or an unparsable row ends the watcher with no hold (poll4: `watch=gone`) |
| P4 | WALK 5 (gate) | any exception: hold | `watch:328` (the start log) is before the `try` at `:329`, and only `Exception` is caught (`:344`) |
| P8 | WALK 12 | `launched` | `launched` is saved after 120 s (`watch:311, 316`) without a look at whether the job lives, so a job that died at start without a record is also `launched` |

Smaller ones:

| no. | row | point |
|---|---|---|
| P6 | WALK 7 | b2 is v3's script copied unchanged (`install:26`); only the arm script gets 6b and the three-line record (`install:448`). So the start check runs no probe and no rebuild. "Same template" holds against v3's arm script, not against the assembled one |
| P7 | WALK 1; ruling 4 | `test_pinned.py` replaces `subprocess.run` inside the process (`:8`); no `ssh` program runs (section 5 above) |
| P9 | EVIDENCE 12 | `launched` comes at least about 130 s after the job starts (`start:7705` `sleep 10`, then the 120 s) |
| P10 | EVIDENCE 2 | the inherited CPU variables are recorded only (`start:158`); `start:161` judges the probe's output, which runs under `env -u`, so an inherited setting is no STOP |
| P11 | EVIDENCE 11 | **a defect of mine:** my collector's 16 `.pyc` (`collect_poststart_my.sh:224`) include two `cpython-39` files, which the Python 3.10 entry does not load (and, by the agents' count, about eight more whose sources are not bound). D11 therefore does not test "the bytecode the entry loads". It is in item 6, not yet ruled; I change nothing before your ruling |
| P12 | EVIDENCE 9 | `compute_apps` and `mps` in line 1 of `start_gpu.txt` count all cards (`start:22-23`) |
| P13 | EVIDENCE 10 | part of the input check is printed (`start:78, 129`) and kept by the watcher in `start_<run>.out` (`watch:107`) |
| P14 | EVIDENCE 1 | the flow is set at `train_entry.py:931`, not `:930` |
| P15 | WALK 4 | M_X v2 was sent 11-21 22:03:52 (`CORRECTION_NOTE…:146`): about 39 h before 13:07 today, not two days. (An agent adds that the three uid-1000005 processes appear in my records only from 11-22 23:25; not re-derived) |
