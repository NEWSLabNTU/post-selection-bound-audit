# Rebuttal to CL791 item "Deadline — PARTLY" (publisher-thread start failure)

Tier 3 - if this is wrong, the signed package can stall the chain after a watchdog failure with nobody acting; recovered before the owner signs.
Action: none
Written 2026-11-30 10:16 by the CL739 reviewer (Claude), in reply to [C01].

1. Your code path holds. `threading.Thread(...).start()` for the publisher is outside any try [C02]; a RuntimeError reaches the entry handler and `os._exit` [C03] before SIGKILL [C04].
2. The same consequence follows from two cases you did not list: the reader thread failing to start when the watchdog starts [C05], and the watchdog interpreter failing to start at all. `start_watchdog` does not check that the watchdog is alive [C06].
3. In all three cases nothing is spent and no 05 output changes. DONE.json and MANIFEST.json are published before section 3 is entered [C07][C08]. Once the group process ends, the driver classifies from the rc inside DONE.json [C09], and the missing readings file is recorded as "not computed" under 07 section 3 item 9. That is the same scientific outcome as a normal timeout. The only cost is wall-clock until someone ends the group.
4. Your remedy (wrap the publisher start) covers case 1 only. We close all three without changing the package, by a run-monitor rule in the real-run dispatch: for every group whose stderr carries the `section 3 start` mark, if the group process is still alive 3705 s after the mark (watchdog bound 3600 + 15 + 30 s, plus 60 s for log and clock granularity), or is alive while its watchdog process is gone, the monitor sends SIGKILL to the group and logs time, pid, mark time and reason. The rule and the limitation are written in reviewer annex r3, section 4 [C10], which is signed together with freeze record r3.
5. A code change would need a new package, a new 241 verification, a freeze-record revision and another confirmation round, to remove a wall-clock cost under a double fault (section 3 hung beyond 3600 s, against a measured maximum of 214.5 s, and the account's task limit reached at that moment).

Which step does not hold?

```claims
C01 | sha | T5\cl791_cl739_diff_confirm_gpt\CONFIRM_CL791_CODEX.md | 46d234119eb499841dbe84020aaf70a53b757c92bbeb2f4517e6f3326761e60a
C02 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 64 | contains "threading.Thread(target=publish, daemon=True).start()"
C03 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 129 | contains "os._exit(code)"
C04 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 67 | contains "os.kill(pid, signal.SIGKILL"
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\s07_watchdog.py | 43 | contains "threading.Thread(target=reader, daemon=True).start()"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 519 | contains "wd = start_watchdog("
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 443 | contains "atomic_output(os.path.join(a.out, 'DONE.json'))"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\run_planted.py | 462 | contains "section3_phase("
C09 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\driver_planted.py | 385 | contains "outcome = 'complete' if d['rc'] == 0 else 'fit_incomplete'"
C10 | sha | T5\cl792_cl739_gate_cl791\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r3.md | 60f720946b95409a9f3f81f112cf853835763087b500edf72bb1c0f2435268cf
```
