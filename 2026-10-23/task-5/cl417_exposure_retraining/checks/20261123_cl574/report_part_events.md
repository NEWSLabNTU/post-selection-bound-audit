## 3 poll4 started, poll3 stopped (CL574 section 2 item 5)

| time (PC) | what | evidence |
|---|---|---|
| 13:13:21 | `launch_poll4.sh rehearsal_01 poll4_run_01 3000 300`: frozen list checked (6 OK), poll4 `ac731d90…`, probe `0041c0a4…` | background task output; `part5\poll4\frozen\records\poll4_run_01\START.txt` |
| 13:13:30 | first complete probe saved (`tick_00001.txt` with `probe_end`, `done_00001.txt`): job and entry alive, terminal absent, 233,974 steps, watchers 0, watch absent, M_Y not deployed, evo 255.1 GB free | event 1 `STARTED`; my check of the tick at 13:14 |
| 13:13:3x | waiter started at `poll4_run_01:0`; it woke on event 1 and was re-armed at `poll4_run_01:1` | background tasks |
| 13:17:23 | poll3's tick 177 complete (`done_00177.txt` 13:15:26) | listing |
| 13:17:3x | TaskStop of poll3's shell task and of its waiter | tool results |
| 13:17:35 | the process table still showed poll3's Python (PID 16816, `poll3.py run …`), as on 11-22: TaskStop ends the shell, not its child | `Get-CimInstance` listing |
| 13:17:47 | `Stop-Process -Id 16816` after its command line was checked to be poll3's; gone 2 s later | tool result |

This is the one signal I sent today: to my own local poll3 process, which the ruling told me to stop. Nothing was signalled on 241. poll4's events and latest complete probe are in Appendix F.

## 4 Faults found today, in my own tools and in the script to be sent (note 02 r2 B; ruling 2 item 7)

Each with its first output, the diagnostic output saved as a file **before** the fix, the cause, and the fix in new files. Nothing compared was dropped and no expected value changed.

| # | tool | first output | diagnostic file | cause | fix |
|---|---|---|---|---|---|
| 1 | rehearsal world `world_cl574.py` | `records\rehearsal_01_wsl_output.txt`, `rehearsal_01\*.sandbox_stderr.txt`: `remount,ro` exit 32, no query ran | `records\diag_world_01\output.txt` (script `rehearsal\diag_world_cl574.sh`) | (a) a tmpfs made in a user namespace takes only `remount,bind,ro`; (b) from a nested user namespace the stand-ins' environ is `Permission denied` (no such layer on 241) | `world_cl574_r2.py`, `wsl_run_cl574_r2.sh`; reason `rehearsal\FIX_r2_REASON.md`; diff `records\query_frozen_r2\r1_to_r2.diff` |
| 2 | **the query itself** (r1, `ce081ac3…`) | `records\rehearsal_02_judge_output.txt` (18 of 18 FAIL), `rehearsal_02\pass.stderr.txt`: `TypeError: out() got multiple values for argument 'kind'` | the saved outputs of rehearsal_02 (nothing re-run) | the environment reader's `out(kind, **kw)` collided with its own `kind=` keyword. **Sent as built, part C would have been lost on 241.** | builder r2 and query r2 (`out(tag, …)`; argv newlines written as `\n`); reason `rehearsal\FIX_r3_REASON.md`; diffs `records\build_02\*.diff` |
| 3 | rehearsal case judge `judge_cases_cl574.py` | `rehearsal_02_judge_output.txt`: `/dev/shm:rw`, `/run:rw` | `rehearsal_02\pass.obs.txt` (`ro_mounts`) | it read the WSL mounts hidden under the case's tmpfs; sorting lost which is on top | `world_cl574_r3.py` records the mount lines in order; `judge_cases_cl574_r2.py` judges the visible (last) mount of the same eight paths, and adds one check (the argv record stays one line) |
| 4 | `summarize_walk_check.py` | `KeyError: 'confirmed'` | `records\walk_check_01\diag_head_400.txt` | the saved task output wraps the workflow result in `"result"` | `summarize_walk_check_r2.py` (one line), run once: `records\walk_check_02\summary.txt` |
| 5 | **the judge** `judge_query_cl574.py` (`8c8f650c…`) | `records\rehearsal_02\pass.judge.txt` line 15: `ITEM J10 FAIL … embedded copies ['3454b2a1…']` (one of two). I did not see it when I read rehearsal_02; the independent review found it (S1 = S7 = S11) | that saved line | J10's regex needed a newline right after the here-document's quote; query line 111 continues `\| cut … \| sed …`. J10 could never pass on any output | `judge_query_cl574_r2.py` (reason `rehearsal\FIX_JUDGE_r2_REASON.md`, diff `records\judge_r1_to_r2.diff`); also stricter J05, J09, J13 (review S2), parse checks before any item (S8), invalid bytes (S10). Frozen before rehearsal_03 |
| 6 | scope audit `audit_agents_cl574.py` | `records\agent_audit_01\*.txt`: 59 of 59 prompts "unparsed" | `records\agent_audit_01\diag_record_head.txt` | the prompt is the second user message, indented by two spaces | **r2 ran unchanged** (`records\agent_audit_02`, same SHA `f77d4a6a…` as r1): my edit to the copy was refused (not read first) and I ran without checking the diff. r3 carries the fix (`records\agent_audit_01\r1_to_r3.diff`, 17 lines), run once: `records\agent_audit_03` |

Fault 6's r2 run is the second run of an unchanged script, not a second attempt at a fix; r3 is the one corrected run. The same command line that ran r2 carried **a stray `sed -i.never … /dev/null 2>/dev/null`** that I had not meant to send: it names no file of mine, sed cannot edit `/dev/null`, and nothing was changed (afterwards `/dev/null` was still the character device and no `.never` file existed, in `E` or in `/dev`). It is still a `sed -i`, which my own rule forbids; it is in the rule 12 scan.

Fault 2 is not a tool fault in the narrow sense: it is a defect in the script to be sent, found by its rehearsal before the send. I fixed it under section 8 of the ruling ("Solve engineering problems of your own tools … and log them afterwards"), because the query is mine to write and has not been sent; the judge, the cases and every expected failing item stayed as frozen before the first rehearsal. If you regard a change of the script to be sent after a failed rehearsal as needing a ruling, this is the point where I did not stop.

In-place writes, each on a file of today that had not been run, hashed or cited (your ruling 2 item 7 allows that for drafts):
- `rehearsal\wsl_run_cl574_r3.sh` was a byte copy of r2 (13:37) and was given the derived r3 text by `cp wsl_run_cl574_r3.sh.new wsl_run_cl574_r3.sh`; the `.new` file stays beside it, byte-equal.
- `judge_query_cl574_r2.py` was a byte copy of the r1 judge (13:55) and was then written whole with the r2 text.
- Edit-tool changes to new copies before their first run: `build_query_cl574.py` (one line, before it ran), `judge_query_cl574.py` (J14, before it ran), `rehearsal\world_cl574.py` (`--list`, before it ran), `build_query_cl574_r2.py`, `rehearsal\world_cl574_r3.py`, `rehearsal\judge_cases_cl574_r2.py` (twice), `rehearsal\FIX_r3_REASON.md`, `audit_agents_cl574_r3.py`, and the report parts. All are in the scan.
