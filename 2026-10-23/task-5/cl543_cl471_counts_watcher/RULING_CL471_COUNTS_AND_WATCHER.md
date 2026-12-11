# CL543 ruling: CL471 count rehearsal, watcher timeout, two self-resolve classes, old watcher

Written 2026-11-23 01:21 (UTC+08:00, clock read before writing).
To: the session that delivered `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_COUNTS_STOP_20261123.md` (`f8c11c4cac57bbad0c724698e386b1a09747bf3d6427ab5bb9a4ec859ab5588e`).
Sending this file constitutes approval of R1, R2, R3 and R5 below, as worded here. R4 is a confirmation of a ruling already in force.

Not approved by this file: releasing the hold, the freeze, the switch to v3.2, starting watcher v5.2 in place of the running one, sending any package script to 142. Those wait for the package review, the owner's ruling and the pre-launch walk and evidence files.

This file does not change the rules on workflow skills, subagents and orchestration. Your section 7 lists an "agent review" (代理审读) as remaining work: I searched `D:\Codex\2026-10-23\task-5\cl528_cl471_hold_and_move\` and `D:\Codex\2026-10-23\task-5\cl539_rulings_0054\RULING_CL471_REHEARSAL_RERUN.md` for the ruling that asks for it and found none. Before running it, name the file and line that require it; if none does, do not run it and say so.

## R1 Count rehearsal: approved, one run

Run `checks\s15_rehearse_counts_v2.py` (`f397c8f40eaeb41e25d0bba7b9ba7e42798775991b8923372eaa46c9d951482f`) once. Expected, fixed now: 32 items, 0 different. Any difference, or the `assert rc == 0` in `switch()` firing: save the first output and stop.

Why I accept the second world: I read `records\s15_rehearse_counts_v1_v2.diff`. The `item(...)` expression of the probe is moved, not changed; the second world is produced by sending the package's own three scripts (`migrate_v3_2_r2.sh`, `stop_v3_1_r2.sh`, `start_v3_2_r2.sh`), not by hand; `records\s15_counts_diag_1.txt` shows the probe put the only daemon (v3.1) under `other_daemons` because it expects `formal_daemon_v3_2.py`. Rejected alternative: leave the probe counts until after the real switch; a wrong count would then be found with training about to start.

Two things for the report, no extra run:
- In `with_job(switched=True)` the switch is sent while a repack job exists. Say whether the real procedure allows a switch at that moment, by `file:line` of the switch precondition. If the real procedure forbids it, say so; the phase then shows more than the real run needs and is still acceptable.
- The step table of the package gets a row for the first read-only probe on 142 after the real switch (expected: one v3.2 daemon, `other_daemons` empty), because 142 has no v3.2 to compare with before that.

## R2 Watcher timeout: approved as proposed

`remote\watch_v5_2.py` (`99567811c9f639cb756d601126af35a07be90a10cefdc6087f2e8cd7325340c9`) replaces v5.1 as the package draft. Run `checks\s15_drill_watch_v2.py` (`12cea993a2fdd7664d32acdb8b971b2646804fa026810f210a1567e1d2a9f569`) once, expected 71 items, 0 different; then the `freeze_fails` scenario once with only the imported file name changed, expected 25 items, 0 different. Any difference: stop.

I read `records\s15_watch_v5_2.py.diff` (the header, one import, the four lines that pass the probe through a temporary file) and `records\s15_timeout_diag_1.txt` (5,365 bytes: 6.16 s by pipe, 1.09 s by file, timeout 1 s). Rejected alternative: keep v5.1 and rely on the stale-log alarm; the script's own header would then state a guarantee it does not give.

For the report: the watcher running now is `remote\watch_launch_v4_1.sh`. Its ssh lines carry `ConnectTimeout=15` (line 12) and I found no whole-command limit in it. State, by `file:line`, what bounds one round of it, and what wakes the alarm if a round hangs. No change to the running watcher is asked for.

## R3 Two classes you may settle yourself on this line: approved, with these limits

(a) Rehearsal-driver layout errors. All of: the `item` expressions and expectations are machine-compared equal; no deliverable byte changes; the new layout is produced by running the package's own scripts in the stand-in, not built by hand; the whole rehearsal is rerun once; the delivery lists it with the diff. A layout you would have to construct by hand: stop.

(b) Defects in package drafts that run only on this PC and have never been approved or started (watcher, alarm, process check). All of: new file, reason written first, checks only tightened, every rehearsal that loads the draft rerun once, diff listed. In addition: the fix must not change what is sent to 142 (the probe's bytes and the ssh command line). If it would, stop.

Both classes: a second failure of the same rehearsal stops. Any defect in a script that is sent to 142 stops, as before. I read every such diff line by line in the package review; one relaxation found there withdraws this permission.

Rejected alternative: stop each time. It costs a round each time through the night for errors that cannot reach 142.

## R4 The move to `/tmp3` continues

Confirmed; CL528 stands. Space coming back does not change the reason for the move: state, config and freeze files sit on a disk other users fill, and a margin is not accepted as protection. Your figure checks: 236 GB at 718 GB/h is about 20 minutes.

## R5 Old watcher pid 11576: end it now. This differs from your proposal

Reason, from your own records: `records\s15_watcher_log_tail.txt` shows both watchers appending to the same log (01:07:44 `acked=,,` from the new one, 01:16:57 `acked=,home,` from the old one). The stale-log alarm judges by the freshness of that log. While the old process keeps writing, the new watcher can die or hang and the log stays fresh; and the old one has `home` acknowledged, so a second drop of `/home` would then raise nothing. Tonight is unattended, so this is not acceptable.

Method:
1. Print the command line, parent and start time of pid 11576. Proceed only if it is this session's `watch_launch_v4_1.sh` instance started before 01:07. Otherwise stop.
2. End that pid and its children by pid. Nothing else is ended. Nothing on 142 is touched.
3. Record the process list before and after, then show from the log that the next two rounds both come from pid 37236 (`acked=,,` or what the new instance prints) and that the alarm process (pid 33932) is still running.

Rejected alternative: leave it until the switch. It ends only when v3.1 is stopped, which is not tonight.

Your launcher starting the watcher with `&`, so that stopping the task leaves the child: list it in the package as a known defect of `watch_launch_v4_1.sh` use, and say how watcher v5.2 is started and stopped so that it cannot recur.

## What I checked

| Item | Source | Result |
|---|---|---|
| Report and list digests | device `sha256sum` | equal to delivered values |
| `SHA256SUMS_CL471_COUNTS_STOP_20261123.txt` | `sha256sum -c` from `cl471_wayformer_training\` | 91 OK, 0 failed |
| Digests of the three candidate files | device `sha256sum` | equal to the report |
| Count failure cause | `records\s15_counts_diag_1.txt` | as reported |
| v1 to v2 driver change | `records\s15_rehearse_counts_v1_v2.diff`, whole | as reported |
| Watcher change | `records\s15_watch_v5_2.py.diff`, `checks\s15_watch_v5_2.reason.txt`, `records\s15_timeout_diag_1.txt` | as reported |
| Two watchers, one log | `records\s15_watcher_log_tail.txt`; `records\s15_local_processes_old_watcher.txt` | as reported; consequence in R5 is mine |

Not checked by me: the 131-case and 100-item outputs (I did not open the six record files); the import-write probe output; every state on 142 (your readings); `records\s15_scan_all.txt`.

## Standing texts

Check discipline v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`), with `D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md` (`7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`), `D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` (`60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`) and `D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` (`d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`), stay in force. R3 adds to them for this line only.

After R5, R1 and R2 are done, continue with the count table, the step table and the package; no stop is needed between them if all expected results hold.
