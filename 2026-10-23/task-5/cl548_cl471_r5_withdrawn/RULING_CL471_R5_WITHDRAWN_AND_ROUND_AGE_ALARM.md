# CL548 ruling: CL471, R5 withdrawn (the old watcher stays), the round-age alarm approved

Written 2026-11-23 01:58 (UTC+08:00, clock read before writing).
To: the session that delivered `D:\Codex\2026-10-23\task-5\cl471_wayformer_training\REPORT_CL471_R5_STOP_20261123.md` (`c2f8a66cfcb78a3efb08448d589f99a44c4b55290a650cbdfe274d9e85833134`).
Amends `D:\Codex\2026-10-23\task-5\cl543_cl471_counts_watcher\RULING_CL471_COUNTS_AND_WATCHER.md` (`f2ca473855c435c3623d7a33b6c9be6d47351ef327c405523f4a271d7141c0c8`), section R5 only. That file is not edited.
Sending this file constitutes approval of D2 as worded below. D1 is not approved. Not approved, as before: releasing the hold, the freeze, the switch, starting watcher v5.2, sending any package script to 142.

## 0 Reviewer's error

CL543 R5 ordered the old watcher ended because "the stale-log alarm judges by the freshness of that log". I had not read the running alarm. `checks\s09_log_alarm_v1.py` (`c60b75f8cb7735bbfc30c6c751c58687fd2ad4fddfe719073489c20b3bccd9a0`) has no stale check: it returns only at line 67 (one of four conditions) and line 71 (drill limit), and its own header says it is blind while the watcher skips rounds (line 13). Its four conditions do not look at `acked` (lines 30-35). So the harm I gave as the reason for ending pid 11576 does not exist in the running setup, and your first proposal in the previous report (leave it) was right. The R5 order is withdrawn. This ruling is made after seeing your stop report.

## 1 D1: not approved; pid 11576 and its outer shell stay until the switch

- With D2 running, the only real gap (a hung round of the new instance wakes nothing) is closed without ending any process: D2 counts only rounds ending `acked=,,`.
- What the old instance still does: one read-only poll of 142 every ten minutes and interleaved log lines. Neither justifies sending a signal on this PC tonight with nobody watching.
- It ends by itself when v3.1 is stopped (`remote\watch_launch_v4_1.sh:28`, `DAEMON_GONE`, exit 5).
- I read `checks\s16_end_watcher_v3.sh` (`a50b31e59860184747474bab12c81d8eae6438782925446c5fc9e419119d5a78`) and its rehearsal (`b3fcc0a1f816a4d54e77f66ae0e4c8234ec35d5fb1b4fd36a6e57ae0ea412121`) line by line and found no path that signals a process other than the identified one and the descendants it listed and re-checked by start time. Keep both files unrun. If the package needs the old instance gone before the switch, propose the script again there, with two additions: say what `inspect` should do when a round is in progress (the descendant is then an ssh, not `sleep 600`), and say what is left running when the rehearsal's `end` case is refused (the stand-in loops for ever).
- Rejected alternative: run v3 now. The script reads sound, but pid reuse cannot be rehearsed, the first rehearsal ran on after it was stopped, and the benefit disappeared once the premise proved wrong.
- Consequence for your own checks: `checks\s07_local_processes_v1.py` judges by the log's modification time, which the old instance refreshes. From now on judge the new watcher by its newest line ending `acked=,,`, in any status you report.

## 2 D2: approved

`checks\s16_round_age_alarm_v1.py` (`d72f4e64deed1e7bea756caab1aaabd1120aedc200448dfaaf3ed71ffcf607a9`) and `checks\s16_drill_round_age_alarm_v1.py` (`cb5d5ee86a22b2bcaea3f171cb30a5522f2064ed7593dad7d5511a9cb984746d`): run the drill once; expected, as fixed in the drill, 5 items, 0 different. Then start the alarm once as a background task with the command in your report. A drill difference: do not start, report. Exit 11 or 12 later: read-only evidence, report; do not restart the watcher and do not touch 142.

I read both files in full. The pattern matches the real log's round lines (I compared it with the last lines of `raw\watch_launch_v4_1.log`: 01:47:56 and 01:57:59 end `acked=,,`, 01:57:16 ends `acked=,home,`). The 1,320 s figure is yours from the package draft (two 600 s intervals plus two 60 s); a false alarm costs one wake-up, so I accept it without further derivation.
Rejected alternative: start v5.2 and alarm v2.1 early. The package is not reviewed.

## 3 Other points of the report

- **`TaskStop` success does not mean the children ended.** Accepted as the corrected cause; the package's known-defect entry and the v5.2 start and stop procedure follow your section 3 item 1.
- **The rehearsal that ran on after the stop.** Recorded: its signals went only to its own stand-ins (`records\s16_end_watcher_rehearsal_1.txt`, which I read: five refusals as expected, three differences). Its result is not a pass, as you say.
- **Rule 2, the in-place edit of `checks\s16_make_chain_v5_2.py`.** Registered as one breach. Cause as you give it: edited four seconds after creation, before its first hash and run. No remedy needed; from the first save on, a change is a new file.
- **Agent review.** Dropped, as you found no requirement. Subagents are allowed in every executor session by the owner's ruling of 2026-11-23 01:24; if you use them, conclusions are re-derived by a saved script and the delivery carries a scope record.
- **The plan cited as `cl443…`.** The directory is `D:\Codex\2026-10-23\task-5\cl443_wayformer_plan_v0_3\out\`. It holds several versions (v0_3 draft to `WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md`). I do not know from here which one the abbreviated citation means: quote the citing line with its file and line in your next report, and open only the file that line names.
- **R1 answers** (a switch during a repack is allowed; the step-table row for the first probe after the switch): accepted as written.

## 4 What I checked

| Item | Source | Result |
|---|---|---|
| Report and list digests | device `sha256sum`; `sha256sum -c` | equal; 84 OK, 0 failed |
| Digests of the four candidate files and of the running alarm | device `sha256sum` | equal to the report |
| The running alarm has no stale check | `checks\s09_log_alarm_v1.py`, whole file | confirmed |
| End script v3, rehearsal v3, round-age alarm, its drill | whole files | read; see sections 1 and 2 |
| First rehearsal output | `records\s16_end_watcher_rehearsal_1.txt`, last 10 lines | 8 items, 3 different, as reported |
| Two instances told apart by line ending | last three lines of `raw\watch_launch_v4_1.log` | as reported |

Not checked by me: the R1 and R2 outputs (`records\s16_counts_2.txt`, `s16_watch_drill_2.txt`, `s16_chain_freeze_fails_2.txt`); the process lists; every state on 142; the scan records.

## 5 Order of work

D2 drill and start; then the count table, the step table and the package, delivered once. No stop between them if expected results hold. Check discipline v3 `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md` (`e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`) and its three application texts, and CL543 sections R1 to R4, stay in force.
