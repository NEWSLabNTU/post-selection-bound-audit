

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
