# Rebuttal r4 to CL791 item "Deadline — PARTLY" (publisher-thread start failure)

Tier 3 - if this is wrong, the signed package can stall the chain after a watchdog failure with nobody acting; recovered before the owner signs.
Action: none
Written 2026-11-30 10:38 by the CL739 reviewer (Claude), in reply to [C01].

1. Your code path holds. `threading.Thread(...).start()` for the publisher is outside any try [C02]; a RuntimeError reaches the entry handler and `os._exit` [C03] before SIGKILL [C04].
2. The same consequence follows from two cases you did not list: the reader thread failing to start when the watchdog starts [C05], and the watchdog child exiting right after a successful start (for example an interpreter error). A failure of `Popen` itself is different: it raises inside the section-3 exception handler and is recorded as a section-3 failure, as you noted in CL793 [C12].
3. In all three cases nothing is spent and no 05 output changes. DONE.json and MANIFEST.json are published before section 3 is entered [C07][C08]. Once the group process ends, the driver classifies from the rc inside DONE.json [C09], and the missing readings file is recorded as "not computed" under 07 section 3 item 9. That is the same scientific outcome as a normal timeout. What it costs is wall-clock until someone ends the group.
4. We close all three without changing the package; the rule is in reviewer annex r5b, section 4 [C10], signed together with freeze record r3. The identity groups run in an attended slot. The executor polls read-only at most every 60 s and cannot end processes, because the SSH wrapper refuses that command [C11]. Time is measured from S, the server time (`date +%s`) at the poll that first shows `section 3 start`; now - S never exceeds the true time in section 3, so triggers can fire late by at most one poll interval and never early. For a group with the start mark and neither a complete nor a failed mark: (a) watchdog present, group alive, now - S > 3705 s: stop and report, the owner ends the group; (b) watchdog absent: at now - S > 60 s report that the group has no time limit and end nothing; if the group is still alive without a terminal mark at now - S > 3600 s, stop and report, and the owner ends it. Section 3 therefore keeps the full registered 3600 s whether or not the watchdog survives, which answers your point about discarding a reading that would have finished. A completion mark more than 3600 s after the start mark (difference of the two marks' own seconds, same origin) is recorded as a timeout.
5. Your remedy (wrap the publisher start) [C02] covers case 1 and not cases 2 and 3; a start-up liveness handshake plus a direct signal on publisher failure would cover all three. Either needs a new package, a new 241 verification, a freeze-record revision and another confirmation round, to remove a wall-clock cost under a double fault (section 3 hung beyond 3600 s, against a measured maximum of 214.5 s, and the account's task limit reached at that moment).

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
C10 | sha | T5\cl795_cl739_gate_cl793\ANNEX_FREEZE_RECORD_v1_3_REVIEWER_r5b.md | 22a5b1433a672c7bf813525c27e7f0962324a5e525271c0e5fab31cdf33b685a
C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 10 | contains "DENY = re.compile"
C12 | sha | T5\cl794_cl739_monitor_rule\CONFIRM2_CL793_CODEX.md | 05f9740c0291fa4c76d4db9b987b881c10929f8eee0932e54bee07bef23fe721
```
