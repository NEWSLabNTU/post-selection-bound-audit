# CL417 step 4, build C: every step from sending the installer to the loader workers

Written 2026-11-23 under SPEC_PART5.md section 4, by reading the frozen package and the named records. Nothing was run, sent or hashed to write it. At the last saved reads of 241 (2026-11-22 23:42 and 2026-11-23 00:23) `ctl/watch4` was absent.

## 0 Read before releasing

1. **`ssh_log.py` as it is would refuse this installer, so the first step of the table cannot be made through it. This needs the reviewer's ruling.**
   - Its DENY rule (`ssh:10`, applied at `ssh:34-36` to the whole text) matches `install:61` (`nvidia-cuda-mps`), `install:260` and `install:268` (`kill`, in `os.kill`). All three lines are in the embedded watcher.
   - The result would be `REFUSED: denied word`, rc 2, nothing logged, nothing sent (**WOULD_REFUSE**). `--allow-term-own` removes only the text `kill -TERM "$p"` and does not change this.
   - Found by searching the installer with the rule's own pattern. `ssh_log.py` was not run. The rehearsal fed the installer to `bash -s` and never through the wrapper.
   - So SPEC section 1's denied-word rule cannot be met for the frozen installer. Nothing is reshaped, relaxed or changed here.
2. **No hold after the gate writes an alert file. An exception after the gate, before a final phase (`held` or `launched`) was saved, ends the watcher with neither alert nor `held`** (`watch:347-351` are outside the `try`). An exception after that save leaves the saved phase (J8). Cases 080-084 show the holds, 088 and 089 two such exceptions. The poll has to see them through phase, liveness and `watch.err` (section 3).
3. **`launched` does not mean that M_Y trains.** It means that a PID was printed and that no truthy `terminal.json` was found 120 s later (`watch:311-318`). The PID is not looked at. The job may be dead or still waiting for the card.
4. **These ways have no alarm, or a late or conditional one, in poll4's fields as specified** (section 3):

   | kind | rows |
   |---|---|
   | sending or installer ends with `W` absent: no alarm, only the sender's output | S1-S4, S6, S9 |
   | ssh failed or timed out before the installer ran: the wrapper still returns 0, and nothing alarms | **S3** |
   | a start-check job that dies without a record before 50 rows: alarm only after up to 4 h plus the stop | **K23** (also K25) |
   | a start-check job that dies without a record after 50 rows: counted as passed, M_Y can be launched, never shown | **K24** |
   | `job.pid` not written: `my_job` cannot alarm; a dead M_Y job without a step log is never shown by the poll | **J9** (K28 for the start check) |
   | waits and hangs: card never qualifies, M_Y job waits for the card, hang before the first step row, M_X's run hangs, watcher hung before its first save | K2, J3, J5, G11, G15 |
   | start-check processes left running that the matcher or `smoke_left` cannot see | K26, K27, K28 |
   | late by design of the fields or the code | G10 and J6 (2400 s, 1800 s), K8 (4 h) |

5. **The rehearsal (136/136, R02) ran stand-ins. Every "rehearsed" cell below is limited by them.**
   - Commands and programs: `nvidia-smi`; `df` (123 sets the free space to 1); torch, the probe, the rebuild; the arm job and the start check's job; sleeps and clock.
   - Digests and inputs: the digest at `start:165` is a stand-in (104 passes with a file digest of 64 zeros, which no file can be given). `sandbox_case_v2.py` of r2 was not read, so which other digests, sizes, times and input files were made or substituted is not claimed here.
   - In 002-089 the watcher's `main()` is called inside the harness, not run as `python3 -B -I W/watch_241_v4.py W` (the asserted tracebacks begin at `watch:330`, `340` or `349`, without `355`). Its stderr is a captured field. In 088 and 089 `watch.err` as a file was therefore never rehearsed.
   - 007 and 071 ("another account's PID") change the watcher's own UID, not the owner of the PID (review false_pass-9; r2 still sets `other_uid`).
   - The process table of the start check's stop is synthetic and the signals are only recorded (review false_pass-10).
   - The job's real `main` and `finish` ran only to write M_X's records, with `do_run` replaced.
   - **Only 124 and 125 run the real watcher process, and only as far as the gate.** No case went from the installer through the watcher to a launch. The job's gate, launcher, entry and loader workers were run in no case.
6. **The package reads beyond named PIDs and paths on 241. This is existing behaviour of the frozen package, listed for the reviewer to rule on under rule 13. Nothing is changed or stopped.**
   - `install:16`: `pgrep` over the command lines of all processes of this account.
   - `watch:212-225`: lists all of `/proc` and reads the command line of every process of this account.
   - `start:7706`: `ps` over all processes of this account. The filtered lines are kept in `W/start_<run id>.out`.
   - `launcher:60`: lists the interpreter's purelib, outside `H`.
   - SPEC section 1's "named PIDs and paths only" binds the new remote scripts. The two start-check scripts were not read and may hold more.
7. **Not met here:**
   - The complete difference between the two installers: v3's installer was not among the named files (section 4).
   - The poll interval's value: it is in none of them (section 3).

## Sources and words

Files (paths below `D:/Codex/2026-10-23/task-5/`):

| short | file |
|---|---|
| `ssh` | `cl131_post_seed2_tools/phase_b/ssh_log.py` |
| `install` | `cl417_exposure_retraining/checks/20261122_cl526/records/package_build_01/package/install_watch4_241.sh` |
| `watch` | same folder, `watch_241_v4.py` (installer line = watcher line + 28) |
| `start` | same folder, `start_241_my_cl526.sh` |
| `job` | `cl417_exposure_retraining/launch/job_formal_local.py` |
| `launcher` | `cl117_port_entry/rev11/src/entry_launcher.py` |
| R02 | `cl417_exposure_retraining/checks/20261123_cl534/records/rehearsal_02/output.txt`; the three-digit numbers are its cases |
| driver | `cl417_exposure_retraining/checks/20261123_cl534/harness_v2_r2/rehearse_package_v2.py`: what each case sets and expects |
| Q241 | `cl417_exposure_retraining/checks/20261123_cl534/records/query_241_01/query.stdout.txt` (00:23:35) |
| C241 | `cl417_exposure_retraining/checks/20261122_cl526/records/my_checks_01/collect.stdout.txt` (23:41:35 to 23:42:17) |
| AB | `cl417_exposure_retraining/checks/20261122_cl526/records/rebuild_01/verdict_AB.txt` |
| review | `cl417_exposure_retraining/checks/20261123_cl534/records/review_harness_v2_01/findings.txt`: a reading of harness v2, before its revision r2; RT-n = package_red_team-n |

Paths: `H` = `/home/thsxw/cl417_exposure`, `W` = `H/ctl/watch4`, `X` = `H/mx_r2`, `Y` = `H/my_r2`, `RB` = `H/rebuild_cl526_01`, `PRE` = `Y/prestart`, `WD` = `Y/runtime`, `DDIR` = `Y/code`, `S2` = `H/smoke/my_r2_b2` or `_b3`.

Processes, as named in the table's third column:

| name | what it is | parent | priority |
|---|---|---|---|
| lead | local Python running `ssh_log.py` | the lead's shell | local, not checked |
| installer | `bash --noprofile --norc -s` on 241, script on stdin | the ssh session | as the session gives it; required 0 at `install:14` |
| watcher | `python3 -B -I W/watch_241_v4.py W`, by `nohup setsid` | installer; adopted after that exits (inference) | 0, inherited |
| start bash | `bash --noprofile --norc` with the arm's start script, stdin null | watcher | 0, inherited |
| job | `job_formal_local.py`, by `nohup setsid` | start bash; adopted after that exits (inference) | 0, inherited |
| entry | launcher, then `train_entry.py` in the same PID, own session | job | 0 by inheritance (inference) |

How the "rehearsed" column is to be read:

- It lists **every case in which the step was reached**, and after it the cases that exercise its stop.
- It was derived by reading each case's specification and expectation in the driver against the code's order, with the PASS lines of R02. The saved observation files were not read. Reached does not mean that the effect was asserted.
- 090-092 (v3) and 095 (pinned script) are controls and are counted for no v4 step. 001, 096, 097 and 136 are comparisons or static checks, not runs.

| set | cases | meaning |
|---|---|---|
| ODD | 009, 011, 013, 015, 017, 019, 021, 023, 025, 027, 029 | non-success record appears during a sleep, job gone |
| ABS | 004-007, ODD, 031, 033, 065-071, 075, 125 | no record at the first look |
| SCK | 002-007, 078-085, 088 | a start-check script was run |
| S50 | 002-007, 078, 079, 082-085, 088 | a start check reached 50 rows without a record |
| THRU | 002-007, 078, 079, 083-085 | the arm's script was run through the watcher |
| F | 002-007, 078, 079, 084, 085, 093, 094 | the arm's script ran to its end (093, 094 direct) |
| MAIN | 002-007, 030-033, 074, 077-089, 091 | the job's real `main`, `do_run` replaced, as M_X's job |

How the last column is to be read:

- P1-P3, A*, B*, C*, D* and "exit 20/30" are the post-start check **as SPEC_PART5.md A.2 specifies it**. poll4's fields are as its section B specifies them. Neither script was read for this table.
- Where the specification says only "as v31", the content of that id was not read. That such an id covers a step is marked as an inference.
- The post-start check looks afterwards: it prevents nothing.
- "At run" is the package's own stop on 241. Q241 and C241 are saved reads, true for their time only.
- "none" means no check.

Further limits:

- "(inference)" marks what follows from shell, kernel, library or definition, and is shown by neither the code read here nor a record.
- `start:173-7675` (encoded payload) and the two start-check scripts were not read. `extract_effects.py` is to list the effects of their plain texts; no result of it existed when this was written.

## 1 The steps, in execution order

One table. Steps 21-22 overlap the watcher's 23 onwards. The job's 82-93 overlap 79-81 and 94-99.

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| | **1a Sending (local)** | | | | | |
| 1 | host and text rules, `ssh:28-39` | lead | nothing | host not in HOSTS; DENY; `rm` outside the CL131 folders: rc 2, nothing sent, no log. **This installer is refused at `ssh:35` (point 1)** | not | none |
| 2 | log the request, send it, log the answer, `ssh:40-59` | lead; child local `ssh`, which starts the installer on 241 | locally `ssh_log/NNNN_host/` (request, stdout, stderr, meta) and a line appended to `index.jsonl` | a local error before `ssh:48`: exception, nothing sent. ssh fails or the time limit (3600 s by default) passes: logged, **the wrapper still returns 0, whatever the remote rc**. The limit does not stop what runs on 241. A cut transfer lets bash run what had arrived (inference) | the receiving `bash -s` only: 124-135. Wrapper, ssh, transfer: not | none before sending. Afterwards P1, P2; the sender must find the installer's lines and `=== end` |
| | **1b The installer (on 241, one shot)** | | | | | |
| 3 | `nvidia-smi`, `install:5` | installer; child `nvidia-smi` | nothing | it fails: `STOP: nvidia-smi`, rc 3, nothing left | 124-135 (stand-in); stop 135 | Q241 lines 1-2: the same kind of query answered at 00:23 |
| 4 | `set -u`, `set -C` (no overwrite by `>`), `LC_ALL=C`, date, define `stop`, `install:6-13` | installer; child `date` | nothing | none | 124-134 | none |
| 5 | priority is 0, `install:14` | installer; child `nice` | nothing | not 0: rc 3, nothing left | 124-134; stop 126 | Q241 `NICE` 0 (that session only) |
| 6 | `W` does not exist, `install:15` | installer | nothing | exists: rc 3, left as found. So no second attempt after step 10 | 124, 125, 127-134; stop 127 | Q241 and C241: absent then |
| 7 | no watcher runs, `install:16` | installer; child `pgrep` over the account's command lines (point 6) | nothing | one found: rc 3. An error of `pgrep` reads as "none" | 124, 125, 128-134; stop 128; `pgrep` error not | Q241 `PGREP_WATCHER_RC` 1, C241 `WATCHERS` 0; none for the error path |
| 8 | five target paths absent, `install:17` | installer | nothing | one exists: rc 3, nothing left. A dangling link reads as absent (inference) | 124, 125, 129-134; stops 130-134, one per path | Q241 and C241: all five absent then |
| 9 | v3's three installed scripts by SHA, `install:18-24` | installer; children `cat`, `sha256sum -c` | nothing (bash may use a temporary file for a here-document: inference) | differs: rc 3, nothing left | 124, 125, 129; stop 129 (b2's script changed) | at run `install:24`; Q241 `V3_SHA` |
| 10 | make `W` and five folders below it, `install:25` | installer; child `mkdir` | `W`, `W/scripts`, the bus folder, three run folders | `W` itself not made: rc 3, nothing left, no alarm (S6). `W` made, even partly: rc 3, no `watch.pid` (S7) | 124, 125; stop not | none if `W` is absent (exit 20); otherwise exit 30 |
| 11 | copy the two start-check scripts from watch3, `install:26-27` | installer; child `cp` | the two `start_241.sh` below `W/scripts` | fails: rc 3, `W` partial | 124, 125; stop not | at run `install:461`; P1 |
| 12 | write the watcher, `install:28-384` | installer; child `cat` | `W/watch_241_v4.py` | no stop on this line; wrong bytes: step 16 | 124, 125; failure not | at run `install:461`; P1 |
| 13 | write the probe, `install:385-394` | installer; child `cat` | `W/cpu_probe.py` | as 12 | 124, 125; failure not | at run `install:461`; P1 |
| 14 | write the pins, `install:395-401` | installer; child `cat` | `W/SCRIPT_SHA256.json` | as 12 | 124, 125; failure not | at run `install:461`; P1 |
| 15 | build the arm script from three pieces of v3's and two inserts (6b; the record line), `install:402-451` | installer; children `head`, `cat`, `sed`, `tail` | `W/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh` | as 12 | 124, 125; failure not | at run `install:461`; P1. Q241 saved the three pieces' SHAs |
| 16 | the six installed files by SHA, `install:452-462` | installer subshell; child `sha256sum -c` | nothing | differs: rc 3; `W` left writable, no watcher, step 6 refuses a retry | 124, 125; stop not | P1; exit 30 |
| 17 | take write permission away, `install:463` | installer; child `chmod -R` | modes of `W/scripts` (folders and files), watcher, probe, pins | fails: rc 3, `W` left, no watcher | 124, 125 (modes asserted as one value; review false_pass-13: of three files only, before r2); stop not | exit 30 after a stop; none for the modes |
| 18 | dry run, `install:464-465`, `watch:27-41, 322-327` | installer; children `python3 -B -I` (then `nvidia-smi` twice), `tail`; priority 0 | nothing; prints cards and verified scripts | an exception (pin, time limit): rc 3, `W` left, no watcher. A non-zero rc of `nvidia-smi` alone does not stop it (`watch:60` drops the rc) | 124, 125; stop not | exit 30 after a stop |
| 19 | go to `W`, `install:466` | installer | nothing | fails: rc 3, `W` left | 124, 125; stop not | exit 30 |
| 20 | start the watcher detached, `install:467` | installer starts the watcher, priority 0, cwd `W`, SIGHUP ignored, the ssh session's environment plus `LC_ALL=C` | `W/watch.out`, `W/watch.err` | a start that fails is not a stop: the installer goes on (S8) | 124, 125 (real watcher process, as far as the gate); failure not | exit 30; none for environment parity |
| 21 | record and print the PID, `install:468-470` | installer | `W/watch.pid` | no check; a cut or failed write leaves a live watcher without a usable `watch.pid`. That `$!` is the watcher (setsid does not fork here) is an inference | 124, 125; failure not | exit 30; poll4 `watch` |
| 22 | wait 15 s, print priority, state, log, end of `watch.err`, `install:471-477` | installer; children `sleep`, `ps`, `tr`, `cat`, `tail` | nothing | nothing is asserted: **rc 0 also if the watcher has died or holds** | 124 (held), 125 (waiting; priority 0 asserted only there); the wait is shortened | none automatic at sending; P2 and exit 30 afterwards |
| | **1c The watcher: load and gate** | | | | | |
| 23 | load, read the pins, initial state `waiting_mx_end`, `watch:27-50` | watcher | nothing | exception: dies with a traceback on stderr; no alert, no state | 002-089 (loaded inside the harness), 124, 125 (as a process); failure not | exit 30 |
| 24 | log `watch_start`, `watch:328` (`log` 44-47) | watcher | creates or appends `W/watch.log` | exception: outside the gate's `try`, dies as 23 | 002-089, 124, 125; failure not | P2 (v4 start); exit 30 |
| 25 | save the state, `watch:330` (`save` 53-56) | watcher | `state.json.tmp` (truncated), renamed over `W/state.json` | exception: step 35 | 002-089, 124, 125; stop 077 | exit 30 |
| 26 | read M_X's PID, `watch:331` | watcher | nothing | missing or not a number: step 35, also when the record says success | 002-076, 078-089, 124, 125; stops 072, 073, 074 | Q241 `MX_JOB_PID` 3011940 |
| 27 | look for M_X's record, `watch:333, 134-140` | watcher | nothing | absent: step 32 | 002-071, 075, 076, 078-089, 124, 125; absent at the first look: ABS | P3 (afterwards) |
| 28 | it must be a readable regular file, `watch:141-144` | watcher | nothing | `lstat` error, or not regular: hold (step 34) | 002-032, 034-065, 076, 078-089, 124; stops 061-064 (not regular). The `lstat` error branch: not | exit 30 |
| 29 | it must be strict JSON in UTF-8 (no duplicate key, no NaN or Infinity), `watch:145-149, 123-131` | watcher | nothing | hold. One read decides: a record caught while the job writes it (`job:150-158` is not atomic) holds too | 002-032, 034-060, 065, 076, 078-089, 124; stops 035-037, 050-052, 057-060, 065 | exit 30; P3 compares the record afterwards |
| 30 | it must have a text `state` equal to `completed_finished`, `watch:150-153` | watcher | nothing | hold | 002-032, 034, 038-049, 053-056, 076, 078-089, 124; stops 038-046 (no text state), 008-032, 034, 047-049, 076, 124 (another state) | exit 30; P3 |
| 31 | `result.terminal_state` must be `finished`, `watch:154-156` | watcher | nothing | hold | 002-007, 053-056, 078-089; stops 053-056 | exit 30; P3 |
| 32 | no record: save `mx_checked`, sleep 300 s, `watch:339-340` | watcher | `state.json` | save error: step 35. Otherwise it waits without limit while M_X's job lives | ABS (stand-in sleeps: asserted 1 in ODD, 004, 006, 007, 031, 033, 065-069, 071; 2 in 070; 3 in 005; 21 in 075); 125 real, first sleep only | poll4 `watch_stale` |
| 33 | after the sleep M_X's job must live (this account, exact script path in argv) or a record must be there, `watch:341-343, 160-168` | watcher; reads `/proc/PID` | nothing | neither: hold. Any OSError in that read counts as "gone" | 004-007, ODD, 031, 033, 065-071, 075. Gone with a record: 006, ODD. Gone without: 033, 066-070 (067 a zombie, 068 and 069 a reused PID). Alive: 004, 005, 031, 065, 070's first look, 075. "Another account": 007 (with a record), 071, **only by changing the watcher's UID**. Liveness is not asserted in 004-007 | Q241 `MX_ARGV_EXACT` 1; exit 30; none for another account's real PID |
| 34 | `hold_mx`, `watch:337-338, 342-343, 171-183` | watcher | creates `W/ALERT_mx_not_successful` ('x'); `state.json` with `held`, why, record; log `mx_not_successful` | it exits, launches and signals nothing. A failed write goes to stderr; if that fails as well it can die with the rest unwritten, or enter step 35 and replace the why (G8, G13) | 008-074, 076, 077, 124; name taken 076; save fails 077. Both writes failing: not | exit 30; poll4 `watch`, `watch_alert`, `watch_err` |
| 35 | any `Exception` inside the gate becomes a hold, `watch:344-346` | watcher | as 34, why begins `the gate failed:` | as 34. The alert's name is the same although M_X may have succeeded (074, 077) | 072, 073, 074, 077 | exit 30; poll4 `hold_why` |
| 36 | success: save `mx_terminal`, log `mx_ended`, `watch:334-335, 347-348, 157` | watcher | `state.json`, `watch.log` | exception: **outside the `try`**: dies, no alert, no `held`. A success already present at installation goes on at once | 002-007, 078-089; failure not | P2, P3; exit 30 |
| | **1d The watcher: first card wait, start check, stop** | | | | | |
| 37 | enter `do_arm`, phase `waiting_card`, tag b2, `watch:349, 263-266` | watcher | `state.json` | exception: dies | 002-007, 078-089; failure not | exit 30 |
| 38 | wait for GPU1 (free at least 16384 MiB, no MPS, no process of this account), `watch:267, 251-260, 59-92` | watcher; children `nvidia-smi`, 60 s limit each, every 300 s | `state.json` (cards, time) | no limit on the wait. Cannot start the child, time limit, decoding or parsing error: dies. A failed query is not seen: no card rows means wait; a failed table alone means "no MPS, no own process" (RT-5). An owner that cannot be read counts as another account's | 002-007, 078-089; waits then goes on 085; waits 086 (MPS), 087 (own process). Failed queries not | Q241 saved the real output of both queries; none for failures; the job asks again (step 85) |
| 39 | phase `smoke`, `watch:268-270` | watcher | `state.json` | exception: dies | 002-007, 078-085, 088, 089; failure not | exit 30 |
| 40 | the start-check script by its pin, `watch:271, 104-105, 95-101` | watcher | nothing | unreadable or differs: exception, **dies**: phase `smoke`, no alert | SCK, 089; stop 089 (differs; `watch.err` as a file not); unreadable not | P1; exit 30 |
| 41 | run the start-check script, `watch:106` | watcher; child `bash --noprofile --norc`, priority 0, stdin null, 1800 s limit | what that script writes below `S2` and elsewhere (script not read here) | cannot start: dies. Its stops: step 43. Time limit: only bash is killed and the watcher dies; a started job is left (inference). The file is read again by bash after the pin check | SCK (the script with stand-ins); time limit, start failure not | at run `watch:99` for its bytes; none for its behaviour |
| 42 | keep its output, parse `job_pid=` and `STOP`, `watch:107-112` | watcher | `W/start_<run id>.out` (truncated or created); log `start_script` | write or decoding error: dies. The rc is logged and decides nothing | SCK; failure not | none (P2 names the arm's line only) |
| 43 | a STOP or no PID: hold, `watch:272-274` | watcher | phase `held`; later `watch_end` (step 99) | exits; no alert; `S2` as far as the script came | SCK passed the test; stop not | exit 30; poll4 `watch=held` |
| 44 | the start check's job, entry and workers train, started within `watch:106`, watched by `watch:275-282`; inside as steps 82-93 (inference: same job file not shown for `S2`) | the start check's job, detached by that script (inference: script not read); parent then init or a subreaper; priority 0 by inheritance (inference) | below `S2` | a terminal record, its own death, or the watcher's stop. A death without a record is not noticed as such (K23, K24) | stand-in job only: SCK | none; P2 has only `smoke_passed` and its peak |
| 45 | every 30 s count step rows and look for a record, until 50 rows, a record or 4 h, `watch:275-282, 186-190, 115-117` | watcher | `state.json` | unreadable or half-written record, or an unreadable step log: dies, the start check may run on. A folder that cannot be listed gives 0 rows without an error (inference: `os.walk`'s default). A falsy or un-stat-able record reads as none. Liveness is not looked at | SCK; 4 h and read errors not | exit 30 after a death or hold; none while it waits |
| 46 | 50 rows and no record: read peak and step times, `watch:283-284, 193-209` | watcher | nothing | an unparsable line in the timing file, which is still being appended to: **dies before any stop signal, the start check runs on** (RT-3). The peak is the sampled memory of the entry's PID alone (`job:435-467`), not the card's | S50 (closed stand-in files); failure not | none before; exit 30; poll4 `smoke_left` |
| 47 | stop it: SIGTERM to the entry's processes, up to 120 s, SIGTERM to the job, up to 120 s, `watch:285, 228-248, 212-225` | watcher; scans `/proc` (point 6); picks processes of this account whose command line holds the smoke code path and, to be signalled, a program name | signals; log `smoke_term`, `smoke_stopped` | a process that exits before its signal: `ProcessLookupError`, dies. Any other process of the account with those words is signalled too (RT-12). A worker without the path in its command line is neither signalled nor counted as left (inference) | S50: control flow with a synthetic process table and recorded signals (asserted in 002-007, 078, 079, 085). Real matcher, real signal, survivors: not | none; exit 30 and poll4 `smoke_left` on some failures |
| 48 | save and log `smoke_passed`, then the verdict, `watch:286-292` | watcher | `state.json`, `watch.log` | left, peak unknown or above 16384: hold without alert; `S2` left. **`smoke_passed` is logged before this verdict** | S50; stop 082 (peak above); left and unknown peak not | P2 (peak); exit 30 |
| 49 | `stopped_card` or `never_started` with 0 rows: log and repeat 37-48 as b3, `watch:293-295` | watcher | log `smoke_card_stop` | a truthy record that is no object: `AttributeError` at `watch:293`, dies. Otherwise it continues | 078, 079, 081 (twice); test also reached in 080 and false; exception not | none |
| 50 | both stopped on the card: hold, `watch:300-302` | watcher | phase `held`, "three smoke attempts" (there are two) | exits; no alert; both `S2` left | 081 | exit 30 |
| 51 | any other end, or 4 h: stop it if there is no record, hold, `watch:296-299` | watcher | signals as 47 if there is no record; phase `held` | exits; no alert; `S2` left. With a record nothing is signalled, also if the entry runs on (K27). The why says "before 50 steps" also if a record came after 50 | 080 (`run_failed`); 4 h not | exit 30 |
| | **1e The watcher: second card wait, start of the arm's script** | | | | | |
| 52 | phase `waiting_card_for_launch`, wait as 38, `watch:303-304` | watcher; children `nvidia-smi` | `state.json` | as 38 | THRU, 088, passing at once; waiting here not (085-087 block the first wait) | none for a wait without end; poll4 `watch_phase` shows only the change |
| 53 | phase `launching`, `watch:305-306` | watcher | `state.json` | exception: dies | THRU, 088; failure not | exit 30 |
| 54 | the arm's script by its pin, `watch:307, 104-105, 95-101` | watcher | nothing | unreadable or differs: **dies**, phase `launching`, no alert, nothing of M_Y written | THRU, 088; stop 088 (differs; `watch.err` as a file not); unreadable not | P1; exit 30 |
| 55 | run the arm's script, `watch:106` | watcher starts start bash, priority 0, 1800 s limit | steps 56-79 | cannot start: dies. Time limit: only bash is killed, the watcher dies, no `start_<id>.out`; what had started is left (inference) | THRU; time limit, start failure not | exit 30 |
| | **1f The start script (1-8 and 6b).** The lines read (1-172, 7676-7707) hold `set -u` and neither `set -e` nor `set -C` | | | | | |
| 56 | settings and paths, `start:3-12` | start bash | nothing | none | F, 083, 098-123 | A5 (the script's members) |
| 57 | print card table and host, `start:13-14` | start bash; `nvidia-smi`, `head`, `hostname`, `date` | nothing | a failure is not a stop | F, 083, 098-123 | none |
| 58 | **1** target folders absent, `start:15-16` | start bash | nothing | `STOP`, rc 3, nothing left; watcher holds (step 81) | F, 083, 098-123; stop 117 (code folder); runtime alone not | Q241 and C241: absent then; at run `start:16` |
| 59 | **2** read the card, `start:17-26` | start bash; children `nvidia-smi`, `tr`, `grep`, `sed` | nothing (SNAP kept for step 74) | other bus: STOP. Too little free or MPS: **no stop**, reason `none_qualified_bound_first_card_job_waits`. `compute_apps` and `mps` count over both cards. A failed query is not checked: bus STOP, shell abort without STOP, or passing on (RT-5; inference) | F, 083, 098-116, 118-123 (stand-in); stop 122; not-qualified branch and failed query not | Q241 saved the real answers of lines 19-22; D9 (line 1); step 85 |
| 60 | **3** space below `/home/thsxw`, `start:27-28` | start bash; `df`, `tail`, `tr` | nothing | STOP, nothing left | F, 083, 098-116, 118-121, 123, **with a `df` stand-in**; stop 123 | Q241 saved the real `df` value; at run `start:28` |
| 61 | **4** 20 H5 by size and mtime, `start:29-54` | start bash; `cat`, `stat` | nothing | STOP, nothing left | F, 083, 098-116, 118-121 (how the sizes and times were made: not read); stop 119 | at run `start:54`; C241 `H5` lines |
| 62 | **4** 20 links, `start:55-79` | start bash; `cat`, `readlink`, `grep` | nothing | STOP, nothing left | F, 083, 098-116, 118, 120, 121; stop 118 | at run `start:79`; C241 `LINK` lines; C1-C5 as v31 (inference: content not read) |
| 63 | **5** 20 formal and 20 filtered `file_list.pkl`, `start:80-128` | start bash; `cat`, `sha256sum`, `cut`, `sed` | nothing | STOP, nothing left | F, 083, 098-116, 120, 121 (real lists and digests not shown, point 5); stop 120 (a filtered list); a changed formal list not | at run `start:128`; C241; C1-C5 as v31 (inference: content not read) |
| 64 | **6** the arm's manifest, `start:129-130` | start bash; `sha256sum`, `cut` | nothing | STOP, nothing left | F, 083, 098-116, 121 (real manifest and digest not shown, point 5); stop 121 | at run `start:130`; C241; C1-C5 as v31 (inference: content not read) |
| 65 | **6b** 16 pre-start files by SHA, `start:131-154` | start bash; `cat`, `sha256sum -c` | nothing | STOP, nothing left | F, 083, 098-116 (real files and digests not shown, point 5); stops 112-115 (4 of the 16 changed) | at run `start:154`; C241 holds the 15 `RB` files (to be compared by `extract_effects.py` E3); probe: `install:461` and P1 |
| 66 | **6b** first write: make `PRE`, `start:155` | start bash; `mkdir` | `Y/prestart` | exists or fails: STOP. **From here a stop leaves `PRE`, which `install:17` and `start:155` refuse: a new attempt needs a ruling** | F, 083, 098-111, 116; stop 116 (exists); mkdir failure not | at run `start:155`; exit 30 |
| 67 | **6b** CPU probe, `start:156-160` | start bash; `timeout 300 env` (two variables unset, no GPU visible), then the entry's interpreter `-B -I`, priority 0 | `PRE/cpu_probe.err`, `PRE/cpu_probe.txt` (the latter unchecked) | rc not 0, time limit included: STOP; `PRE` left | F, 083, 098-111 (probe stand-in); stop 108; real probe, time limit not | at run `start:160`; D9 |
| 68 | **6b** CPU state, `start:161` | start bash | nothing | not unset, unset, AVX2, 2.11.0+cu128: STOP; `PRE` left | F, 083, 098-107, 109-111; stops 109-111 | at run `start:161`; D9 |
| 69 | **6b** rebuild, `start:162-163` | start bash subshell in `RB`; `timeout 600 env`, then `nice -n 19` python `-B diag_init.py`: **priority 19**, no GPU visible | `PRE/rebuild.out`, `PRE/rebuild.err`, `PRE/rebuild/...` (by `diag_init.py`, not read here) | rc not 0, time limit included: STOP; `PRE` left | F, 083, 098-107 (stand-in); stop 107; real rebuild, time limit not | at run `start:163`; D10 |
| 70 | **6b** rebuild = 11-22's in seven fields, `start:164-170` | start bash; `grep`, `sed`, `sha256sum`, `cut` | nothing | STOP; `PRE` left | F, 083, 098-106; stops 083, 098-106. **The file's digest at `start:165` is a stand-in** | at run `start:170`; D10; Q241 ran the `field` construct on named files |
| 71 | **7** make the folders, `start:171-172` | start bash; `mkdir`, `dirname` | `WD`; `DDIR` with `frozen configs logs job control` | STOP `mkdir`; `PRE` and part of them left | F; stop not | at run `start:172`; exit 30 |
| 72 | **7** write the payload, `start:173-7675` (not read here) | start bash and its children | the files that `start:7677-7696` names, below `DDIR`. For a large here-document bash may create and remove a file in the temporary folder, outside `H` (inference; review compliance_and_safety-1) | stops inside these lines: not read here; wrong bytes: step 73 | F; failure not | at run `start:7700`; A5 |
| 73 | **7** 20 deployed files by SHA, `start:7676-7700` | start bash; `cat`, `sha256sum`, `sed` | nothing | STOP "deployed bytes differ": `PRE`, `DDIR`, `WD` left, no job | F (which digests were real: not read, point 5; 096 compares bytes with the pinned script's); stop not | A5, B2, B3, B4, B5, B8 |
| 74 | **7** three-line start record, `start:7701` | start bash | `DDIR/job/start_gpu.txt` | no check. Line 1 predates steps 60-73. The probe's and rebuild's time limits add a budget of 900 s to that age; the other steps come on top, and `timeout` without `-k` is no hard bound (inference) | F (093, 094 check three lines: first by prefix only, interpreter value not compared); failure not | D9 |
| 75 | **7** read-only modes, `start:7702` | start bash; `chmod` | modes of the deployed files and the record | no check | F; failure not | none |
| 76 | **8** go to `DDIR`, `start:7703` | start bash | nothing | fails: rc 3 **without a STOP line**; watcher holds, stops `[]` | F; stop not | exit 30 |
| 77 | **8** start the job detached, `start:7704` | start bash starts the job: `env` (two variables unset), python `-B -I -S`, priority 0, cwd `DDIR`, SIGHUP ignored | `DDIR/job/job.out`, `job.err` | an exec failure is no stop: a PID is still printed | F with a job stand-in (096: argv, environment, cwd, priority, SIGHUP as the pinned script's; 097: argv, environment, priority through the watcher as direct). Real job, detachment not | D1, D2; exit 30 |
| 78 | **8** print, then record the PID, `start:7705` | start bash | `DDIR/job/job.pid` | no check: **the PID is printed first, so `launched` can follow without a `job.pid` (J9)** | F; failure not | P2 (PID = `job.pid`); poll4 `my_job` **only if `job.pid` was written**; otherwise exit 30 is the only check (inference) |
| 79 | **8** wait 10 s, print processes and ends of the job's two files, end, `start:7705-7707` | start bash; `sleep`, `ps` over the account (point 6), `grep`, `tail` | nothing | none; rc of the last echo | F (shortened wait) | none |
| 80 | back in the watcher: keep the output, log, `watch:107-112` | watcher | `W/start_cl417-my-s20261007-v1.out`; log `start_script` | write or decoding error: dies, with the job possibly running | THRU; failure not | P2; exit 30 |
| 81 | a STOP or no PID: hold, `watch:308-310` | watcher | phase `held` | exits; no alert; residue of the step that stopped. The rc alone stops nothing | THRU; stop 083; no PID without STOP not | exit 30; P2 (rc) |
| | **1g The job (gate, entry, workers)** | | | | | |
| 82 | import: payload and job record by SHA, `job:37, 1009-1019, 73-78` | job | nothing (a traceback goes to `job.err`) | exception: **exits without a terminal record**; the watcher can still write `launched` | not as M_Y's (stand-in in F) | B5, B8; exit 30 once launched |
| 83 | `job_start` with the start record, `job:992-995, 974-982` | job | `job.out` | the record decides nothing. A failing emit here: exits without a record | MAIN as M_X's (content not asserted); not as M_Y's | D9 (`job_start.start_gpu` = the file) |
| 84 | precheck: decisions, no stop request, `job:896-906, 812-836` | job | on a stop, step 100's record | `stopped_precheck` | not (the state only as an injected M_X record: 012, 013) | A6 (control empty); B2; exit 30 |
| 85 | gate: the bound card, `job:907-910, 308-323, 238-305` | job; children `nvidia-smi`; reads `/proc/PID/status` | `gpu_gate` rows in `job.out` | query unknown, card mismatch, MPS, compute mode not Default (`job:281-282, 299`), own process, owner unknown: `stopped_card`. Too little free: waits to the payload's limit, then `never_started` | not (008-011, 078, 079, 081, 084 inject the states) | D2 (inference) and exit 20/30 for the outcome; none for the gate's behaviour |
| 86 | local budget, `job:911-918, 329-345` | job; `statvfs` | `job.out` row | `stopped_local_budget` | not (injected state: 014, 015) | exit 30 |
| 87 | write and read back the run's config, `job:919-922, 162-168` | job | `DDIR/configs/cl417-my-s20261007-v1.json`, 0444 | exception: `stopped_step` (`job:999-1003`) | not | B1, B1k, B1r |
| 88 | start the launcher, `job:923-928, 475-486` | job starts the entry's PID: new session, stdin null, cwd `DDIR`; the bound keys and the two CPU variables taken out of the environment | `DDIR/logs/<id>.stdout`, `.stderr` (exclusive) | exception: `stopped_step`; if it comes after the child started, the child is left running (J10) | not | D1, D2 |
| 89 | launcher: config, interpreter, four `.pth` (lists purelib, point 6), entry code, environment, `launcher:101-127, 53-98` | entry (as launcher), python `-B -I -S` | nothing | refused: exit 8, hence a job failure. **The job has removed the bound keys (`job:923`), and the launcher's map is the same `run['env']` (`job:383`), so the launcher sets them: an inherited differing value is neither refused nor recorded.** All other variables pass unchanged | not | at run the launcher's other refusals; B1; D4. None for an inherited differing value |
| 90 | launcher becomes the entry, `launcher:130-134` | entry: same PID, `execve` to the interpreter `-B train_entry.py` (normal site) | nothing | exec error: non-zero exit, job failure (inference) | not | D1 |
| 91 | entry: seed, build, train, started at `job:483, 928` (`train_entry.py` not read here) | entry | below `WD`; the job reads there a run record, events, step, exposure, timing, manifest, lineage, budget and end files (`job:525-731`) | its exit code goes to the job | not | exit 20 until run record, `device` event, a step row and an open H5; then D4, D7s, D8 |
| 92 | loader workers, `job:221, 629` | children of the entry, in its session (`job:221`); number from the payload; priority 0 by inheritance (inference) | not read here | not read here | not | exit 20 until an H5 is open in the entry's tree; D8 |
| 93 | sampler while the entry runs, `job:490-496, 424-467` | job; child `nvidia-smi` | rows in `job.out` | a failed query is counted; nothing is signalled. A failed emit can end the job without a record, the entry running on | not | none |
| | **1h The watcher's 120 s look and end; the job's end** | | | | | |
| 94 | sleep 120 s after the script returned, `watch:311` | watcher | nothing | killed here: dead, phase `launching`, M_Y may run | THRU except 083 (stand-in sleep) | exit 30; poll4 `watch=gone` |
| 95 | look for the arm's record, `watch:312-315` | watcher | on a truthy record phase `held` | hold without alert; half-written or no object: dies; falsy or un-stat-able: reads as none | THRU except 083; stop 084; the other kinds not | exit 30; poll4 `my_terminal` |
| 96 | phase `launched`, `watch:316` | watcher | `state.json` | exception: dies, phase `launching` | 002-007, 078, 079, 085 (their stand-in job is not required to be alive); failure not | exit 30 if the job is gone |
| 97 | log `arm_launched`, `watch:317-318` | watcher | `watch.log` | exception: exits, phase `launched` | 002-007, 078, 079, 085; failure not | P2 |
| 98 | return from `do_arm`, `watch:349` | watcher | nothing | none | 002-007, 078-085 | none |
| 99 | `watch_end`, save, exit, `watch:350-351` | watcher | `watch.log`, `state.json` | exception: traceback; the phase saved before stays | 002-007, 078-085; failure not | poll4 `watch=done` or `held`, `watch_err` |
| 100 | the job's end, after training or at any stop, `job:929-971, 985-989, 999-1006, 150-159` | job | `DDIR/job/terminal.json`; rows in `job.out` | never signals or restarts. A failure before the exclusive open (`job:151`), or of it, leaves no record. **A failure after the open leaves an empty, partial or whole record, mode 0600** | `finish` called directly: 008-029, 034, 076, 090, 124. Through `main`: MAIN except 033, which writes nothing. All as M_X's. 001 checks the states statically. Real acceptance not | poll4 `my_terminal`, `my_job` (with `job.pid`); exit 30 |

## 2 The process tree

- lead's local Python `ssh_log.py`, then local `ssh` (refused before that for this installer, point 1)
  - on 241: installer (`bash -s`), priority 0; short children; ends about 15 s after the watcher's start
    - `python3 -B -I ... --dry`, ends; child `nvidia-smi`
    - **watcher v4**: detached by `nohup setsid`, priority 0, lives until hold, death or launch
      - `nvidia-smi`, every 300 s while it waits for a card
      - bash, start-check script b2, then b3 only after a card stop (priority 0)
        - the start check's job, detached, with its entry and workers (inference: that script was not read). The watcher sends SIGTERM to those whose command lines its matcher finds. That this reaches the workers is an inference: their command lines are in no named record and the matcher was never run
      - start bash, the arm's start script, priority 0
        - probe: priority 0, ends before the deploy
        - rebuild: priority 19, ends before the deploy
        - **job** `job_formal_local.py`: detached, own session, priority 0
          - `nvidia-smi`: gate, then samples
          - **launcher, which becomes the entry** (same PID): own session, priority 0 by inheritance (inference)
            - **loader workers**: the entry's children, in its session

That detached processes are adopted by init or a subreaper when their parent ends is an inference. The watcher has no hold on the job after step 99. Nothing in the package restarts the watcher.

## 3 Every way to a hold or a silent death found in the code

"Every" is bounded by reading: the package lines read, the job, the launcher and the review's list. `train_entry.py`, `diag_init.py`, the payload and the start-check scripts were not read.

- The poll4 and post-start columns apply SPEC_PART5.md A.2 and B to the state. Neither script was read or run.
- **1p** = at the first probe after the write or exit, so within one poll interval, plus at most 5 s until the waiter returns it. **The interval's value is poll3's and is in none of the named files. The lead has to state it from pinned poll3 or poll4 bytes.**
- A post-start exit is seen only when the lead runs that check.
- CL534 section 4 (any gate exception or half-written record holds M_Y, shown within one poll interval) is shown by G1-G8, G12 and G13: 1p after the hold is written or the watcher exits. The watcher itself may take up to 300 s of its sleep to notice the cause.
- `held` takes precedence over `gone`. `hold_why` accompanies every event and is no trigger.
- What a field shows for a state that the specification does not spell out (missing or empty PID file, unreadable state, falsy record) is an inference.
- Row ids here are S, G, K, J. They are not check ids.

| id | way, file:line | alert file | rehearsed | poll4 field = value | post-start exit | how fast |
|---|---|---|---|---|---|---|
| S1 | the wrapper refuses, `ssh:35` | no | not | **NO ALARM**: `watch=absent` | 20 | only in the sender's output, at once |
| S2 | the wrapper fails locally before sending, `ssh:40-48` | no | not | **NO ALARM**: `watch=absent` | 20 | only in the sender's output |
| S3 | **ssh fails or times out before the installer runs, `ssh:48-59`** | no | not | **NO ALARM**: `watch=absent` | 20 | only in the printed `rc=`; the wrapper's own rc is 0 |
| S4 | installer STOP before `mkdir`, `install:5-24` | no | 126, 128-135 | **NO ALARM**: `watch=absent` | 20 | only in the sender's output (wrapper rc 0) |
| S5 | installer STOP at an existing `W`, `install:15` | as found | 127 | whatever that `W` shows | as that `W` shows | 1p if it is an alarm value |
| S6 | **`mkdir` cannot make `W` itself (space, quota, permission), `install:25`** | no | not | **NO ALARM**: `watch=absent` | 20 | only in the sender's output (wrapper rc 0) |
| S7 | `W` made, even partly, then a stop, cut or failed write up to `install:469` | no | not | `watch=no_pid` (also briefly in a good installation); an empty PID file `no_pid` or `unreadable` | 30 | 1p |
| S8 | watcher cannot start, or dies on loading or at its first log, `install:467`, `watch:27-41, 328` | no | not | `watch=gone`; `watch_err=nonempty` if it printed | 30 | 1p |
| S9 | the transfer is cut and bash runs a part (inference) | no | not | `W` absent: **NO ALARM**. `W` made: as S7 | 20, or 30 as S7 | the sender's output lacks `=== end`; otherwise as S7 |
| G1 | M_X ended in another state, `watch:152-153` | yes | 008-032, 034, 047-049, 076, 124 | `watch=held`, `watch_phase=held`, `watch_alert=present` | 30 | 1p |
| G2 | record malformed, unreadable or half written, `watch:148-151, 154-156`; also a success caught while being written, or left partial by a failed write | yes | 035-046, 050-060, 065 (060 = being written) | as G1 | 30 | 1p |
| G3 | record not regular, `watch:143-144` | yes | 061-064 | as G1 | 30 | 1p |
| G4 | record's `lstat` fails, `watch:141-142` | yes | not | as G1 | 30 | 1p |
| G5 | M_X's job gone without a record, or its `/proc` read fails, `watch:341-343, 164-167` | yes | 033, 066-071 (071 by the watcher's UID); read error not | as G1 | 30 | 1p |
| G6 | any exception in the gate, `watch:344-346` (PID file, save, anything else) | yes, named "not successful" | 072-074, 077 | as G1; `hold_why` begins `the gate failed:`. If only the save failed: alert present, older phase, `watch_err=nonempty`, still `watch=held` | 30 | 1p |
| G7 | only the alert cannot be written, `watch:175-178` | old or none (empty if the write failed after the open) | 076 (captured stderr, not a file) | `watch=held`, `watch_phase=held` by the save; `watch_err=nonempty` | 30 | 1p |
| G8 | hold writes and stderr fail together, `watch:171-183` (RT-1) | none or empty | not | `watch=gone`, or `held` if an empty alert exists | 30 | 1p |
| G9 | `SystemExit`, interrupt, signal, out-of-memory stop, reboot: not an `Exception`; any phase | no | not | `watch=gone` (`watch_err` may be empty) | 30 | 1p once the host answers |
| G10 | watcher alive but hung, after its first save, any phase | no | not | `watch_stale=yes` | 20 before `launched`, not 30 | state older than 2400 s, then 1p |
| G11 | M_X's job lives, its run hangs, no record ever | no | 075 shows only that the watcher goes on waiting | **NO ALARM** in poll4's new fields | 20 | not shown by them |
| G12 | **alert and save both fail, stderr works, `watch:175-183`** | none | not | `watch=gone`, older phase, `watch_err=nonempty`, `watch_alert=none` | 30 | 1p |
| G13 | **a second `hold_mx` through `watch:344-345`, after the first raised (stderr failed), replaces the why with `the gate failed:` and drops the record (RT-8)** | from the first or the second call, if any | not | `watch=held`, or `gone` if nothing was written; `hold_why` may hide a true "M_X ended" | 30 | 1p |
| G14 | `state.json` cannot be read (empty after a host crash, say: inference) | as found | not | `watch=unreadable`, `watch_phase=unreadable` | 30 if no live watcher or an alert; otherwise not defined | 1p |
| G15 | watcher hung before its first save, `watch:27-56, 328-330` | no | not | **NO ALARM**: `watch=alive`, phase `none`, no state file to be stale | 20 | not shown |
| K1 | exception after the gate's success, `watch:347-348` | **no** | not | `watch=gone`, phase still `waiting_mx_end`, `watch_err=nonempty` | 30 | 1p |
| K2 | the card never qualifies, or the card query keeps failing with an rc only, `watch:251-260, 60` | no | 086, 087 (first wait); failing query, second wait not | **NO ALARM**: alive, state renewed every 300 s; only the phase's `CHANGE` on entering | 20 | not shown |
| K3 | `nvidia-smi` passes 60 s, or its answer cannot be decoded or parsed, `watch:60, 68, 77` | **no** | not | `watch=gone`, `watch_err=nonempty` | 30 | 1p |
| K4 | a script differs from its pin, `watch:99-100` | **no** | 089 (b2), 088 (arm): they pass by expecting this death, inside the harness; `watch.err` as a file not | `watch=gone`, `watch_err=nonempty` (inference: the uncaught traceback), phase `smoke` or `launching` | 30 | 1p |
| K5 | a start script passes 1800 s, `watch:106`; its output cannot be decoded or saved, `watch:106-111` | **no** | not | `watch=gone`, `watch_err=nonempty`; a started job with a PID file: `smoke_left=yes` or `my_job=alive` | 30 | 1p after the exit (1800 s for the time limit) |
| K6 | start-check script STOP or no PID, `watch:272-274` | no | not | `watch=held`, `watch_phase=held` | 30 | 1p |
| K7 | start check ended otherwise, `watch:296-299` | no | 080 | as K6 | 30 | up to 30 s to notice, then 1p |
| K8 | start check reaches 4 h (wall clock, `watch:281`), for example a job waiting for the card if the payload's limit is longer (RT-6, not verified) | no | not | as K6 at the end | 20 until then, then 30 | about 4 h plus the stop (up to 240 s), then 1p |
| K9 | both start checks stopped on the card, `watch:300-302` | no | 081 | as K6 | 30 | 1p |
| K10 | peak above 16384, peak unknown, or processes left, `watch:289-291` | no | 082 (above); the others not | as K6; `smoke_left=yes` if its job or a child of that job lives | 30 | 1p |
| K11 | a record or log of the start check cannot be read or parsed, or a row is no object, `watch:117, 189, 194-207` | **no** | not | `watch=gone`, `watch_err=nonempty`; `smoke_left=yes` while its job runs on | 30 | 1p |
| K12 | a signal of the stop fails, `watch:232, 240` | **no** | not | as K11 | 30 | 1p |
| K13 | any save or log after the gate fails before the final phase was saved, `watch:111, 233, 241, 247, 256, 266, 270, 273, 280, 287, 288, 290, 294, 298, 301, 303, 306, 309, 314, 316` | **no** | not | `watch=gone`, `watch_err=nonempty` | 30 | 1p |
| K14 | arm script STOP: 16, 25, 28, 54, 79, 128, 130, 154, 155, 160, 161, 163, 170, 172, 7700 (and any inside 173-7675, not read). 154-170 are the six new stops | no | through the watcher 083; the script alone 098-123; 172, 7700 not | `watch=held`, `watch_phase=held` | 30 | 1p |
| K15 | arm script ends without STOP and PID: `start:7703`, a shell abort, a killed shell | no | not | as K14, why with stops `[]` | 30 | 1p |
| K16 | a truthy terminal record of M_Y within 120 s, `watch:312-315` | no | 084 | as K14; `my_terminal=present` already before that | 30 | 1p |
| K17 | that record is half written, or left partial by a failed write, `watch:117, 312` | **no** | not | `watch=gone`, `watch_err=nonempty`, `my_terminal=present` | 30 | 1p |
| K18 | watcher dies after the job started and before `launched`, `watch:311-316` | **no** | not | `watch=gone`, `my_job=alive`: M_Y may train while this is a HOLD | 30 | 1p |
| K19 | **a child cannot be started (`OSError`), `watch:60, 106`** | **no** | not | `watch=gone`, `watch_err=nonempty` | 30 | 1p |
| K20 | **a pinned script cannot be opened, or has no pin, `watch:98-99`** | **no** | not | `watch=gone`, `watch_err=nonempty`, phase `smoke` or `launching` | 30 | 1p |
| K21 | **a truthy terminal record that is no object: `AttributeError`, `watch:293` (start check; reached before `:298`) or `watch:314` (arm)** | **no** | not | `watch=gone`, `watch_err=nonempty`; for the arm also `my_terminal=present` | 30 | 1p |
| K22 | a falsy record, or one that cannot be stat-ed, reads as none, `watch:117, 281-283, 313` | no | not | arm: `watch=done`, `my_terminal=present` if the probe sees the file. Start check: **NO ALARM**, goes on as K23 or K24 | arm 30 if the file is seen; start check as K23, K24 | arm 1p; otherwise as those rows |
| K23 | **start-check job dies without a record before 50 rows (exec or import failure included), or its entry hangs there, `watch:275-282, 296-299`** | no | not | **NO ALARM until the limit**: alive, state renewed every 30 s, `smoke_left=no` (needs a dead watcher). Then as K6 | 20, then 30 | **delayed: up to 4 h plus the stop (up to 240 s), then 1p** |
| K24 | **start-check job dies without a record after 50 rows, or has not yet written it at the look, `watch:283-292`** | no | not | **NO ALARM**: counted as passed, `smoke_passed` logged, M_Y can be launched | 20, then the checks (P2 does not see it) | **never shown** |
| K25 | the start check's runtime cannot be listed: 0 rows without an error, `watch:187-190` (inference) | no | not | as K23 | 20, then 30 | as K23 |
| K26 | start-check processes without the path in their command line outlive the stop, `watch:223` (inference) | no | not | **NO ALARM**: counted clean; if one holds the card, then K2 | 20, or the checks | not shown |
| K27 | start check ended with a record while its entry runs on (`job:932-933, 963`, `job:999-1003`): no signal is sent, `watch:296-299` | no | not | `watch=held`; `smoke_left` can say `no` (no longer the job's child) | 30 | hold 1p; the running entry is not shown |
| K28 | the start check's PID file was not written (inference: that script was not read) | no | not | `smoke_left` cannot say `yes`; only the watcher's own fields can alarm | as the watcher's row | the running start check is not shown |
| J1 | **with `job.pid` written:** job dead without a record (exec, import refusal, kill, failed emit, failed open of the record) | no | not (`launched` with an ended stand-in is accepted in 002-007) | `my_job=gone`, also before `launched`; `watch=done` once launched | 30 once launched; 20 in the 120 s before | 1p |
| J2 | job ended with a record: precheck, card, budget, run failure, acceptance, disturbed, wait limit | no | not as M_Y's, except injected 084 | `my_terminal=present` (a successful end raises it too, by design) | 30 once launched, also after success | 1p |
| J3 | job waits for the card, `job:319-323` | no | not | **NO ALARM**: `my_job=alive`, `my_stale=none` until a step log exists; at the limit J2 | 20 | not shown until the limit |
| J4 | launcher refuses, `launcher:142-144` | no | not | through J2 (`my_terminal=present`) | 30 once launched | 1p after the job's record |
| J5 | entry hangs before its first step row | no | not | **NO ALARM** (`my_stale=none`) | 20 | not shown |
| J6 | entry hangs or stops logging after the log exists, or the job hangs after training | no | not | `my_stale=yes` | 20, or the checks' result: one look cannot show a later hang | 1800 s, then 1p |
| J7 | job dies, entry runs on in its own session (inference), `job:483` | no | not | `my_job=gone` (with `job.pid`) | 30 once launched | 1p; no acceptance or record will follow |
| J8 | a write fails after the final phase was saved, `watch:317, 350-351` | no | not | `watch=done` or `held`, `watch_err=nonempty` | `held`: 30. `launched`: checks run (P2 needs `arm_launched`) | 1p |
| J9 | **`job.pid` missing or unwritable, job dead or alive, `start:7705`, `watch:109, 311-316`** | no | not | **NO ALARM from `my_job` (`none`)**; `watch=done`. A dead job without a step log and record: no alarm at all. With a step log `my_stale=yes`, with a record `my_terminal=present`. An empty file may be `unreadable` | 30 once launched (the job cannot be shown alive); 20 before | **not shown by the poll**; 1800 s with a step log |
| J10 | **job ends with a record and leaves the entry running: `run_wait_limit_passed` (`job:932-933, 963`), or an exception after the start (`job:483-502, 999-1003`)** | no | not | `my_terminal=present`, `my_job=gone`; the entry itself is not shown | 30 once launched | 1p after the record |
| J11 | **the record's write, fsync or chmod fails after the open, `job:151-157`** | no | not | `my_terminal=present`, `my_job=gone`. At the 120 s look: empty or partial is K17 (`watch=gone`), whole is K16. Later: `watch=done` | 30 | 1p |

Two more limits of these fields (inferences from their definitions): an entry of a start check that outlived its job is no longer a child of it, so `smoke_left` can say `no`; and a poll that is itself stopped shows none of the rows.

For M_X the same failed write (J11) is a gate hold if the record is partial. A whole record is judged by its content, whether or not fsync or chmod succeeded.

## 4 The behavioural difference from v3

**SPEC section 4's "complete behavioural difference from v3" is NOT MET for the package as a whole.** v3's installer was not among the named files. The lead names it, or the reviewer rules that the watcher and arm-script differences suffice. The watcher part below is from both watchers and the diff; the arm-script part is from its diff.

Watcher; `v3:n` is a line of `watch_241_v3.py`:

| no. | v3 | v4 | cases |
|---|---|---|---|
| 1 | any truthy terminal record starts the M_Y sequence (`v3:260, 272-274`) | only `state` `completed_finished` with `result.terminal_state` `finished` | starts 002-007; holds 008-032, 034, 047-049, 053-056, 076, 124; v3 controls 090, 091 |
| 2 | a falsy record (`{}`, `null`, `false`, 0, empty text or list) reads as "no record" | hold | 039-041; 0 and the empty text or list not |
| 3 | a truthy record that is no object dies at `.get` (`v3:273`) | hold | 038, 042, 043 |
| 4 | an unparsable, unreadable or undecodable record dies at `v3:112` | hold | 035-037, 052, 057-060, 065 |
| 5 | duplicate keys, NaN and Infinity are accepted | hold; a successful record with such a value anywhere holds too (RT-15) | 050, 051; Infinity not |
| 6 | non-regular records are followed: a link to a record can start it, a dangling one reads as none, a folder dies, a fifo blocks | hold | 061-064 |
| 7 | an `lstat` or `stat` error of the record reads as none (`os.path.exists`) | hold | not |
| 8 | the record is read again after the decision (`v3:260, 272`) | the record that was judged is the one saved and logged | not asserted |
| 9 | alive = `job_formal_local.py` as a substring of that PID's command line, any account | this account and M_X's exact script path as an argv element. A zombie is "gone" in both (067) | 068, 069; 071 by the watcher's UID only; v3 control 092 |
| 10 | gone with a falsy record: hold as "gone" | "gone" only if the record is absent; otherwise the record is judged | not rehearsed (no case has a falsy record with the job gone) |
| 11 | an exception in the gate (PID file, save, read) ends the process with a traceback | hold with `the gate failed:`, then a normal return | 072-074, 077 |
| 12 | `ALERT_mx_job_gone_without_terminal`, time only, overwriting, for "gone" only | `ALERT_mx_not_successful`, time and why, exclusive, for every hold of the gate. The old name is never written, though the docstring still names it (`watch:6-7`) | written 008-074, 077, 124; name taken 076 |
| 13 | a failed hold write ends the process | alert, save and log are tried one by one, failures printed to stderr (unless that fails) | 076, 077 |
| 14 | log `mx_job_gone_without_terminal` with the PID | log `mx_not_successful` with the why; the state also keeps the record of a hold | log's why: 008-074, 076, 077, 124; the kept record not asserted |
| 15 | `watch_start` says v3; scripts and pins from `ctl/watch3`; dry-run text v3 | v4; `ctl/watch4`; dry-run text v4 | 124, 125 ran them; the version texts not asserted |

Everything from `do_arm` on, and the card, start and stop functions, is v3's text. Their faults (section 3, K1-K28) are inherited, with these exceptions:

- K1's line 347 no longer re-reads the record (row 8).
- The six 6b stops within K14 (154, 155, 160, 161, 163, 170) and the time that 6b adds before the deploy are new.

The watcher's docstring calls all of the above "one change of behaviour".

The package beyond the watcher:

| no. | before | now | cases |
|---|---|---|---|
| 16 | **watcher at priority 10**: only `install:4`'s comment says that v3's installer used `nice -n 10`; that installer was not read. M_Y would have inherited 10 (the comment) | **priority 0** for watcher, both start checks, arm script, job; entry and workers by inheritance (inference); the installer refuses any other. Q241: M_X's job has `ni=0`. This is a change of scheduling. No record shows its effect on the run or on other processes | 096, 097, 125, 126; no chain from installer to job |
| 17 | arm script 7ece89f9 | fd95500e: step 6b inserted (16 files checked, `PRE` made, probe, rebuild at priority 19), with six new stops (154, 155, 160, 161, 163, 170) | 083, 093, 094, 098-116 |
| 18 | one-line start record, which the job emits | three lines: card, CPU, rebuild | 093, 094 |
| 19 | no 6b between reading the card and deploying | 6b lies between: 900 s of added time-limit budget plus its other work, no hard bound; the job reads the card again | not |
| 20 | no prestart folder | `Y/prestart` must be absent for installer and script, and stays after a stop | 116, 132 |
| 21 | start-check scripts in `ctl/watch3` | unchanged bytes, copied into `ctl/watch4`; installation needs v3's three installed scripts | 124, 125, 129 |

In the sandbox the old and the new arm script give the same deployed bytes (apart from the start record, which that comparison excludes: review false_pass-4), job argv, environment, cwd and priority (093, 095, 096).

## 5 What the rehearsal does not cover, and the check on 241

| part | before sending | at run, before the job | after the launch | left uncovered |
|---|---|---|---|---|
| real torch | AB: on 11-22 torch 2.11.0+cu128, AVX2, 24 threads, three rebuilds equal (54 checks PASS) | `start:161` (version, capability), `start:170` (version, capability, threads, digests) | D9, D10; D7s (seeded states) | real torch on the GPU in the entry beyond D7s and the source digests D4: none |
| probe | none: never run on 241 in the named records, and absent there. Its source and torch call are unexercised | `install:461` and `start:154` (bytes), `start:160-161` (first real run) | P1, D9 | before M_X has ended and the start check has passed: none for its execution |
| rebuild | AB (the 11-22 run); C241 (the 15 files' digests, **to be compared by `extract_effects.py` E3**); Q241 (the shell's `field` construct) | `start:154, 163, 170` (first run of this exact invocation and output folder) | D10 | before that moment: none for this invocation |
| transport through `ssh_log.py` | **none, and the wrapper would refuse this installer (point 1)**. 124-135 cover `bash -s` in the sandbox only | `install:24, 461` (bytes of what it copies and writes) | P1, P2; the sender reads `install:470-476` | the sending itself: none. The wrapper's rc 0 proves nothing about the installer |
| environment parity with M_X v2 | none: M_X's environment is in none of the named records (Q241 has uid, `ni`, argv). 096 and 097 compare sandbox runs with each other | the two CPU variables are unset (`start:7704`, `job:924`). **The job removes the bound keys (`job:923`) and the launcher sets them (`launcher:82-84`): an inherited differing value is replaced, neither refused nor recorded.** All other variables pass unchanged | D2 (those two variables by the specification; the rest is v31's D2, not read here); D1 (priority 0); D9 | every other inherited variable, signal dispositions and masks, limits, I/O priority: none |
| `nvidia-smi`, `df`, digests, shell tools, interpreter versions | Q241: real outputs and versions (bash 5.1.16, watcher Python 3.10.12, the same two as R02's) | each step's own stop, where it has one | D9 (interpreter, card line) | behaviour on a failed query: none (RT-5) |
| watcher as a process after the gate, its `watch.err` | none | none | P2 and exit 30 for the outcome only | no case; none |
| signals of the start check's stop | none | none | P2 (`smoke_passed`, which is logged before the verdict on leftovers) | real matcher, signals and survivors: none |
| another account's PID at M_X's PID | none (007, 071 change the watcher's UID) | none | none | none |
| job gate, launcher, entry, loader workers | AB covers model initialisation by a separate program only | their own refusals, except the unreachable one on inherited bound values | B1-B5, B8, D1, D2, D4, D7s, D8, exit 20/30 | order of the samples: none here (D8 compares a set and a count) |


## 6 Lead's corrections and additions (2026-11-23), after the rehearsals

Sections 0-5 above were written from the specification, before the final poll4 and post-start check existed. This section completes part of what they left open and corrects the rows named below. Where they differ, this section governs. Rows not named here remain by specification and reading only.

### 6.1 The installers' differences, found by reading v3's lines 1-9 and 31761-31775

From `launch/install_watch3_241.sh` (ae7ad32ef91dd51032439e44d7b913c68c1c75eab8b26779e7a8e2b98c8ea24c). Checks P4 and P5 of `records/report_facts_01` cover rows 22, 23, 26 and part of 24; the rest, and completeness, are by reading.

| no. | v3's installer | v4's installer |
|---|---|---|
| 22 | no `nvidia-smi` | first command `nvidia-smi`; stops if it fails (5) |
| 23 | `nohup setsid nice -n 10` (31773) | `nohup setsid`; refuses unless its own priority is 0 (14, 467) |
| 24 | refuses only if `ctl/watch3` exists or a watcher runs | also refuses if any of five M_Y paths exists (17) |
| 25 | carries all five files as base64 | copies the two start-check scripts from `ctl/watch3` by SHA (18-27); watcher, probe, pins and inserted lines are plain text; splices the arm script from v3's copy; checks six SHAs (461) |
| 26 | does not look at the dry run's exit | stops if the dry run fails (464-465) |
| 27 | prints `job_pid=` for the watcher | prints `watch_pid=` and `watch_priority=` (470-472) |

`ctl/watch3` stays installed, with an arm script that has no step 6b. Starting anything there by hand bypasses v4's gate and is never to be done.

### 6.2 How fast (section 3 had no interval)

- poll4 pauses 300 s between probes; a probe may take up to 180 s. poll4 has not run on 241. poll3, with the same loop and pause, had gaps of 302-318 s between saved probe times.
- A running waiter looks every 5 s. Without a waiter an alert is only a file.
- The cause can precede the hold: by up to 300 s at the gate, 30 s or about 4 h in the start check, 120 s after the arm launch.

### 6.3 What section 5 left to be compared

- E3: the 15 `rebuild_cl526_01` digests in the arm script equal the read of 241 of 2026-11-22 23:41-23:42 (`records/effects_01`, 15 items). The probe is not on 241 until the installer writes it (E4).
- The transport refusal is computed with the wrapper's own rules on the installer's text: lines 61, 260 and 268 (`records/effects_01/out/SSH_RULES.txt`). The wrapper was not run on it.
- The collector to be approved ran once read-only on 241 (ssh_log #1896); its mx-shape twin ran once, for output shape (#1897). The poll4 probe has not run on 241.

### 6.4 Section 3 and point 4 against the final scripts, by reading

| row | superseded by |
|---|---|
| G9 | `watch=gone` in every phase before `launched` is saved, `done` afterwards |
| G11 | leaves the no-alarm row: the inherited `steps_stale=yes` alarms at the first probe after 1,800 s without a write to M_X's step log |
| G14 | `ALERT watch_phase=unreadable`, with `watch` alive, gone or held by liveness and alert file. Post-start: 30 with a hold sign or no live watcher, otherwise 40 |
| G15 | leaves the no-alarm row: a live watcher without `state.json` gives `watch_stale=yes` once `watch.pid` is over 2,400 s old |
| S7 | an empty or bad PID file gives `unreadable`, or `gone` before `launched` when no watcher is counted |
| K8 | the wait limit is 86,400 s in all three payloads (P3), above the 4 h time-out |
| K27 | after that hold, `run_wait_limit_passed` and `stopped_step` give `smoke_left=unreadable` (`yes` if the job lives); the entry is not identified. `smoke_left` can be `no` for an outliving process only after a saved clean stop or ended-type record, or while the watcher lives |
| K28 | with the watcher dead and the code folder present, a missing PID file gives `smoke_left=unreadable` unless a clean stop or ended-type record was saved; a bad file does so too. While the watcher lives it stays `no` |
| J9, steps 78 and 100 | an absent `job.pid` gives `my_job=unreadable` once `launched`, or with a dead watcher and `my_r2/code` present; a bad file gives it at once. It does not say whether the job lives, and a later death raises no second event |
| steps 44 and 48, section 5 | P2 checks `smoke_passed`, at least 50 steps, the peak, an empty saved leftover list and `smoke_stopped_clean=true`. It cannot see processes the matcher missed, or K24 |
| step 63 | C1 and C2 cover the 20 filtered lists and the manifest. The 20 formal lists are checked only at run (`start:128`) |
| point 5 | only the uncaught tracebacks at 340 and 349 show that `main()` ran inside the harness |

### 6.5 Not given

The internal steps, writes and rehearsed cases of the two start-check scripts, and of the arm script's encoded payload (start:173-7675), are not in the table. The rehearsed-case column was derived by reading the driver and its output, not the saved observations.
