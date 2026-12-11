## ruling-1  rehearse_v7_v1.py:134  said=major  verdict=confirmed/major  dup=
DEFECT: The 'clean' relay log of the rehearsal is the live pipeline_local.log as it stands at run time (copied at line 134, passed through make_substitute_logs_v1.py). The fixed expectations assume it has no relay hit. The last poll known to have zero hits is 20:58:31, and the log has grown unwatched since then.
EFFECT: Trigger: any 'chunk ... FAILED' / not-ok line or 'GIVING UP at chunk' line appended to pipeline_local.log after 20:58:31 and before the one rehearsal run.

relay_cases_v1.py then prints HIT CHUNK_NOT_OK, which is not in relay_reported.txt, so v7 correctly exits 5. These cases all expect exit 0 and are marked BAD: A_failed_poll (which also requires hits=0), B_long, B_long_non_ascii, C_clean, C_slow, F_ssh_then_recovered, F_new_progress, F_no_progress_change.

Under ruling section 3 the work then stops and v7 is not started. This happens in exactly the situation the watch is meant to report (a relay failure in the gap), and the build stays unwatched.
EVIDENCE: The path traces fully.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/rehearse_v7_v1.py:134 copies the live pipeline_local.log when the rehearsal runs. It is the only growing input: the states and stdout come from stored entries (lines 106-130).
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v6/make_substitute_logs_v1.py:14-20 carries every complete line into clean.log and slow.log.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v6/relay_cases_v1.py:53-54 turns any not-ok chunk line or GIVING UP line anywhere in the log into a HIT, even if a retry later succeeded.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/remote/watch_v3g_v6.sh:27-29, kept by the generator, then exits 5 unless the key is already reported.

Trigger: one such line is appended after the 20:58:31 poll and before the rehearsal. Exactly eight cases expecting exit 0 then reach that step and fail: A_failed_poll, B_long, B_long_non_ascii, C_clean, C_slow, F_ssh_then_recovered, F_new_progress, F_no_progress_change. F_ssh_failure and F_timeout never reach it. A_failed_poll also requires hits=0 at line 206. Ruling line 42 then stops the work although v7 is correct.

I did not open the live log, so whether the trigger is already present is unknown. The dependency itself is certain.
FIX: At rehearse_v7_v1.py:134, read 'log_sha256 <sha> bytes N' from the EARLIER poll's .relay (format: relay_rate_v1.py:45). Take the first N bytes of the live log, require that SHA-256 (otherwise stop(), exit 4), and write that prefix as pipeline_snapshot.log.

At the failed poll's 243 time 21:25:44, batch 0013 is 116.8 min old and 0014 is 75.2 min, so neither creates a case-1 hit with that prefix. Leave the live log to the first real poll. I did not open the .relay file.

## ruling-2  first_poll_v1.py:30  said=major  verdict=confirmed/major  dup=
DEFECT: The item-4 report requires .txt, .cases and .new together inside one try, and prints nothing if any is absent. v7 keeps v6's early exits, so .cases does not exist whenever the first poll finds a driver, flag or script problem.
EFFECT: Trigger: something happened in the gap, e.g. an external_kill / auto_retry / failed shell_end for 0015 or 0016 (SwapFree was 60 kB), or the driver is gone.

- Exit 2 (DRIVER_GONE) leaves no .flags, .new, .relay or .cases.
- Exit 3 (EVENT) leaves no .relay or .cases.
- Exit 4 and the relay-script exit 6 likewise leave no usable .cases.

first_poll_v1.py then prints only 'FIRST_POLL_INCOMPLETE FileNotFoundError ...' and exits 1. None of what ruling section 2 item 4 requires is reported (two relay counts, stages of 0015/0016, driver present), although stage, driver, events and progress are all in the saved .txt and .b64. The report fails precisely when the gap contains an incident.
EVIDENCE: D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/first_poll_v1.py:30 reads .txt, .cases and .new in one try. Line 36 also needs now_243 inside .cases. Lines 40-42 replace the whole report with FIRST_POLL_INCOMPLETE and exit 1.

D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/make_watch_v7.py:37-47 changes only the source of the state, so the order of D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/remote/watch_v3g_v6.sh:22-27 survives:
- exit 2 comes before .flags and .new;
- exit 3 comes before .cases;
- exit 4 leaves no .new or .cases;
- exit 6 from the relay script leaves no .cases, and exit 6 from the cases script leaves one without now_243.

Trigger: the driver is absent, or any new flagged event occurred in the gap. The driver, stages, events and progress are present in .txt and .b64, but none is printed, and the result required by ruling section 2 item 4 and section 4 is not produced. The watch's own EVENT or DRIVER_GONE line still reports the incident, so it is not silent.
FIX: Parse .txt, .b64 and .source independently, take 'now' from the state's time line, and always print driver, stages, events and progress.

If .cases is absent after exit 2 or 3, run the unchanged relay_cases_v1.py once into a new file and label it 'computed after the poll', with the log's SHA and byte count. If the watch's own cases step errored, print 'not computed' with that error and do not rerun it. If .new is absent, print 'not produced'.

## ruling-3  check_start_v1.py:52  said=major  verdict=confirmed/major  dup=
DEFECT: C4 requires a v7 process to still be running, while C5 needs the first poll's files, so the check can only run after that poll. A first poll that correctly ends the watch with a report is therefore scored as a failed start check.
EFFECT: Trigger: the first poll exits 2, 3 or 5 as designed. One example is 0013 or 0014 having no 'verified' line: both are past the 2 h limit for any poll after 22:10:32 on 243's clock, giving RELAY_CASE exit 5. Another is any new event in the gap.

No bash watch process remains, so running == [] and the output is 'C4 only v7 is running STOP' and 'START_CHECK STOP', exit 1. Ruling section 3 ('any check failing after start') then turns an ordinary watch report into a discipline stop that waits for the reviewer. The normal acknowledge-and-relaunch path is blocked and the overnight build is unwatched.
EVIDENCE: D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/check_start_v1.py:52 requires a non-empty list of running processes. Line 53 opens the first poll's .source in the same run, so the check cannot run before that poll exists.

The generated watch exits seconds after writing .source on DRIVER_GONE, EVENT or RELAY_CASE (D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/remote/watch_v3g_v6.sh:22,25,29). It only stays alive in the sleep at line 36 when the poll is clean.

Trigger: a first poll after 22:10:32 on 243's clock with 0013 or 0014 unverified (PASS 19:28:54 and 20:10:32; D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v6/relay_cases_v1.py:72-73), or any new flag. v7 exits as designed, running == [], and the output is C4 STOP and START_CHECK STOP with exit 1, even though C5 passes. Ruling line 42 makes that a discipline stop instead of an ordinary watch report.
FIX: Add arguments for the saved watch output and exit code. When no watch of any version runs, let C4 print EXITED_WITH_REPORT (not a failure) only if the recorded exit is 2, 3 or 5 and the output has the matching DRIVER_GONE, EVENT or RELAY_CASE line for that poll prefix.

Keep STOP for every other exit, for no record, or for another version running. Run the check before any edit of the ack or reported lists, because C1 hashes them.

## ruling-4  check_start_v1.py:49  said=minor  verdict=confirmed/minor  dup=
DEFECT: C4's regex recognises a watch only if the bash command line has a forward-slash path with a '/' before 'remote' and a versioned file name.
EFFECT: Trigger 1: v7 is launched as 'cd <B>; bash remote/watch_v3g_v7.sh' or with a backslash path. '[^ ]*/remote/' does not match, so the result is a false START_CHECK STOP with v7 running.

Trigger 2: an older watch launched that way, or the unversioned watch_v3g.sh, is running next to v7. It is not seen, and C4 reports 'only v7 is running' OK although that is untrue.
EVIDENCE: The regex at D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/check_start_v1.py:49 demands the literal '/remote/' (slash before 'remote') and a '_vN' suffix.
- 'bash remote/watch_v3g_v7.sh' after a cd, or a backslash path, gives no match. Line 52 then prints STOP with v7 running.
- An older watch started that way, or the unversioned watch_v3g.sh (named at D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_flags_v2.py:2), is invisible, so C4 can print OK next to it.

An absolute forward-slash launch of v7 is matched correctly. The false stop therefore depends on the launch command, which none of the drafts fixes. Hence minor.
FIX: Make the directory prefix optional, accept both separators and an optional version (unversioned counts as not v7), as in the proposed pattern. Also write the absolute forward-slash launch command down before the check is frozen.

## ruling-5  first_poll_v1.py:67  said=minor  verdict=confirmed/minor  dup=
DEFECT: The gap section compares local-clock 'verified' times with the 243-clock 'since', has no upper bound, and does not print the PASS time that the docstring (lines 7-8) says covers the transient case-1 blind spot.
EFFECT: - 243 is about 176 s slow, so verified lines from roughly 20:55:35 to 20:58:31 local, already seen by the last clean poll, are printed as inside the window.
- The log is read at report time, so lines written after the polled moment are also printed as inside the window, and can contradict that poll's WAITING and case-1 count.
- Example: 0013 (PASS 19:28:54) waits over 2 h and is verified at 21:40 inside the gap. It has no WAITING line and no progress row in the window (its PASS predates it), so only the verified time is printed. The over-2-hour wait that item 4 is meant to surface cannot be read from the report.
EVIDENCE: In D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/first_poll_v1.py:
- Line 35 takes 'since' from the 243 clock, and line 67 compares local-clock verified stamps against it with no upper bound. The stop report line 4 gives the offset as about 176 s.
- Verified lines from the roughly 3 minutes before the last clean poll therefore count as inside the window, as do lines written after this poll but before the report.
- Lines 7-8 promise PASS and verified times for a batch verified inside the gap, but lines 69-70 print only the log line. Line 63 drops PASS rows older than 'since', line 55 prints rows only for 0015 and 0016, and relay_cases_v1.py prints WAITING only for unverified batches.

Trigger: 0013 (PASS 19:28:54) is verified inside the gap. Its PASS time appears nowhere in the report, so a wait over 2 h cannot be read from it.
FIX: Bound the verified lines by the local times in the LAST and P file names. For each, look up the batch's PASS in the parsed progress and print both times, naming each clock.

## ruling-6  rehearse_v7_v1.py:214  said=minor  verdict=unproven/minor  dup=
DEFECT: The stated scope of group P (line 10, 'every stored poll of v3-v6 bound to its real log entry') is wider than the code, which globs only v3, v5 and v6, and only polls that have a .flags file.
EFFECT: Trigger: stored polls exist under raw/watch_v3g_v4 (not opened in this review, so existence is unverified), or v3/v5/v6 have polls with .b64/.txt but no .flags (ssh failures, DRIVER_GONE).

Those polls are never bound, yet a passing run would be reported as covering every stored poll of v3-v6. Check discipline item 3 requires the actual compared and uncompared scope to be stated.
EVIDENCE: D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/rehearse_v7_v1.py:10 says 'every stored poll of v3-v6'. Lines 213-214 select only v3, v5 and v6 polls that have a .flags file. That difference in the code is real.

Whether the claim is false depends on a v4 raw directory, or on v3/v5/v6 polls without .flags, actually existing. Neither is in the permitted files, so I did not look, and the finding itself says existence is unverified. The compared polls are already printed one by one (line 226) with a count (lines 229-230). Only the uncompared scope is unstated. No case result or watch decision changes.
FIX: Correct line 10 to 'every v3, v5 and v6 poll that has a .flags file' and print that scope, with what is not compared, in the output. Do not widen the glob before the one run: polls of other shapes could be legitimately refused and would be scored BAD.

## runtime-1  first_poll_v1.py:30  said=major  verdict=confirmed/major  dup=ruling-2
DEFECT: The first-poll report requires P.cases and P.new. The derived v7 does not create them when the first poll stops on DRIVER_GONE or EVENT. The report of ruling section 2 item 4 is therefore impossible in exactly the outcomes it exists to report.
EFFECT: Generated v7 keeps the v6 order: driver grep (exit 2), then flags and .new (exit 3), then relay_rate and .cases.

(a) The driver is absent at the first poll. Only .txt, .b64, .tail and .source exist, so first_poll raises FileNotFoundError, prints FIRST_POLL_INCOMPLETE and exits 1. The output 'driver ... present: False' is unreachable.

(b) The 20:58-to-start gap holds any flagged line, for example external_kill or auto_retry (swap was 60 kB free) or a non-zero shell_end of 0015 or 0016. v7 exits 3 before .cases exists and first_poll fails the same way.

In both cases none of the required content is reported: the two relay counts, the stages of 0015 and 0016, and the driver state. The script also adds its own check failure, which under section 3 means another stop.
EVIDENCE: Same defect and trigger as ruling-2. D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/first_poll_v1.py:30 requires .cases and .new, and the preserved order at D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/remote/watch_v3g_v6.sh:22-27 does not create them on exit 2, nor .cases on exit 3.

After DRIVER_GONE the try fails at line 30, so line 51 cannot report 'present: False'. The script exits 1 with none of the item-4 content.
FIX: Use the fix of ruling-2. Derive driver, stages, events and progress from .txt and .b64 alone. Compute and label the relay counts after the poll only where the watch never reached that step. Do not change the watch order.

## runtime-2  rehearse_v7_v1.py:134  said=major  verdict=confirmed/major  dup=ruling-1
DEFECT: The fixed 'clean' expectations (exit 0, and hits=0 at line 206) use a snapshot of the live, growing CL471 log taken at rehearsal time. The correct result of those cases can therefore change between writing the expectation and running it.
EFFECT: The relay appends one not-ok chunk line at any time after the 20:58:31 poll and before the rehearsal, for example a transient 'chunk N attempt 1 FAILED rc=255', even if the retry then succeeds. make_substitute_logs copies it into clean.log and slow.log, and relay_cases correctly prints HIT CHUNK_NOT_OK.

v7 then exits 5 in eight cases that expect 0: A_failed_poll, B_long, B_long_non_ascii, C_clean, C_slow, F_ssh_then_recovered, F_new_progress, F_no_progress_change. The one-time rehearsal fails with correct code, v7 may not start, and the real relay failure leaves the build unwatched overnight.
EVIDENCE: Same defect and trigger as ruling-1. D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/rehearse_v7_v1.py:134 snapshots the live log, while lines 31-60 and 206 fix expectations that assume it has no hit.

D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v6/relay_cases_v1.py:53-54 scans the whole log, so a transient failed chunk that was later retried successfully still turns the eight exit-0 cases into exit 5.
FIX: Use the fix of ruling-1: a byte prefix of the log, pinned by SHA-256 to the EARLIER poll's .relay header, exit 4 if it does not match.

## runtime-3  check_start_v1.py:49  said=minor  verdict=confirmed/minor  dup=ruling-4
DEFECT: The C4 process regex requires a slash before 'remote' ('[^ ]*/remote/...'), so it cannot see a watch started by a relative path.
EFFECT: v7 is started as 'cd <cl447 dir>; bash remote/watch_v3g_v7.sh' (the stop report's scan shows commands in this session beginning with a cd to that directory). Neither the launcher's command line nor the child's contains '/remote/', so running=[] and the output is 'C4 only v7 is running STOP'. That is a false post-start failure, which stops the work under section 3. Conversely, a leftover v6 started that way is invisible while v7 is started by absolute path, so C4 passes although two watches run.
EVIDENCE: Same defect as ruling-4. D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/check_start_v1.py:49 cannot match a relative 'bash remote/watch_v3g_v7.sh'. That gives running == [] and a false STOP at line 52, or hides a relatively started older watch.

The stop report line 99 shows a session command that does cd into the task directory and use relative paths, so the trigger is plausible. The actual launch command is not specified.
FIX: Use the fix of ruling-4: optional prefix, both separators and optional version, plus a written absolute-path launch command.

## rehearsal-1  rehearse_v7_v1.py:134  said=major  verdict=confirmed/major  dup=ruling-1
DEFECT: The 'clean' substitute is the live CL471 log copied at rehearsal time, but the expected results assume that log has no relay hit. They are right only if no chunk failure was logged in the period that has been unwatched since the last clean poll (20:58:31). The stored states and b64 are frozen, and this is the only input that is not.
EFFECT: Trigger: the live log has any complete line that starts with 'chunk' and does not match CHUNK_OK (for example one transient 'chunk 9 attempt 1 FAILED rc=255 ...'), or any 'GIVING UP at chunk' line, when line 134 reads it. A correct v7 then exits 5 with RELAY_CASE, unless that key is already in relay_reported.txt.

Eight cases expecting exit 0 then fail: A_failed_poll, B_long, B_long_non_ascii, C_clean, C_slow, F_ssh_then_recovered, F_new_progress and F_no_progress_change. If the key is already in relay_reported.txt, A_failed_poll still fails, because line 206 requires hits=0 and SUMMARY also counts reported hits.

The rehearsal prints FAIL and discipline stops the work, so the watch is not started in exactly the situation it exists to report. The log is append-only, so a repeat would fail the same way. C_failed_chunk would also pass on the live line without its substitute having any effect, because its marker is the generic 'HIT CHUNK_NOT_OK'.

I did not open the live log, so I do not know whether the trigger is already present.
EVIDENCE: Same defect as ruling-1, at D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/rehearse_v7_v1.py:134. Its two extra claims also trace:
- A hit whose key is already in relay_reported.txt still fails A_failed_poll at line 206, because D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v6/relay_cases_v1.py:74-75 counts all hits before any filtering.
- C_failed_chunk's marker at line 39 is the generic 'HIT CHUNK_NOT_OK', so a live failed line would satisfy it without the substitute mattering.

Whether such a line exists now was not checked, because the log is outside the permitted files.
FIX: Use the fix of ruling-1. The pinned clean prefix also restores the meaning of C_failed_chunk, so no marker change is needed.

## rehearsal-2  rehearse_v7_v1.py:45  said=minor  verdict=confirmed/minor  dup=
DEFECT: D_wrong_round cannot show that both halves of check R work. full_state_v1.py has two independent R checks (lines 74-75 stdout, lines 76-78 stderr), and the marker 'REFUSED R: this round' is a prefix of both messages. The wrong entry comes wholesale from the 20:58:31 poll (replay_wrapper_v1.py lines 98-105), so only the first check that differs is exercised.
EFFECT: If the two polls' stdout differs, the stdout check refuses first. Deleting or weakening the stderr-suffix check would then still leave all 28 cases and group P passing, because every P poll and every good case is a true suffix.

If the stdout is identical, the stderr check fires and the stdout check is the one with no test. Identical stdout is possible whenever progress, ledger and receipts are unchanged between polls, and then the untested-in-the-first-scenario stderr check is the only thing that tells two rounds of 243 apart. Taking the wrong round is the main risk named in section 3 of the approved design, so a v7 broken there could pass the rehearsal. The draft full_state_v1.py is correct on this point as written.
EVIDENCE: This is a test-coverage gap only. The code under test is correct as written.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/full_state_v1.py:74-78 has two R checks whose messages share the prefix 'REFUSED R: this round'.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/rehearse_v7_v1.py:45 matches only that prefix.
- D:/Codex/2026-10-23/task-5/cl447_wayformer_train_h5_build/code/watch_v7/replay_wrapper_v1.py:98-105 swaps both streams wholesale, so only the first differing check fires.

No other case negatively tests R: the one-byte cases stop at H (lines 67-69), the remaining D and E cases stop at L or E, and group P and the good cases are positive. Whichever R half does not fire in D_wrong_round could be absent and all cases would still pass. I could not determine which half that is, because the earlier poll's stdout is not a permitted file. No false stop or runtime miss follows from the current drafts.
FIX: Use two self-consistent #9000 entries with recomputed SHAs. (1) This round's stdout with the earlier poll's stderr, expecting "REFUSED R: this round's stderr". (2) This round's stdout with one byte flipped plus this round's stderr, expecting "REFUSED R: this round's stdout".

Do not build (1) with the existing flip() at byte 10 of stderr. For the failed poll that byte lies in the 205 cut characters, so the suffix check would correctly accept it and the new case would itself come out BAD.

