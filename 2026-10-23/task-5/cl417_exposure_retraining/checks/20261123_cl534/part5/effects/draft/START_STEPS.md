# CL417 step 4, build C: every step from sending the installer to the loader workers

Written 2026-11-23 under SPEC_PART5.md section 4, by reading the frozen package and the named records. Nothing was run, sent or hashed to write it. At the last saved reads of 241 (2026-11-22 23:42 and 2026-11-23 00:23) `ctl/watch4` was absent.

## 0 Read before releasing

1. **`ssh_log.py` as it is would refuse this installer, so the first step of the table cannot be made through it.** Its DENY rule (`ssh_log.py:10`, applied at `:35` to the whole text of `--script` and of `--cmd`) matches `install_watch4_241.sh:61` (`nvidia-cuda-mps`), `:260` and `:268` (`kill`, in `os.kill`). These lines are in the embedded watcher. The result would be `REFUSED: denied word`, rc 2, nothing logged and nothing sent. `--allow-term-own` removes only the text `kill -TERM "$p"`, so it does not change this. Found by searching the installer with the rule's own pattern; `ssh_log.py` was not run. The rehearsal fed the installer to `bash -s` and did not pass it through `ssh_log.py`. Nothing is reshaped here: how it is to be sent needs a ruling.
2. **Every hold after the gate writes no alert file, and every exception after the gate ends the watcher with neither alert nor `held`** (`watch:347-351` are outside the `try`). Cases 080-084 (holds) and 088, 089 (exceptions) show both. The poll has to see these through phase, liveness and `watch.err` (section 3).
3. **`launched` does not mean that M_Y trains.** It means that a PID was printed and that no truthy `terminal.json` was found 120 s later (`watch:311-318`); the PID is not looked at. The job may be dead or still waiting for the card.
4. **Some waits have no alarm:** a card that never qualifies, an M_Y job waiting for the card, a run that hangs before its first step-log row, a live M_X job whose run hangs (section 3, marked NO ALARM).
5. **The rehearsal (136/136) ran stand-ins for `nvidia-smi`, torch, the probe, the rebuild, the arm job, the sleeps and the signals.** No case went from the installer through the watcher to a launch. The job's gate, its launcher, the entry and the loader workers were not run in any case.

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

- `H` = `/home/thsxw/cl417_exposure`, `W` = `H/ctl/watch4`, `X` = `H/mx_r2`, `Y` = `H/my_r2`, `RB` = `H/rebuild_cl526_01`, `PRE` = `Y/prestart`, `WD` = `Y/runtime`, `DDIR` = `Y/code`, `S2` = `H/smoke/my_r2_b2` or `_b3`.
- **F** = the cases in which the arm's start script runs to its end: 002-007, 078, 079, 084, 085 (through the watcher), 093, 094 (direct).
- In "rehearsed", a case number means that the step ran in that case, in the sandbox and with the stand-ins of point 5. "Stop not" means that no case makes the step stop or fail.
- In the last column, P1-P3, A*, B*, C*, D* and exit 20/30/40 are the post-start check **as SPEC_PART5.md A.2 specifies it**; poll4's fields are as section B specifies them. Neither script was read for this table. Where the specification says only "as v31" the content of that id was not read and is not claimed. The post-start check looks afterwards: it prevents nothing. "At run" is the package's own stop on 241.
- "(inference)" marks what follows from shell, kernel or library behaviour and is shown by neither the code nor a record.
- `start:173-7675` (encoded payload) and the two start-check scripts were not read. `extract_effects.py` lists the effects of their plain texts.

## 1 The steps, in execution order

Priority: "0" is inherited from the installer, which refuses any other (`install:14`).

### 1a Sending (local)

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 1 | host and text rules, `ssh:28-39` | local Python, started by the lead | nothing | host not in HOSTS; DENY; `rm` outside the CL131 folders: rc 2, nothing sent, no log. **This installer is refused at `:35` (point 1)** | not | none |
| 2 | log the request, send it, log the answer, `ssh:40-59` | local `ssh`; on 241 `bash --noprofile --norc -s` with the script as stdin; priority as the session gives it | locally `ssh_log/NNNN_host/` (request, stdout, stderr, meta) and a line appended to `index.jsonl` | local time limit, default 3600 s: logged as `timeout`, what runs on 241 is not stopped by the wrapper. The wrapper returns 0 whatever the remote rc is | `bash -s` in 124-135; the wrapper and ssh not | none before sending. After it: the installer's printed lines, P1, P2 |

### 1b The installer (on 241, one shot)

All of it is run by that bash, child of the ssh session, at priority 0 (checked in step 5).

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 3 | `nvidia-smi`, `install:5` | bash; child `nvidia-smi` | nothing | it fails: `STOP: nvidia-smi`, rc 3, nothing left | 124, 125; stop 135 | real tool: Q241 lines 1-2 show the same kind of query answering on 00:23 |
| 4 | `set -u`, `set -C` (no overwrite by `>`), `LC_ALL=C`, date, `stop`, `install:6-13` | bash | nothing | none | 124, 125 | none needed |
| 5 | priority is 0, `install:14` | bash; child `nice` | nothing | not 0: rc 3, nothing left | 124, 125; stop 126 | Q241 `NICE 0` (that session only) |
| 6 | `W` does not exist, `install:15` | bash | nothing | exists: rc 3, left as found. Hence no second attempt after step 10 | 124, 125; stop 127 | Q241 and C241: absent then |
| 7 | no watcher runs, `install:16` | bash; child `pgrep` by account and the text `watch_241` | nothing | one found: rc 3. An error of `pgrep` reads as "none" | 124, 125; stop 128; `pgrep` error not | Q241 `PGREP_WATCHER_RC 1`, C241 `WATCHERS 0`; none for the error path |
| 8 | five target paths absent, `install:17` | bash | nothing | one exists: rc 3, nothing left | 124, 125; stops 130-134, one per path | Q241 and C241: all five absent then |
| 9 | v3's three installed scripts by SHA, `install:18-24` | bash; child `sha256sum -c` | nothing (bash may use a temporary file for a here-document: inference) | differs: rc 3, nothing left | 124, 125; stop 129 (b2's script changed) | at run `install:24`; Q241 `V3_SHA` |
| 10 | make `W` and five folders below it, `install:25` | bash; child `mkdir` | `W`, `W/scripts`, the bus folder, three run folders | fails: rc 3, possibly part of them; no `watch.pid` | 124, 125; stop not | exit 30 (`W` without a live watcher) |
| 11 | copy the two start-check scripts from watch3, `install:26-27` | bash; child `cp` | the two `start_241.sh` below `W/scripts` | fails: rc 3, `W` partial | 124, 125; stop not | at run `install:461`; P1 |
| 12 | write the watcher, `install:28-384` | bash; child `cat` | `W/watch_241_v4.py` | no stop on this line; wrong bytes are caught at step 16 | 124, 125; failure not | at run `install:461`; P1 |
| 13 | write the probe, `install:385-394` | bash; child `cat` | `W/cpu_probe.py` | as 12 | 124, 125; failure not | at run `install:461`; P1 |
| 14 | write the pins, `install:395-401` | bash; child `cat` | `W/SCRIPT_SHA256.json` | as 12 | 124, 125; failure not | at run `install:461`; P1 |
| 15 | build the arm script from three pieces of v3's and two inserts (6b; the record line), `install:402-451` | bash; children `head`, `cat`, `sed`, `tail` | `W/scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh` | as 12 | 124, 125; failure not | at run `install:461`; P1. Q241 saved the three pieces' SHAs |
| 16 | the six installed files by SHA, `install:452-462` | bash subshell; child `sha256sum -c` | nothing | differs: rc 3; `W` left writable, no watcher, step 6 refuses a retry | 124, 125; stop not | P1; exit 30 |
| 17 | take write permission away, `install:463` | bash; child `chmod -R` | modes of `W/scripts` (folders and files), watcher, probe, pins | fails: rc 3, `W` left, no watcher | 124, 125; stop not | exit 30; none for the modes |
| 18 | dry run, `install:464-465`, `watch:27-41, 322-327` | bash; children `python3 -B -I` (then `nvidia-smi` twice), `tail` | nothing; prints cards and verified scripts | an exception (pin, time limit): rc 3, `W` left, no watcher. A non-zero rc of `nvidia-smi` alone does not stop it (`watch:60` drops the rc) | 124, 125; stop not | exit 30 after a stop |
| 19 | go to `W`, `install:466` | bash | nothing | fails: rc 3, `W` left | 124, 125; stop not | exit 30 |
| 20 | start the watcher detached, `install:467` | `nohup setsid python3 -B -I`, child of the installer, adopted after that exits (inference); priority 0; inherits the ssh session's environment plus `LC_ALL=C` | `W/watch.out`, `W/watch.err` | a start that fails is not a stop: the installer goes on | 124, 125 (real watcher); failure not | exit 30; none for environment parity |
| 21 | record and print the PID, `install:468-470` | bash | `W/watch.pid` | no check; a cut before this leaves a live watcher without `watch.pid` | 124, 125; failure not | exit 30; poll4 `watch=no_pid` |
| 22 | wait 15 s, print priority, state, log, end of `watch.err`, `install:471-477` | bash; children `sleep`, `ps`, `tr`, `cat`, `tail` | nothing | nothing is asserted: **rc 0 also if the watcher has died or holds** | 124 (held), 125 (waiting; priority `0` asserted only there) | the sender has to read the printed lines; P2; exit 30 |

### 1c The watcher: load and gate

All of it is run by `python3 -B -I W/watch_241_v4.py W`, parent as in step 20, priority 0.

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 23 | load, read the pins, initial state `waiting_mx_end`, `watch:27-50` | watcher | nothing | exception: dies with a traceback in `watch.err`; no alert, no state | 002-089, 124, 125; failure not | exit 30 |
| 24 | log `watch_start`, `watch:328` (`log` 44-47) | watcher | creates or appends `W/watch.log` | exception: outside the gate's `try`, dies as 23 | 002-089, 124, 125; failure not | P2 (v4 start); exit 30 |
| 25 | save the state, `watch:330` (`save` 53-56) | watcher | `state.json.tmp` (truncated), renamed over `W/state.json` | exception: step 35 | 002-089, 124, 125; stop 077 | exit 30 |
| 26 | read M_X's PID, `watch:331` | watcher | nothing | missing or not a number: step 35, also when the record says success | 002-076, 078-089, 124, 125; stops 072, 073, 074 | Q241 `MX_JOB_PID 3011940` |
| 27 | look for M_X's record, `watch:333, 134-140` | watcher | nothing | absent: go to step 32 | absent: 004-007, 033, 066-071, 075, 125 | P3 (afterwards) |
| 28 | it must be a readable regular file, `watch:141-144` | watcher | nothing | `lstat` error, or not regular: hold (step 34) | not regular: 061-064. The `lstat` error branch (141-142): not | exit 30 |
| 29 | it must be strict JSON in UTF-8 (no duplicate key, no NaN or Infinity), `watch:145-149, 123-131` | watcher | nothing | hold. One read decides: a record caught while the job writes it (`job:150-158` is not atomic) holds too | 035-037, 050-052, 057-060, 065 | exit 30; P3 compares the record afterwards |
| 30 | it must have a text `state` equal to `completed_finished`, `watch:150-153` | watcher | nothing | hold | no state 038-046; another state 008-032, 034, 047-049, 076, 124 | exit 30; P3 |
| 31 | `result.terminal_state` must be `finished`, `watch:154-156` | watcher | nothing | hold | 053-056 | exit 30; P3 |
| 32 | no record: save `mx_checked`, sleep 300 s, `watch:339-340` | watcher | `state.json` | save error: step 35. Otherwise it waits without limit | 004-007, 033, 066-071, 075 (21 stand-in sleeps); 125 covers the first look only | poll4 `watch_stale` |
| 33 | after the sleep M_X's job must live (this account, exact script path in argv) or a record must be there, `watch:341-343, 160-168` | watcher; reads `/proc/PID` | nothing | neither: hold. Any OSError in that read counts as "gone" | gone 033, 066-071; alive 075; record and exit together 006; other account with a record 007 | Q241 `MX_ARGV_EXACT 1`; exit 30 |
| 34 | `hold_mx`, `watch:337-338, 342-343, 171-183` | watcher | creates `W/ALERT_mx_not_successful` ('x'); `state.json` with `held`, why, record; log `mx_not_successful` | it exits, launches and signals nothing. A failed write goes to `watch.err`; if that write fails as well it can die with the rest unwritten | 008-074, 076 (alert name taken), 077 (save fails), 124. Both writes failing: not | exit 30; poll4 `watch`, `watch_alert`, `watch_err` |
| 35 | any `Exception` inside the gate becomes a hold, `watch:344-346` | watcher | as 34, why begins `the gate failed:` | as 34. The alert's name is the same although M_X may have succeeded (074, 077) | 072, 073, 074, 077 | exit 30; `hold_why` |
| 36 | success: save `mx_terminal`, log `mx_ended`, `watch:334-335, 347-348, 157` | watcher | `state.json`, `watch.log` | exception: **outside the `try`**: dies, no alert, no `held` | 002-007, 078-089; failure not | P2, P3; exit 30 |

### 1d The watcher: first card wait, start check, stop

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 37 | enter `do_arm`, phase `waiting_card`, tag b2, `watch:349, 263-266` | watcher | `state.json` | exception: dies | 002-007, 078-089; failure not | exit 30 |
| 38 | wait for GPU1 (free >= 16384 MiB, no MPS, no process of this account), `watch:267, 251-260, 59-92` | watcher; children `nvidia-smi`, 60 s limit each, every 300 s | `state.json` (cards, time) | no limit on the wait. Time limit, decoding or parsing error: dies. A failed query is not seen: no card rows means wait; a failed table alone means "no MPS, no own process" (RT-5) | waits then starts 085; MPS 086; own process 087; passes 002-007, 078-085, 088, 089. Failed queries not | Q241 saved the real output of both queries; none for failures; the job asks again (step 85) |
| 39 | phase `smoke`, `watch:268-270` | watcher | `state.json` | exception: dies | 002-007, 078-085, 088, 089 | exit 30 |
| 40 | the start-check script by its pin, `watch:271, 104-105, 95-101` | watcher | nothing | differs: `RuntimeError`, **dies**: traceback, phase `smoke`, no alert | 002-007, 078-085, 088; stop 089 | P1; exit 30 |
| 41 | run the start-check script, `watch:106` | `bash --noprofile --norc`, child of the watcher, priority 0, stdin null, 1800 s limit | what that script writes below `S2` (script not read here) | its stops: step 43. Time limit: only bash is killed and the watcher dies; a started job is left (inference) | 002-007, 078-085, 088 (real script, job stand-in); time limit not | at run `watch:99` for its bytes; none for its behaviour |
| 42 | keep its output, parse `job_pid=` and `STOP`, `watch:107-112` | watcher | `W/start_<run id>.out` (truncated or created); log `start_script` | write error: dies | 002-007, 078-085, 088; failure not | none (P2 names the arm's line only) |
| 43 | a STOP or no PID: hold, `watch:272-274` | watcher | phase `held`; later `watch_end` (step 99) | exits; no alert; `S2` as far as the script came | not | exit 30; poll4 `watch=held` |
| 44 | the start check's job, entry and workers train | job detached by that script; priority 0 by inheritance (inference) | below `S2` | a terminal record, or the watcher's stop | stand-in only | none; P2 has the steps' outcome `smoke_passed` and its peak |
| 45 | every 30 s count step rows, look for a record, until 50 rows, a record or 4 h, `watch:275-282, 186-190, 115-117` | watcher | `state.json` | unreadable or half-written record, or read error: dies; the start check may run on | 002-007, 078-085, 088; 4 h and read errors not | exit 30; poll4 `smoke_left` |
| 46 | 50 rows and no record: read peak and step times, `watch:283-284, 193-209` | watcher | nothing | an unparsable line in the timing file, which is still being appended to: **dies before any stop signal, the start check runs on** (RT-3) | 002-007, 078, 079, 082-085, 088 (closed stand-in files); failure not | none before; exit 30; `smoke_left` |
| 47 | stop it: SIGTERM to the entry's processes, up to 120 s, SIGTERM to the job, up to 120 s, `watch:285, 228-248, 212-225` | watcher; scans `/proc`; picks this account's processes whose command line contains the smoke code path and a program name | signals; log `smoke_term`, `smoke_stopped` | a process that exits before its signal: `ProcessLookupError`, dies. Survivors: step 48 | control flow with a synthetic process table and recorded signals: 002-007, 078, 079, 082-085, 088. Real matcher, real signal, survivors: not | none; exit 30 and `smoke_left` on failure |
| 48 | save and log `smoke_passed`, then the verdict, `watch:286-292` | watcher | `state.json`, `watch.log` | left, peak unknown or above 16384: hold without alert; `S2` left. **`smoke_passed` is logged before this verdict** | pass 002-007, 078, 079, 083-085, 088; peak above 082; left and unknown peak not | P2 (peak); exit 30 |
| 49 | `stopped_card` or `never_started` with 0 rows: log and repeat 37-48 as b3, `watch:293-295` | watcher | log `smoke_card_stop` | continues | 078, 079, 081 | none needed |
| 50 | both stopped on the card: hold, `watch:300-302` | watcher | phase `held`, "three smoke attempts" (there are two) | exits; no alert; both `S2` left | 081 | exit 30 |
| 51 | any other end, or 4 h: stop it if there is no record, hold, `watch:296-299` | watcher | signals as 47 if no record; phase `held` | exits; no alert; `S2` left. The why says "before 50 steps" also if a record came after 50 | 080 (`run_failed`); 4 h not | exit 30 |

### 1e The watcher: second card wait, start of the arm's script

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 52 | phase `waiting_card_for_launch`, wait as 38, `watch:303-304` | watcher; `nvidia-smi` | `state.json` | as 38 | passes at once 002-007, 078, 079, 083-085, 088; waiting here: not (085-087 block the first wait) | poll4 `watch_phase`; none for a wait without end |
| 53 | phase `launching`, `watch:305-306` | watcher | `state.json` | exception: dies | 002-007, 078, 079, 083-085, 088 | exit 30 |
| 54 | the arm's script by its pin, `watch:307, 104-105, 95-101` | watcher | nothing | differs: **dies**, phase `launching`, no alert, nothing of M_Y written | 002-007, 078, 079, 083-085; stop 088 | P1; exit 30 |
| 55 | run the arm's script, `watch:106` | bash, child of the watcher, priority 0, stdin null, 1800 s limit | steps 56-79 | time limit: only bash is killed, the watcher dies, no `start_<id>.out`; what had started is left | 002-007, 078, 079, 083-085; time limit not | exit 30 |

### 1f The start script (1-8 and 6b)

All of it is run by that bash, child of the watcher, priority 0 except step 69. It has `set -u`, no `set -e`, no `set -C`.

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 56 | settings and paths, `start:3-12` | bash | nothing | none | F, 083 | A5 (the script's members) |
| 57 | print card table and host, `start:13-14` | bash; `nvidia-smi`, `head`, `hostname`, `date` | nothing | a failure is not a stop | F, 083 | none |
| 58 | **1** target folders absent, `start:15-16` | bash | nothing | `STOP`, rc 3, nothing left; watcher holds (step 81) | F, 083; stop 117 (code folder); runtime alone not | Q241 and C241: absent then |
| 59 | **2** read the card, `start:17-26` | bash; children `nvidia-smi`, `tr`, `grep`, `sed` | nothing (SNAP kept for step 74) | other bus: STOP. Too little free or MPS: **no stop**, reason `none_qualified_bound_first_card_job_waits`. A failed query is not checked: bus STOP, shell abort without STOP, or passing on (RT-5) | F, 083; stop 122; not-qualified branch and failed query not | Q241 saved the real answers of lines 19-22; D9 (line 1); step 85 |
| 60 | **3** space below `/home/thsxw`, `start:27-28` | bash; `df` | nothing | STOP, nothing left | F, 083; stop 123 | Q241 saved the real `df` value; at run `start:28` |
| 61 | **4** 20 H5 by size and mtime, `start:29-54` | bash; `stat` | nothing | STOP, nothing left | F, 083; stop 119 | at run `start:54`; C241 `H5` lines |
| 62 | **4** 20 links, `start:55-79` | bash; `readlink`, `grep` | nothing | STOP, nothing left | F, 083; stop 118 | at run `start:79`; C241 `LINK` lines; C1-C5 as a group |
| 63 | **5** 20 formal and 20 filtered `file_list.pkl`, `start:80-128` | bash; `sha256sum`, `cut`, `sed` | nothing | STOP, nothing left | F, 083; stop 120 (a filtered list); a changed formal list not | at run `start:128`; C241; C1-C5 as a group |
| 64 | **6** the arm's manifest, `start:129-130` | bash; `sha256sum` | nothing | STOP, nothing left | F, 083; stop 121 | at run `start:130`; C241; C1-C5 as a group |
| 65 | **6b** 16 pre-start files by SHA, `start:131-154` | bash; `sha256sum -c` | nothing | STOP, nothing left | F, 083; stops 112-115 (4 of the 16 changed) | at run `start:154`; C241 holds the 15 `RB` files (compared by `extract_effects.py` E3); the probe is not on 241 yet, `install:461` and P1 |
| 66 | **6b** first write: make `PRE`, `start:155` | bash; `mkdir` | `Y/prestart` | exists or fails: STOP. **From here a stop leaves `PRE`, which `install:17` and `start:155` refuse: a new attempt needs a ruling** | F, 083; stop 116 (exists); mkdir failure not | exit 30 |
| 67 | **6b** CPU probe, `start:156-160` | `timeout 300 env` (two variables unset, no GPU visible), then the entry's interpreter `-B -I`, priority 0 | `PRE/cpu_probe.err`, `PRE/cpu_probe.txt` | rc not 0, time limit included: STOP; `PRE` left | F, 083 (probe stand-in); stop 108; real probe, time limit not | at run `start:160`; D9 |
| 68 | **6b** CPU state, `start:161` | bash | nothing | not unset, unset, AVX2, 2.11.0+cu128: STOP; `PRE` left | F, 083; stops 109-111 | at run `start:161`; D9 |
| 69 | **6b** rebuild, `start:162-163` | bash subshell in `RB`; `timeout 600 env`, then `nice -n 19` python `-B diag_init.py`: **priority 19**, no GPU visible | `PRE/rebuild.out`, `PRE/rebuild.err`, `PRE/rebuild/...` (by `diag_init.py`, not read here) | rc not 0, time limit included: STOP; `PRE` left | F, 083 (stand-in); stop 107; real rebuild, time limit not | at run `start:163`; D10 |
| 70 | **6b** rebuild = 11-22's in seven fields, `start:164-170` | bash; `grep`, `sed`, `sha256sum`, `cut` | nothing | STOP; `PRE` left | F; stops 083, 098-106 | at run `start:170`; D10; Q241 ran the `field` construct on named files |
| 71 | **7** make the folders, `start:171-172` | bash; `mkdir` | `WD`; `DDIR` with `frozen configs logs job control` | STOP `mkdir`; `PRE` and part of them left | F; stop not | at run `start:172`; exit 30 |
| 72 | **7** write the payload, `start:173-7675` (not read here) | bash and its children | the files that `start:7677-7696` names, below `DDIR` | stops inside these lines: not read here; wrong bytes: step 73 | F; failure not | at run `start:7700`; A5; `extract_effects.py` on the plain text |
| 73 | **7** 20 deployed files by SHA, `start:7676-7700` | bash; `sha256sum`, `sed` | nothing | STOP "deployed bytes differ": `PRE`, `DDIR`, `WD` left, no job | F (096: same bytes as the pinned script's); stop not | A5, B2, B3, B4, B5, B8 |
| 74 | **7** three-line start record, `start:7701` | bash | `DDIR/job/start_gpu.txt` | no check. Line 1 is older than the rebuild: up to 900 s by the two limits | F (093, 094 check three lines: first by prefix, interpreter value not compared); failure not | D9 |
| 75 | **7** read-only modes, `start:7702` | bash; `chmod` | modes of the deployed files and the record | no check | F; failure not | none |
| 76 | **8** go to `DDIR`, `start:7703` | bash | nothing | fails: rc 3 **without a STOP line**; watcher holds, stops `[]` | F; stop not | exit 30 |
| 77 | **8** start the job detached, `start:7704` | `nohup setsid env` (two variables unset) python `-B -I -S job_formal_local.py`; child of this bash, adopted later (inference); priority 0; cwd `DDIR`; SIGHUP ignored | `DDIR/job/job.out`, `job.err` | an exec failure is no stop: a PID is still printed | F with a job stand-in (096, 097: same argv, environment and priority between the compared runs); real job not | D1, D2; exit 30 |
| 78 | **8** print and record the PID, `start:7705` | bash | `DDIR/job/job.pid` | no check | F; failure not | P2 (PID = `job.pid`); poll4 `my_job` |
| 79 | **8** wait 10 s, print processes and ends of the job's two files, end, `start:7705-7707` | bash; `sleep`, `ps`, `grep`, `tail` | nothing | none; rc of the last echo | F | none |
| 80 | back in the watcher: keep the output, log, `watch:107-112` | watcher | `W/start_cl417-my-s20261007-v1.out`; log `start_script` | write or decoding error: dies, with the job possibly running | 002-007, 078, 079, 083-085; failure not | P2; exit 30 |
| 81 | a STOP or no PID: hold, `watch:308-310` | watcher | phase `held` | exits; no alert; residue of the step that stopped | 083; no PID without STOP not | exit 30 |

### 1g The job (gate, entry, workers); in parallel with steps 79-81 and 94-99

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 82 | import: payload and job record by SHA, `job:37, 1009-1019, 73-78` | job, priority 0 | nothing (a traceback goes to `job.err`) | exception: **exits without a terminal record**; the watcher can still write `launched` | not (stand-in in F) | B5, B8; exit 30 once launched |
| 83 | `job_start` with the start record, `job:992-995, 974-982` | job | `job.out` | the record decides nothing | not | D9 (`job_start.start_gpu` = the file) |
| 84 | precheck: decisions, no stop request, `job:896-906, 812-836` | job | on stop `DDIR/job/terminal.json` (exclusive, not atomic) | `stopped_precheck` | not (the state only as an injected M_X record: 012, 013) | A6 (control empty); B2; exit 30 |
| 85 | gate: the bound card, `job:907-910, 308-323, 238-305` | job; children `nvidia-smi`; reads `/proc/PID/status` | `gpu_gate` rows in `job.out` | MPS, own process, failed query, card or owner not as bound: `stopped_card`. Too little free: waits to the payload's limit, then `never_started` | not (078, 079, 081, 084 inject the states) | D2 and exit 20/30 for the outcome; none for the gate's behaviour |
| 86 | local budget, `job:911-918, 329-345` | job; `statvfs` | `job.out` row | `stopped_local_budget` | not (injected state: 014, 015) | exit 30 |
| 87 | write and read back the run's config, `job:919-922, 162-168` | job | `DDIR/configs/cl417-my-s20261007-v1.json`, 0444 | exception: `stopped_step` (`job:999-1003`) | not | B1, B1k, B1r |
| 88 | start the launcher, `job:923-928, 475-486` | job; child in a session of its own, priority 0, stdin null, cwd `DDIR`; the bound keys and the two CPU variables taken out of the environment | `DDIR/logs/<id>.stdout`, `.stderr` (exclusive) | exception: `stopped_step` | not | D1, D2 |
| 89 | launcher: config, interpreter, four `.pth`, entry code, environment, `launcher:101-127, 53-98` | python `-B -I -S entry_launcher.py`, child of the job | nothing | refused: exit 8, hence a job failure with a record. An inherited variable with another value than bound refuses; other variables pass unchanged | not | at run the launcher's own refusals; B1; D4 |
| 90 | launcher becomes the entry, `launcher:130-134` | the same PID, `execve` to the interpreter `-B train_entry.py` (normal site) | nothing | exec error: traceback, job failure | not | D1 |
| 91 | entry: seed, build, train (`train_entry.py`, not read here) | child of the job, priority 0, own session | below `WD`; the job reads there a run record, events, step, exposure, timing, manifest, lineage, budget and end files (`job:525-731`) | its exit code goes to the job | not | exit 20 until run record, `device` event, a step row and an open H5; then D4, D7s, D8 |
| 92 | loader workers | children of the entry, in its session (`job:221`); number from the payload; priority by inheritance (inference) | not read here | not read here | not | exit 20 until an H5 is open in the entry's tree; D8 |
| 93 | sampler while the entry runs, `job:490-496, 424-467` | job; child `nvidia-smi` | rows in `job.out` | a failed query is counted; nothing is signalled | not | none |

### 1h The watcher's 120 s look and end; the job's end

| no. | step, file:line | process: who runs it, parent, priority | writes | what stops it, and what that leaves | rehearsed | check on 241 for the unrehearsed part |
|---|---|---|---|---|---|---|
| 94 | sleep 120 s, `watch:311` | watcher | nothing | killed here: dead, phase `launching`, M_Y may run | 002-007, 078, 079, 084, 085 (stand-in sleep) | exit 30; poll4 `watch=gone` |
| 95 | look for the arm's record, `watch:312-315` | watcher | on a record phase `held` | hold without alert; half-written record: dies | 002-007, 078, 079, 085; stop 084; half-written not | exit 30; poll4 `my_terminal` |
| 96 | phase `launched`, `watch:316` | watcher | `state.json` | exception: dies, phase `launching` | 002-007, 078, 079, 085 (their stand-in job is not required to be alive); failure not | exit 30 if the job is gone |
| 97 | log `arm_launched`, `watch:317-318` | watcher | `watch.log` | exception: exits, phase `launched` | 002-007, 078, 079, 085; failure not | P2 |
| 98 | return from `do_arm`, `watch:349` | watcher | nothing | none | 002-007, 078-085 (returned) | none needed |
| 99 | `watch_end`, save, exit, `watch:350-351` | watcher | `watch.log`, `state.json` | exception: traceback | 002-007, 078-085; failure not | poll4 `watch=done` or `held`, `watch_err` |
| 100 | the job's end, after training or at any stop, `job:929-971, 985-989, 999-1006` | job | `DDIR/job/terminal.json`; rows in `job.out` | never signals or restarts. A failed write leaves no record | states 001 (static), 008-029 (`finish`); `main` with a replaced `do_run` 002, 030, 032, 033. Real acceptance not | poll4 `my_terminal`, `my_job`; exit 30 |

## 2 The process tree

- lead's local Python `ssh_log.py`, then local `ssh` (refused before that for this installer, point 1)
  - on 241: `bash -s`, the installer, priority 0; short children; ends after about 15 s of its last wait
    - `python3 -B -I ... --dry`, ends; child `nvidia-smi`
    - **watcher v4**: detached by `nohup setsid`, priority 0, lives until hold, death or launch
      - `nvidia-smi`, every 300 s while it waits for a card
      - bash, start-check script b2, then b3 only after a card stop
        - the start check's job, detached; its entry and workers: stopped by the watcher with SIGTERM
      - bash, the arm's start script, priority 0
        - probe: priority 0, ends before the deploy
        - rebuild: priority 19, ends before the deploy
        - **job** `job_formal_local.py`: detached, own session, priority 0
          - `nvidia-smi`: gate, then samples
          - **launcher, which becomes the entry** (same PID): own session, priority 0
            - **loader workers**: the entry's children

That detached processes are adopted by init or a subreaper when their parent ends is an inference. The watcher has no hold on the job after step 99, and nothing restarts the watcher.

## 3 Every way to a hold or a silent death found in the code

"Every" is bounded by reading: the package, the job, the launcher and the review's list; `train_entry.py`, `diag_init.py`, the payload and the start-check scripts were not read.

- poll4 and post-start columns follow SPEC_PART5.md A.2 and B.
- **1p** = at the first probe after the write or exit, so within one poll interval, plus at most 5 s until the waiter returns it. The interval's value is poll3's and is not in the files read here.
- A post-start exit is seen only when the lead runs that check.
- CL534 section 4 (any gate exception or half-written record holds M_Y, shown within one poll interval) is shown by rows G1-G7: 1p after the hold is written. The watcher itself may take up to 300 s of its sleep to notice the cause.
- `held` takes precedence over `gone`; `hold_why` accompanies every event and is no trigger.

| id | way, file:line | alert file | rehearsed | poll4 field = value | post-start exit | how fast |
|---|---|---|---|---|---|---|
| S1 | the wrapper refuses, `ssh:35` | no | not | **NO ALARM**: `watch=absent` | 20 | only in the sender's output, at once |
| S2 | installer STOP before `mkdir`, `install:5-24` | no | 126, 128-135 | **NO ALARM**: `watch=absent` | 20 | only in the sender's output (the wrapper's own rc is 0) |
| S3 | installer STOP at an existing `W`, `install:15` | as found | 127 | whatever that `W` shows | as that `W` shows | 1p if it is an alarm value |
| S4 | installer stops or is cut between `install:25` and `:469` | no | not | `watch=no_pid` (also briefly during a good installation, if a probe falls there) | 30 | 1p |
| S5 | watcher dies on loading or at its first log, `watch:27-41, 328` | no | not | `watch=gone`; `watch_err=nonempty` if it printed | 30 | 1p |
| G1 | M_X ended in another state, `watch:152-153` | yes | 008-032, 034, 047-049, 076, 124 | `watch=held`, `watch_phase=held`, `watch_alert=present` | 30 | 1p |
| G2 | record malformed or half written, `watch:148-151, 154-156`; also a success caught while being written | yes | 035-060, 065 (060 = being written) | as G1 | 30 | 1p |
| G3 | record not regular, `watch:143-144` | yes | 061-064 | as G1 | 30 | 1p |
| G4 | record's `lstat` fails, `watch:141-142` | yes | not | as G1 | 30 | 1p |
| G5 | M_X's job gone without a record, or its `/proc` read fails, `watch:341-343, 166-167` | yes | 033, 066-071; read error not | as G1 | 30 | 1p |
| G6 | any exception in the gate, `watch:344-346` (PID file, save, anything else) | yes, named "not successful" | 072-074, 077 | as G1; `hold_why` begins `the gate failed:`. If the save failed: alert present with an older phase, `watch_err=nonempty` | 30 | 1p |
| G7 | the alert cannot be written, `watch:175-178` | old or none | 076 | `watch_phase=held` by the save; `watch_err=nonempty`; `watch=held` | 30 | 1p |
| G8 | hold writes and stderr fail together, `watch:171-183` (RT-1) | none or empty | not | `watch=gone`, or `held` if an empty alert exists | 30 | 1p |
| G9 | `SystemExit`, interrupt, signal, out-of-memory stop, reboot: not an `Exception` | no | not | `watch=gone` (`watch_err` may be empty) | 30 | 1p once the host answers |
| G10 | watcher alive but hung, any phase | no | not | `watch_stale=yes` | 20, not 30 | state older than 2400 s, then 1p |
| G11 | M_X's job lives, its run hangs, no record ever | no | 075 shows only that the watcher goes on waiting | **NO ALARM** in poll4's new fields | 20 | not shown by them |
| A1 | exception after the gate's success, `watch:347-348` | **no** | not | `watch=gone`, phase still `waiting_mx_end`, `watch_err=nonempty` | 30 | 1p |
| A2 | the card never qualifies, or the card query keeps failing with an rc only, `watch:251-260, 60` | no | 086, 087 (first wait); failing query, second wait not | **NO ALARM**: alive, state renewed every 300 s; only the phase's `CHANGE` on entering | 20 | not shown |
| A3 | `nvidia-smi` passes 60 s, or its answer cannot be decoded or parsed, `watch:60, 68, 77` | **no** | not | `watch=gone`, `watch_err=nonempty` | 30 | 1p |
| A4 | a script differs from its pin, `watch:99-100` | **no** | 089 (b2), 088 (arm): they pass by expecting this death | `watch=gone`, `watch_err=nonempty`, phase `smoke` or `launching` | 30 | 1p |
| A5 | a start script passes 1800 s, `watch:106`; its output cannot be decoded or saved, `watch:106-111` | **no** | not | `watch=gone`, `watch_err=nonempty`; a started job: `smoke_left=yes` or `my_job=alive` | 30 | 1p after the exit (1800 s for the time limit) |
| A6 | start-check script STOP or no PID, `watch:272-274` | no | not | `watch=held`, `watch_phase=held` | 30 | 1p |
| A7 | start check ended otherwise, `watch:296-299` | no | 080 | as A6 | 30 | 1p |
| A8 | start check reaches 4 h (wall clock, `watch:281`), for example a job waiting for the card if the payload's limit is longer (RT-6, not verified) | no | not | as A6 | 30 | about 4 h plus the stop (up to 240 s), then 1p |
| A9 | both start checks stopped on the card, `watch:300-302` | no | 081 | as A6 | 30 | 1p |
| A10 | peak above 16384, peak unknown, or processes left, `watch:289-291` | no | 082 (above); the others not | as A6; `smoke_left=yes` if its job or a child of that job lives | 30 | 1p |
| A11 | a record or log of the start check cannot be read or parsed, `watch:117, 186-209` | **no** | not | `watch=gone`, `watch_err=nonempty`; `smoke_left=yes` while it runs on | 30 | 1p |
| A12 | a signal of the stop fails, `watch:232, 240` | **no** | not | as A11 | 30 | 1p |
| A13 | any save or log after the gate fails, `watch:266, 270, 280, 288, 303, 306, 309, 316` and the like | **no** | not | `watch=gone`, `watch_err=nonempty` | 30 | 1p |
| A14 | arm script STOP: 16, 25, 28, 54, 79, 128, 130, 154, 155, 160, 161, 163, 170, 172, 7700 (and any inside 173-7675, not read) | no | through the watcher 083; the script alone 098-123; 172, 7700 not | `watch=held`, `watch_phase=held` | 30 | 1p |
| A15 | arm script ends without STOP and PID: `start:7703`, a shell abort, a killed shell | no | not | as A14, why with stops `[]` | 30 | 1p |
| A16 | a terminal record of M_Y within 120 s, `watch:312-315` | no | 084 | as A14; `my_terminal=present` already before that | 30 | 1p |
| A17 | that record is half written, `watch:117, 312` | **no** | not | `watch=gone`, `watch_err=nonempty`, `my_terminal=present` | 30 | 1p |
| A18 | watcher dies after the job started and before `launched`, `watch:311-316` | **no** | not | `watch=gone`, `my_job=alive`: M_Y may train while this is a HOLD | 30 | 1p |
| J1 | job dead without a record: exec, import refusal, kill, failed write of the record | no | not (`launched` with an ended stand-in is accepted in 002-007) | `my_job=gone`, also before `launched`; `watch=done` afterwards | 30 once launched; 20 in the 120 s before | 1p |
| J2 | job stopped: precheck, card, budget, run failure, acceptance, disturbed | no | not as M_Y's, except injected 084 | `my_terminal=present` (a successful end raises it too, by design) | 30 once launched | 1p |
| J3 | job waits for the card, `job:319-323` | no | not | **NO ALARM**: `my_job=alive`, `my_stale=none` until a step log exists; at the limit J2 | 20 | not shown until the limit |
| J4 | launcher refuses, `launcher:142-144` | no | not | through J2 (`my_terminal=present`) | 30 once launched | 1p after the job's record |
| J5 | entry hangs before its first step row | no | not | **NO ALARM** (`my_stale=none`) | 20 | not shown |
| J6 | entry hangs or stops logging after the log exists | no | not | `my_stale=yes` | 20, or the checks' result: one look cannot show a later hang | 1800 s, then 1p |
| J7 | job dies, entry runs on in its own session (inference) | no | not | `my_job=gone` | 30 once launched | 1p; no acceptance or record will follow |
| J8 | write fails after `launched`, `watch:317, 350-351` | no | not | `watch=done`, `watch_err=nonempty` | checks run (P2 needs `arm_launched`) | 1p |

Two limits of these fields (inferences from their definitions): an entry of a start check that outlived its job is no longer a child of it, so `smoke_left` can say `no`; and a poll that is itself stopped shows none of the rows.

## 4 The complete behavioural difference from v3

Watcher, from `watch_241_v3.py` and the diff; `v3:n` is a line of the former.

| no. | v3 | v4 | cases |
|---|---|---|---|
| 1 | any truthy terminal record starts the M_Y sequence (`v3:260, 272-274`) | only `state` `completed_finished` with `result.terminal_state` `finished` | 002-007; holds 008-032, 034, 047-049, 053-056; v3 controls 090, 091 |
| 2 | a falsy record (`{}`, `null`, `false`, 0) reads as "no record" | hold | 039-041 |
| 3 | a truthy record that is no object dies at `.get` (`v3:273`) | hold | 038, 042, 043 |
| 4 | an unparsable, unreadable or undecodable record dies in `json.load` (`v3:112`) | hold | 035-037, 052, 057-060, 065 |
| 5 | duplicate keys, NaN and Infinity are accepted | hold; a successful record with such a value anywhere holds too (RT-15) | 050, 051 |
| 6 | non-regular records are followed: a link to a record can start it, a dangling one reads as none, a folder dies, a fifo blocks | hold | 061-064 |
| 7 | an `lstat` or `stat` error of the record reads as none (`os.path.exists`) | hold | not |
| 8 | the record is read again after the decision (`v3:260, 272`) | the record that was judged is the one saved and logged | not asserted |
| 9 | alive = `job_formal_local.py` as a substring of that PID's command line, any account | this account and M_X's exact script path as an argv element | 067-069, 071; control 092 |
| 10 | gone with a falsy record: hold as "gone" | "gone" only if the record is absent; otherwise the record is judged | 006, 007 |
| 11 | an exception in the gate (PID file, save, read) ends the process | hold with `the gate failed:` | 072-074, 077 |
| 12 | `ALERT_mx_job_gone_without_terminal`, time only, overwriting, for "gone" only | `ALERT_mx_not_successful`, time and why, exclusive, for every hold of the gate. The old name is never written, though the docstring still names it (`watch:6-7`) | 008-074, 076, 124 |
| 13 | a failed hold write ends the process | alert, save and log are tried one by one, failures printed to stderr (unless that fails) | 076, 077 |
| 14 | log `mx_job_gone_without_terminal` with the PID | log `mx_not_successful` with the why; the state also keeps the record of a hold | 008-074, 124 |
| 15 | `watch_start` says v3; scripts and pins from `ctl/watch3`; dry-run text v3 | v4; `ctl/watch4`; dry-run text v4 | 124, 125 |

Everything from `do_arm` on, and the card, start and stop functions, is v3's text. Their faults (A1-A18) are inherited. The watcher's docstring calls all of the above "one change of behaviour".

The package beyond the watcher:

| no. | before | now | cases |
|---|---|---|---|
| 16 | **watcher at priority 10** (v3's installer used `nice -n 10`, says `install:4`; that installer was not read), so M_Y would have inherited 10 | **priority 0** for the watcher, both start checks, the arm's script, job, entry and workers; the installer refuses any other (Q241: M_X's job has `ni=0`). This is a change of scheduling and errs in neither direction | 096, 097, 125, 126 |
| 17 | arm script 7ece89f9 | fd95500e: step 6b inserted (16 files checked, `PRE` made, probe, rebuild at priority 19), with six new stops (154, 155, 160, 161, 163, 170) | 083, 093, 094, 098-116 |
| 18 | one-line start record, which the job emits | three lines: card, CPU, rebuild | 093, 094 |
| 19 | card read shortly before the deploy | up to 900 s more (two time limits) between the card's reading and the deploy; the job reads the card again | not |
| 20 | no prestart folder | `Y/prestart` is a precondition (absent) of installer and script, and stays after a stop | 116, 132 |
| 21 | start-check scripts | unchanged bytes, copied into `ctl/watch4` | 124, 125, 129 |

Deployed bytes, the job's argv, environment, cwd and priority are the same from the old and the new arm script in the sandbox (095, 096). The other differences between the two installers are not stated here, because v3's was not read.

## 5 What the rehearsal does not cover, and the check on 241

| part | before sending | at run, before the job | after the launch | left uncovered |
|---|---|---|---|---|
| real torch | AB: on 11-22 torch 2.11.0+cu128, AVX2, 24 threads, three rebuilds equal (54 checks PASS) | `start:161` (version, capability), `start:170` (version, capability, threads, digests) | D9, D10; D7s (seeded states) | real torch on the GPU in the entry beyond D7s and the source digests D4: none |
| probe | none: never run on 241 in the named records, and absent there. Its source and torch call are unexercised | `install:461` and `start:154` (bytes), `start:160-161` (first real run) | P1, D9 | before M_X has ended and the start check has passed: none for its execution |
| rebuild | AB (the 11-22 run); C241 (the 15 files' digests, compared by `extract_effects.py` E3); Q241 (the shell's `field` construct) | `start:154, 163, 170` (first run of this exact invocation and output folder) | D10 | before that moment: none for this invocation |
| transport through `ssh_log.py` | **none, and the wrapper would refuse this installer (point 1)**. 124-135 cover `bash -s` in the sandbox only | `install:24, 461` (bytes of what it copies and writes) | P1, P2; the sender reads `install:470-476` | the sending itself: none. The wrapper's rc 0 proves nothing about the installer |
| environment parity with M_X v2 | none: M_X's environment is in none of the named records (Q241 has uid, `ni`, argv). 096 and 097 compare sandbox runs with each other | the launcher sets or checks only the bound variables (`launcher:73-89`); the two CPU variables are unset (`start:7704`, `job:924`) | D2 (those two variables for certain; the rest is v31's D2, not read here); D1 (priority 0); D9 | every other inherited variable, signal masks and limits: none shown |
| `nvidia-smi`, shell tools, interpreter versions | Q241: real outputs and versions (bash 5.1.16, watcher Python 3.10.12, the same two as R02's) | each step's own stop, where it has one | D9 (interpreter, card line) | behaviour on a failed query: none (RT-5) |
| signals of the start check's stop | none | none | P2 (`smoke_passed`, which is logged before the verdict on leftovers) | real matcher, signals and survivors: none |
| job gate, launcher, entry, loader workers | AB covers model initialisation by a separate program only | their own refusals | B1-B5, B8, D1, D2, D4, D7s, D8, exit 20/30 | order of the samples: none here (D8 compares a set and a count) |
