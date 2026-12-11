

## 6 Lead's completion (2026-11-23), after the rehearsals

Sections 0-5 above were written from the specification, before poll4 and the post-start check had run. This section completes what they left open. Where they differ, this section governs.

### 6.1 The installers' full difference (section 4 had NOT MET)

From `launch/install_watch3_241.sh` (ae7ad32ef91dd51032439e44d7b913c68c1c75eab8b26779e7a8e2b98c8ea24c), lines 1-9 and 31761-31775.

| no. | v3's installer | v4's installer |
|---|---|---|
| 22 | no `nvidia-smi` | first command `nvidia-smi`; stops if it fails (line 5) |
| 23 | `nohup setsid nice -n 10` (31773) | `nohup setsid`, and refuses unless its own priority is 0 (14, 467) |
| 24 | refuses only if `ctl/watch3` exists or a watcher runs | also refuses if any of five M_Y paths exists (17) |
| 25 | carries all five files as base64 | copies the two start-check scripts from `ctl/watch3` by SHA (18-27); carries the watcher, probe, pins and inserted lines as plain text; splices the arm script from v3's copy; checks six SHAs (461) |
| 26 | does not look at the dry run's exit | stops if the dry run fails (464-465) |
| 27 | prints `job_pid=` for the watcher | prints `watch_pid=` and `watch_priority=` (470-472) |

### 6.2 How fast (section 3 had no interval)

- poll4 runs with a 300 s pause between probes. poll3, with the same loop and pause, has gaps of 302-318 s between its saved probe times so far (`records/report_facts_01`).
- An event is written on the probe that sees it. The waiter looks every 5 s.
- The watcher itself looks at M_X every 300 s, so the cause of a hold can precede the hold by up to that.

### 6.3 What section 5 left to be compared

- E3: the 15 `rebuild_cl526_01` digests in the arm script equal the read of 241 of 2026-11-22 23:41-23:42 (`records/effects_01`, PASS, 15 items). The probe is not on 241 until the installer writes it (E4).
- The transport refusal is computed with the wrapper's own rules on the installer's text: lines 61, 260 and 268 (`records/effects_01/out/SSH_RULES.txt`). Nothing was sent.
- The post-start collector and the poll4 probe pass those rules. The collector has run read-only on 241 twice (ssh_log #1896 and #1897). The poll4 probe has not run on 241.
