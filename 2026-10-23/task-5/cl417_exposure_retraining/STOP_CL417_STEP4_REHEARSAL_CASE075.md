# CL417 step 4: stopped on a failed rehearsal case

Under check discipline v3, rules 1 and 2. `R` = `checks\20261122_cl526\records`.

## Summary

- **Result: FAIL.** The one rehearsal run of the M_Y package gave 134 PASS and 1 FAIL of 135 cases. The failure is case 075, "no record, job alive: keeps waiting, starts nothing".
- **Cause, from the saved reason and the code:** my harness ended the endless wait by raising an exception inside the watcher's own catch-all. I found no watcher defect in this failure. The waiting behaviour that case 075 was to show is **not shown**.
- **The harness has other weaknesses** (section 3). Some PASS lines prove less than their titles say.
- **After the failure I did not edit or rerun anything.** The package is not delivered for approval and is not deployed.
- **One ruling is needed** (section 7). The step-4 deadline is 11-24 12:00.

## 1. The mismatch

| field | expected, written before the run | found |
|---|---|---|
| `end` | `still_waiting` | `returned` |
| `alerts` | `[]` | `['ALERT_mx_not_successful']` |

The other five fields compared in that case (`calls`, `starts`, `signals`, `jobs`, `code`) and `prestart` matched. The printed reason was `the gate failed: Stuck()`. First raw output: `R\rehearsal_01\output.txt`, verbatim in Appendix A.

## 2. Cause

1. `sandbox_case.py:332` defines `Stuck` as a subclass of `Exception`. `sandbox_case.py:373-374` raises it from the fake `time.sleep` once the case's 20 sleeps are used up. It is the only place that raises it.
2. `watch_241_v4.py:340` calls `time.sleep` inside the gate's `try` (329-343).
3. `watch_241_v4.py:344-345` catches every `Exception` and holds. Supplement 09 section 2, item 2 asks for a hold on failure.
4. So the watcher caught the harness's stop signal, wrote the alert and returned. The harness's handler at `sandbox_case.py:415` never saw it.

Inference, not a result: to reach the 21st sleep the gate must have gone round 20 times without a hold or a start.

## 3. Other weaknesses of this harness, found after the run

1. **Expected holds did not compare the reason.** A harness error inside the gate would also give "held" and PASS. In the saved output the catch-all reason appears in 072, 073, 074, 075 and 077 (Appendix B). For 072, 073, 074 and 077 the exception types are the ones those cases inject. The messages of 072 and 074 name no file, so that attribution is an inference.
2. **088 and 089** (changed script refused by its pin) accept any exception. Its text was neither printed nor compared, so the saved output does not show that the pin caused it.
3. **033** (job main writes no record): the harness swallows any `TypeError` from the job's main. The output does not show that it arose at the intended line.
4. **Per-case observations were not saved,** only the verdict and up to 110 characters of reason. Cases with no printed reason cannot be audited now.
5. **`wsl_rehearsal.sh` was missing from the frozen list,** against rule 2. The other five scripts were frozen and are unchanged. Appendix B compares the helper with the bytes written before the run; that does not replace freezing.
6. **The harness's header says "No signal is sent and nothing is deleted". That is too broad.**
   - When a namespace ends, the kernel kills what is left in it and discards its tmpfs. In case 125 that includes the stand-in deployment's waiting watcher.
   - Cases that inject a change also overwrite stand-in files inside their own tmpfs, and one renames a stand-in link. Rule 9 names no exception for this, so please rule on it with section 7.

## 4. What the run covered, and what it did not

- **Covered, subject to section 3:** watcher v4 unedited at its 241 paths; the new start script; the installer through `bash -s`; three v3 controls. Appendix A lists every case.
- **Replaced:** `nvidia-smi`, `df`, `sleep`, the environment's Python with torch, the job's training, the data files with their digests, and, in the watcher, time, signals and the smoke run's process table.
- **Not covered:** real torch, probe and rebuild on 241; transport through `ssh_log.py`; real waiting times; training.
- **A property the reviewer should know:** `write_exclusive` in the job is not atomic. If v4 reads `terminal.json` while it is being written, it holds M_Y although M_X succeeded (case 060). It fails closed, as supplement 09 asks for a malformed record.

## 5. Not done in step 4

- The post-start check script and its rehearsal.
- The table of every start step, its process relation, its writes and its rehearsal (CL526 section 4).
- The extracted lines with delete, move, overwrite, signal and sudo.
- The local evaluation of `ssh_log.py`'s refusal rules on the installer. I expect a refusal, because the installer's text should match its deny list. That is an inference; it was not tested and nothing was sent.
- Delivery of the package. The built files' SHAs are in Appendix C for reference only, not for approval.

Finished before the stop, to be delivered with the package: the M_Y pre-start check (12/12, 2,167 items) and the byte check on 241 (13/13, 206 items), both in `R\my_checks_01`.

## 6. Corrections to `CORRECTION_NOTE_CL417_SUPP09_S3.md` (3879f9d2...)

That file stays as delivered. These statements in it are superseded by this section.

1. **Line 221, "0 hits among 41 processes", is wrong as coverage.** 41 were seen and 6 were unreadable, so 0 hits among the **35 readable** ones. One of the six unreadable is a `python` process (2498917); the others are four `sshd` and `(sd-pam)`. "No reader found" holds only for the 35. Source: `R\note_facts_01\cache.stdout.txt:8-14`.
2. **Line 107 says `speed_and_polls.txt` gives "every watch, start, end and exit rule".** It gives start, end, rounds, sleep, a 500-step flag and a truncated command. It does not give every exit rule.
3. **Some statements came from earlier agent leads, and I did not open each raw source before delivering,** although I had said I would. They are: the section 4.1 table's wrapper calls (701-704, 706, 874, 877); the 01:36 chat claim; option A's scope wording; "called these readings post-stop"; the wording about false comparisons in chat; the 17:47 discovery detail. Treat them as unverified until I check them against the named records.
4. **Section 3.3's deletion list covers local commands.** Removals inside scripts sent to the servers are not all in that list.

## 7. Ruling requested

**May I write harness v2 as new files, run all cases once in a new record directory, and, only if that passes, finish section 5 and deliver?** This is my recommendation. The package bytes would stay the same.

| change in v2 | what is compared afterwards |
|---|---|
| `Stuck` derives from `BaseException`, outside the watcher's catch | case 075, same expected outcome |
| every hold, refusal and exception case also asserts its reason, taken from the cited code line | all those cases, on top of the present fields |
| the swallowed `TypeError` is checked against its intended line | case 033 |
| each case's full observation is saved | all cases |
| `wsl_rehearsal.sh` is frozen with the other scripts | six scripts instead of five |
| injected changes inside tmpfs: as you rule on 3.6 | the cases that inject them |

No present expectation is removed or loosened, and `rehearsal_01` is kept. The added reason checks would be written after seeing this run's reasons; the v2 report will say so.

## 8. State on 241

From the last saved poll (Appendix D, probe time inside it): M_X's job and entry are alive, there is no terminal record, `watchers=0` and `my_deployed=no`. The rehearsal scripts send nothing to a server.

## Appendix A. rehearsal_01 raw output, verbatim

~~~~text
WSL work=/tmp/cl417_rehearsal.XUhzIb python=Python 3.10.12 bash=5.1.16(1)-release kernel=6.18.33.2-microsoft-standard-WSL2 started=2026-11-22T23:52:43+08:00
PASS 001 the rehearsed states are every state the job's source can write | 12 writes
PASS 002 success state, written by the real job main: starts
PASS 003 success state while the job process is still there: starts
PASS 004 record appears during a sleep: started on the next poll
PASS 005 record appears during the third sleep
PASS 006 record appears and the job exits in the same sleep: starts
PASS 007 record appears, job gone, other account has the PID: starts
PASS 008 non-success stopped_card (job line 317): holds | M_X ended 'stopped_card', not 'completed_finished'
PASS 009 non-success stopped_card (line 317) appearing during a sleep: holds | M_X ended 'stopped_card', not 'completed_finished'
PASS 010 non-success never_started (job line 321): holds | M_X ended 'never_started', not 'completed_finished'
PASS 011 non-success never_started (line 321) appearing during a sleep: holds | M_X ended 'never_started', not 'completed_finished'
PASS 012 non-success stopped_precheck (job line 904): holds | M_X ended 'stopped_precheck', not 'completed_finished'
PASS 013 non-success stopped_precheck (line 904) appearing during a sleep: holds | M_X ended 'stopped_precheck', not 'completed_finished'
PASS 014 non-success stopped_local_budget (job line 916): holds | M_X ended 'stopped_local_budget', not 'completed_finished'
PASS 015 non-success stopped_local_budget (line 916) appearing during a sleep: holds | M_X ended 'stopped_local_budget', not 'completed_finished'
PASS 016 non-success run_wait_limit_passed (job line 963): holds | M_X ended 'run_wait_limit_passed', not 'completed_finished'
PASS 017 non-success run_wait_limit_passed (line 963) appearing during a sleep: holds | M_X ended 'run_wait_limit_passed', not 'completed_finished'
PASS 018 non-success stopped_oom (job line 963): holds | M_X ended 'stopped_oom', not 'completed_finished'
PASS 019 non-success stopped_oom (line 963) appearing during a sleep: holds | M_X ended 'stopped_oom', not 'completed_finished'
PASS 020 non-success run_failed (job line 963): holds | M_X ended 'run_failed', not 'completed_finished'
PASS 021 non-success run_failed (line 963) appearing during a sleep: holds | M_X ended 'run_failed', not 'completed_finished'
PASS 022 non-success stopped_step (job line 963): holds | M_X ended 'stopped_step', not 'completed_finished'
PASS 023 non-success stopped_step (line 963) appearing during a sleep: holds | M_X ended 'stopped_step', not 'completed_finished'
PASS 024 non-success stopped_card (job line 966): holds | M_X ended 'stopped_card', not 'completed_finished'
PASS 025 non-success stopped_card (line 966) appearing during a sleep: holds | M_X ended 'stopped_card', not 'completed_finished'
PASS 026 non-success stopped_disturbed (job line 969): holds | M_X ended 'stopped_disturbed', not 'completed_finished'
PASS 027 non-success stopped_disturbed (line 969) appearing during a sleep: holds | M_X ended 'stopped_disturbed', not 'completed_finished'
PASS 028 non-success stopped_step (job line 1003): holds | M_X ended 'stopped_step', not 'completed_finished'
PASS 029 non-success stopped_step (line 1003) appearing during a sleep: holds | M_X ended 'stopped_step', not 'completed_finished'
PASS 030 completed_controlled_stopped, by the real job main: holds | M_X ended 'completed_controlled_stopped', not 'completed_finished'
PASS 031 completed_controlled_stopped during a sleep: holds | M_X ended 'completed_controlled_stopped', not 'completed_finished'
PASS 032 exception inside the real job main (line 1003): holds | M_X ended 'stopped_step', not 'completed_finished'
PASS 033 job main without a terminal state writes nothing, job gone: holds | M_X job 6 gone without an end record
PASS 034 a state the code cannot write: holds | M_X ended 'anything_else', not 'completed_finished'
PASS 035 malformed, empty: holds | terminal record unreadable or malformed: JSONDecodeError('Expecting value: line 1 column 1 (char 0)')
PASS 036 malformed, half written: holds | terminal record unreadable or malformed: JSONDecodeError('Unterminated string starting at: line 1 column 10 (c
PASS 037 malformed, not JSON: holds | terminal record unreadable or malformed: JSONDecodeError('Expecting value: line 1 column 1 (char 0)')
PASS 038 malformed, list: holds | terminal record malformed: no state
PASS 039 malformed, null: holds | terminal record malformed: no state
PASS 040 malformed, empty object: holds | terminal record malformed: no state
PASS 041 malformed, false: holds | terminal record malformed: no state
PASS 042 malformed, string: holds | terminal record malformed: no state
PASS 043 malformed, number: holds | terminal record malformed: no state
PASS 044 malformed, no state: holds | terminal record malformed: no state
PASS 045 malformed, state not text: holds | terminal record malformed: no state
PASS 046 malformed, state null: holds | terminal record malformed: no state
PASS 047 malformed, other case: holds | M_X ended 'Completed_Finished', not 'completed_finished'
PASS 048 malformed, trailing space: holds | M_X ended 'completed_finished ', not 'completed_finished'
PASS 049 malformed, prefix only: holds | M_X ended 'completed_finished_x', not 'completed_finished'
PASS 050 malformed, duplicate state: holds | terminal record unreadable or malformed: ValueError('duplicate key')
PASS 051 malformed, NaN: holds | terminal record unreadable or malformed: ValueError('not JSON: NaN')
PASS 052 malformed, two documents: holds | terminal record unreadable or malformed: JSONDecodeError('Extra data: line 1 column 70 (char 69)')
PASS 053 malformed, success without result: holds | terminal record malformed: completed_finished without result.terminal_state finished
PASS 054 malformed, success with null result: holds | terminal record malformed: completed_finished without result.terminal_state finished
PASS 055 malformed, success with list result: holds | terminal record malformed: completed_finished without result.terminal_state finished
PASS 056 malformed, success with controlled_stopped inside: holds | terminal record malformed: completed_finished without result.terminal_state finished
PASS 057 malformed, too deep: holds | terminal record unreadable or malformed: RecursionError('maximum recursion depth exceeded while decoding a JSO
PASS 058 malformed, not UTF-8: holds | terminal record unreadable or malformed: UnicodeDecodeError('utf-8', b'\xff\xfe{}', 0, 1, 'invalid start byte'
PASS 059 unreadable, mode 000: holds | terminal record unreadable or malformed: PermissionError(13, 'Permission denied')
PASS 060 being written (empty, mode 600): holds | terminal record unreadable or malformed: JSONDecodeError('Expecting value: line 1 column 1 (char 0)')
PASS 061 not a regular file, dir: holds | terminal record is not a regular file
PASS 062 not a regular file, fifo: holds | terminal record is not a regular file
PASS 063 not a regular file, dangling: holds | terminal record is not a regular file
PASS 064 not a regular file, link_to_success: holds | terminal record is not a regular file
PASS 065 malformed record appearing during a sleep: holds | terminal record unreadable or malformed: JSONDecodeError('Expecting property name enclosed in double quotes: l
PASS 066 no record, job gone: holds | M_X job 6 gone without an end record
PASS 067 no record, job a zombie: holds | M_X job 6 gone without an end record
PASS 068 no record, PID reused by another job script: holds | M_X job 6 gone without an end record
PASS 069 no record, PID reused, path only as a prefix: holds | M_X job 6 gone without an end record
PASS 070 no record, job exits during the second sleep: holds | M_X job 6 gone without an end record
PASS 071 no record, the PID is another account's: holds | M_X job 6 gone without an end record
PASS 072 no job.pid: holds | the gate failed: FileNotFoundError(2, 'No such file or directory')
PASS 073 garbage job.pid: holds | the gate failed: ValueError("invalid literal for int() with base 10: 'garbage'")
PASS 074 no job.pid although the record says success: holds | the gate failed: FileNotFoundError(2, 'No such file or directory')
FAIL 075 no record, job alive: keeps waiting, starts nothing | the gate failed: Stuck()
       ! end: expected 'still_waiting', found 'returned'
       ! alerts: expected [], found ['ALERT_mx_not_successful']
PASS 076 alert name already taken: still holds | M_X ended 'run_failed', not 'completed_finished'
PASS 077 state file cannot be saved: holds, nothing starts | the gate failed: IsADirectoryError(21, 'Is a directory')
PASS 078 first start check stopped on the card: b3, then M_Y
PASS 079 first start check never started: b3, then M_Y
PASS 080 start check failed: M_Y held | smoke ended before 50 steps: run_failed
PASS 081 both start checks stopped on the card: M_Y held | three smoke attempts stopped on the card
PASS 082 start-check peak above 16384 MiB: M_Y held | smoke processes left or peak 20000 above 16384
PASS 083 rebuild digest differs inside the arm script: M_Y held, no arm job | arm start script stopped: ['STOP: the M_Y rebuild differs from 11-22']
PASS 084 arm job ended at start: held | arm job ended at start: stopped_card
PASS 085 card has too little free memory, then enough: waits, then starts
PASS 086 MPS on the card: waits, starts nothing
PASS 087 own process on the card: waits, starts nothing
PASS 088 arm script changed after install: refused by its pin
PASS 089 start-check script changed after install: refused by its pin
PASS 090 control, v3: a failed M_X still starts the M_Y sequence
PASS 091 control, v3: a controlled stop starts the M_Y sequence
PASS 092 control, v3: a reused PID counts as alive
PASS 093 start script: passes, three-line record, programs in order
PASS 094 start script: both CPU variables inherited, recorded, unset at entry
PASS 095 control: the pinned script launches in the same world
PASS 096 new against pinned script: same deployed bytes, job argv, env, cwd, priority
PASS 097 through the watcher against direct: same job argv, env, priority
PASS 098 rebuild param_bytes_sha256 differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 099 rebuild initial_model_state_sha256 differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 100 rebuild torch_state_sha256 differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 101 rebuild cpu_capability differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 102 rebuild torch differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 103 rebuild num_threads differs: stop before deploy | STOP: the M_Y rebuild differs from 11-22
PASS 104 rebuild state file differs: stop | STOP: the M_Y rebuild differs from 11-22
PASS 105 rebuild prints no DIAG: stop | STOP: the M_Y rebuild differs from 11-22
PASS 106 rebuild prints two DIAG: stop | STOP: the M_Y rebuild differs from 11-22
PASS 107 rebuild exits 7: stop | STOP: rebuild rc 7
PASS 108 probe exits 5: stop | STOP: CPU probe rc 5
PASS 109 probe capability DEFAULT: stop | STOP: CPU state differs from the 11-22 rebuild
PASS 110 probe capability AVX512: stop | STOP: CPU state differs from the 11-22 rebuild
PASS 111 probe torch differs: stop | STOP: CPU state differs from the 11-22 rebuild
PASS 112 diag_changed: stop before the first write | STOP: a pre-start program or input differs
PASS 113 src_changed: stop before the first write | STOP: a pre-start program or input differs
PASS 114 input_changed: stop before the first write | STOP: a pre-start program or input differs
PASS 115 probe_changed: stop before the first write | STOP: a pre-start program or input differs
PASS 116 prestart directory exists: stop | STOP: prestart directory exists or cannot be made
PASS 117 target directory exists: stop | STOP: target directory already exists: /home/thsxw/cl417_exposure/my_r2/code or /home/thsxw/cl417_exposure/my_
PASS 118 a link differs: stop | STOP: a symlink differs
PASS 119 H5 mtime differs: stop | STOP: formal H5 size or mtime differs
PASS 120 filtered list differs: stop | STOP: a file_list.pkl differs
PASS 121 arm manifest differs: stop | STOP: arm manifest differs
PASS 122 other bus: stop | STOP: card 1 is on bus 00000000:99:00.0, not 00000000:04:00.0
PASS 123 no space: stop | STOP: space
PASS 124 installer: six files as bound, real watcher at priority 0, holds on failed M_X
PASS 125 installer: watcher priority is 0 while it waits for a record
PASS 126 installer at priority 10: stop | STOP: priority is not 0
PASS 127 installer: watch4 exists: stop | STOP: /home/thsxw/cl417_exposure/ctl/watch4 exists
PASS 128 installer: a watcher runs: stop | STOP: a watcher is running
PASS 129 installer: v3's script differs: stop | STOP: v3's installed scripts differ
PASS 130 installer: my_r2/code exists: stop | STOP: my_r2/code exists
PASS 131 installer: my_r2/runtime exists: stop | STOP: my_r2/runtime exists
PASS 132 installer: my_r2/prestart exists: stop | STOP: my_r2/prestart exists
PASS 133 installer: smoke/my_r2_b2 exists: stop | STOP: smoke/my_r2_b2 exists
PASS 134 installer: smoke/my_r2_b3 exists: stop | STOP: smoke/my_r2_b3 exists
PASS 135 installer: nvidia-smi fails: stop | STOP: nvidia-smi
REHEARSAL cases=135 failed=1
WSL finished=2026-11-22T23:53:40+08:00 rc=1

~~~~

## Appendix B. Post-run audit of the saved output (changes no verdict)

~~~~text
cases 135 {'PASS': 134, 'FAIL': 1}
GROUP other printed reason: 6: 001 080 081 082 083 084
GROUP no reason printed: 23: 002 003 004 005 006 007 078 079 085 086 087 088 089 090 091 092 093 094 095 096 097 124 125
GROUP non-success state named: 30: 008 009 010 011 012 013 014 015 016 017 018 019 020 021 022 023 024 025 026 027 028 029 030 031 032 034 047 048 049 076
GROUP job gone without a record: 7: 033 066 067 068 069 070 071
GROUP record malformed, unreadable or not regular: 28: 035 036 037 038 039 040 041 042 043 044 045 046 050 051 052 053 054 055 056 057 058 059 060 061 062 063 064 065
GROUP watcher's catch-all (the gate failed): 5: 072 073 074 075 077
GROUP script STOP line: 36: 098 099 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 126 127 128 129 130 131 132 133 134 135
CATCH-ALL PASS 072 the gate failed: FileNotFoundError(2, 'No such file or directory')
CATCH-ALL PASS 073 the gate failed: ValueError("invalid literal for int() with base 10: 'garbage'")
CATCH-ALL PASS 074 the gate failed: FileNotFoundError(2, 'No such file or directory')
CATCH-ALL FAIL 075 the gate failed: Stuck()
CATCH-ALL PASS 077 the gate failed: IsADirectoryError(21, 'Is a directory')
scope: printed lines only; the 110-character notes; the per-case observations were not saved and cannot be audited
HELPER sha256_now b09b8b029eb16f0d0a4a1733c16cb6adb740abb1dd7bc963d30aa4047c5d6e1a
HELPER mtime 2026-11-22T23:52:25.801299
HELPER Write at_utc=2026-11-22T15:52:23.997Z sha256=b09b8b029eb16f0d0a4a1733c16cb6adb740abb1dd7bc963d30aa4047c5d6e1a equals_file_now=True
HELPER Write at_utc=None sha256=b09b8b029eb16f0d0a4a1733c16cb6adb740abb1dd7bc963d30aa4047c5d6e1a equals_file_now=True

~~~~

### The two script copies that ran in WSL

~~~~text
8b095256e500e12c069b25dc4cfb8cbdf230f91cedbcb2a2329620532adf483f  /tmp/cl417_rehearsal.XUhzIb/sandbox_case.py
8fb073c9434d8b126946cbba65119ab391d4ea74a10e61b3302a18d1af98a24a  /tmp/cl417_rehearsal.XUhzIb/rehearse_package.py
read_rc=0

~~~~

## Appendix C. Scripts frozen before the run

~~~~text
7a2e6af29c8c30d8e8371df6ca2cc24f6c1bb5857f62e3aef9c28f4d85706595 *cl417_lib.py
f245e70f489a6271b498315edb9e1d29f5674e5a5e94d735cf31e972818e0362 *make_fixtures.py
8b095256e500e12c069b25dc4cfb8cbdf230f91cedbcb2a2329620532adf483f *sandbox_case.py
8fb073c9434d8b126946cbba65119ab391d4ea74a10e61b3302a18d1af98a24a *rehearse_package.py
1e3c75dfb6b641fe8aded0b78fc9669914931df234c5ffd6f483665303823dd2 *run_package_rehearsal.sh

~~~~

### Built package, for reference only

~~~~text
dec90bb3b44e557c8789b8670bf2c442f6c9b3ce529b0a391759f49b92682a05 *./DIFF_start_my_to_cl526.diff
53e8a47378c38f5b6fd5665bedb97dd4fffe9482304f86a7955ea0fb95fb7e97 *./DIFF_watch_v3_to_v4.diff
ee8c0720a65ed23693b5c65d418eb8bc30975dec03530a840dd2ac3e016f8e64 *./SCRIPT_SHA256.json
3454b2a147f80ef95103e78af9ea32d957f1bfaf9486a665eb28208a263e168d *./cpu_probe.py
cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d *./install_watch4_241.sh
1e9bc0ed050d334e812eb25ed2a1543dd15d55d23af9d7f2928452666e74d436 *./plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt
aaee5554afacb363c07148e6dd1bd577c0c334c0a57a605c3955fd1236b4879f *./plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt
9c3e3bbe88731aefb4ba82f8d2f25ca79f2439e0785421950851de2bb81f5cab *./plain/start_241_my_cl526.plain.txt
fd95500e61211271b5fca61d307656300a1d72bf92863b0ef5ab682b3e6b4119 *./start_241_my_cl526.sh
ce7cacdd8eadd7ac42b0068a1307ba52259c49751dac111862dff81515b87fb4 *./watch_241_v4.py

~~~~

### Audit and finish scripts

~~~~text
58d05b90c483491f922f4372a25d14bce4a594136ee548fbe6233f1d4c1d97e5 *audit_rehearsal_01.py
5a1e6f0f9d84e5b3bf20a3f7fa908888414f31acfcd4871a68ea98d3d4c748ee *stop_body_rehearsal_01.md
dce6ce18db96a0bf67b6a5e4f7db41759072b0eb0f3264aa9feefadae9880f9f *finish_stop_rehearsal.sh
b09b8b029eb16f0d0a4a1733c16cb6adb740abb1dd7bc963d30aa4047c5d6e1a *wsl_rehearsal.sh

~~~~

## Appendix D. Latest saved poll, verbatim

~~~~text

~~~~

## Appendix E. Rule 12 scan since the correction note, verbatim

~~~~text
CL417 rule-12 scan, version 2
script_sha256 01493bff9b0a74dd221422e3637218549fea431ea16085856e9599bb992cb40a
session_record 8b03a9f6-435a-4847-995f-d13142dfcada.jsonl bytes_read 16770035 sha256_of_bytes_read 0b51c5cc03801c56afade48c04b9d89f980dcf2057d4e9d05928d760df4008ce unparsed_lines 0
agent_record A1 agent-a8762fbbd6a04ddf3.jsonl bytes_read 1369972 sha256_of_bytes_read cf7f6edc160c22e10f93ad118d9a9ccaf9e13c5dcd680d927572a03c989776e5 calls_in_window 0 unparsed_lines 0
agent_record A2 agent-a0f9783b7a7c02f51.jsonl bytes_read 1548091 sha256_of_bytes_read b92b87a659f49f799f4a75845ed51ba7435eefd0e1d55c57179f57d955c737e4 calls_in_window 0 unparsed_lines 0
agent_record A3 agent-a30ff37edf5f50a9d.jsonl bytes_read 655282 sha256_of_bytes_read 6142920ff6d52331ff256d1bcee45468929403a9a5f03429162c362a0d23f1b0 calls_in_window 0 unparsed_lines 0
agent_record A4 agent-a4e5e5ef64316d4d9.jsonl bytes_read 1842743 sha256_of_bytes_read 22a7f11cc40e9e6b3c6ec02d0b64e7647de326cfd355549a5e25388ed4d93e98 calls_in_window 0 unparsed_lines 0
agent_record A5 agent-a56bb86990717309c.jsonl bytes_read 679473 sha256_of_bytes_read 8d5b0f8a5cea7b3ab154396cd8e5a26f292653d0662257ddc309c90fe8cca726 calls_in_window 0 unparsed_lines 0
agent_record A6 agent-a9da94371334e5b03.jsonl bytes_read 683461 sha256_of_bytes_read 335bdc6512af0d5e838a72a6926fdb337dd743b8af20ea1f30cf52f131d3de50 calls_in_window 0 unparsed_lines 0
agent_record A7 agent-aa2b507ab18507ff1.jsonl bytes_read 790099 sha256_of_bytes_read ec97e7ce671c25c9cdfe355d4c60a23b3d19566201465b35cbcf167c25c2a792 calls_in_window 0 unparsed_lines 0
agent_record A8 agent-ab6c3d73eccce3c61.jsonl bytes_read 1530321 sha256_of_bytes_read 7545f0eb45a7149ac14156ce1f72dc1063ed601f166042a94529ea99c55a7eb6 calls_in_window 0 unparsed_lines 0
agent_record A9 agent-abf6d19ef00525f7f.jsonl bytes_read 603440 sha256_of_bytes_read c55639c67a16d0ac25afc3b7ca7be0f252b62df150c8925436de5f570e1d70a3 calls_in_window 0 unparsed_lines 0
agent_record A10 agent-adbf5e022d0a39f30.jsonl bytes_read 786526 sha256_of_bytes_read 7c95b5107fbfce3bd94bad99daaa9b3a83a60756cf0b8cd172e61dd64e5d58dd calls_in_window 0 unparsed_lines 0
agent_record A11 agent-aeb9d14f8ee5f8104.jsonl bytes_read 1454824 sha256_of_bytes_read d2c7e3431c2e460c9c72fe0a753a480d6042b45fe56ba61c7f0242a97f5b921d calls_in_window 0 unparsed_lines 0
agent_record A12 agent-aeffa1715e306bed9.jsonl bytes_read 657025 sha256_of_bytes_read 9c28234cb1683b1528995948ff24106a5c52af6a26bfce52cf2e86dc1c7c2a93 calls_in_window 0 unparsed_lines 0
agent_record A13 agent-af19f8e6b12eef6f0.jsonl bytes_read 1635932 sha256_of_bytes_read ef46ccc339ab9f074a3cf7ca1dc5abd115a000d4eb8f43984accaed2def59d34 calls_in_window 0 unparsed_lines 0
agent_record A14 agent-a06760d6ad8af3b21.jsonl bytes_read 1163984 sha256_of_bytes_read 51c5a288ceb0c1dc44d0456b8136ae635d35ac10ac50745e90b780c0d7b7ebe1 calls_in_window 0 unparsed_lines 0
agent_record A15 agent-a43b89223144d8fad.jsonl bytes_read 1437074 sha256_of_bytes_read 19331e1cddc7eff2ced276ec7e2b1e19d88bea5a60b1701264518970dd8bfc04 calls_in_window 0 unparsed_lines 0
agent_record A16 agent-a50acb70976dc49c9.jsonl bytes_read 798376 sha256_of_bytes_read e28e7e4d01355382fbc04ebd55208803d458e6e14c808f4f3710b6aba6b07e49 calls_in_window 0 unparsed_lines 0
agent_record A17 agent-a5a338e84136ba56d.jsonl bytes_read 892642 sha256_of_bytes_read 7e2e3667afc87ae19bd8fb6e7d4bfeb114779c54b96a8ddd59efdcdbdea79dce calls_in_window 0 unparsed_lines 0
agent_record A18 agent-a7b9959af86bcb9e6.jsonl bytes_read 908083 sha256_of_bytes_read f572f6fbd10be622892ec642e4e9a313e338b01a16d1de754e33820aabde44ba calls_in_window 0 unparsed_lines 0
agent_record A19 agent-af21ace0c3a4a7653.jsonl bytes_read 1194991 sha256_of_bytes_read 155b2bc6de7a19a923a778b1b1271df0eebfc1558cb25d940427e9987b2068ea calls_in_window 0 unparsed_lines 0
agent_record A20 agent-a35f3f8f63a8efaac.jsonl bytes_read 2318017 sha256_of_bytes_read 0d07df48623830b050d3ddddec3dabb00078eba8728748209aa5ae4d99bb1439 calls_in_window 0 unparsed_lines 0
agent_record A21 agent-a4488f4dcf209a542.jsonl bytes_read 1416911 sha256_of_bytes_read 1ff4311ffd2f292343382d1c8788e1a018cbae9aab21bfa7d92b434f4a7db464 calls_in_window 0 unparsed_lines 0
agent_record A22 agent-a5e3f8e188d51f4ec.jsonl bytes_read 1410652 sha256_of_bytes_read 65093be7191c25111717d2a49f284a225245af6a43265f5a00057775ecc62171 calls_in_window 0 unparsed_lines 0
agent_record A23 agent-a66d8c68dedeae75c.jsonl bytes_read 1635741 sha256_of_bytes_read f1fe505ddcf23379fa889bb5fd050106e0d138f301fbc34655178bcbaf9d8ae2 calls_in_window 0 unparsed_lines 0
agent_record A24 agent-a673d1eefca9332b5.jsonl bytes_read 1600065 sha256_of_bytes_read 5b5c07b4c8513bbaf8083ef7354b00eb7b399e45f4ebd26f3c75a8d7738508fc calls_in_window 0 unparsed_lines 0
agent_record A25 agent-a7113ea1485dda47c.jsonl bytes_read 1568950 sha256_of_bytes_read 021d7d7f6ca437936912e4f01454073895b56c3f057022d4d0aafa07542d144b calls_in_window 0 unparsed_lines 0
agent_record A26 agent-aa1ac1ce938f3196d.jsonl bytes_read 1668517 sha256_of_bytes_read f1bcf5f0c59af6c62273669f16a3b113f2551e4bef88732e77660703a7a8e374 calls_in_window 0 unparsed_lines 0
agent_record A27 agent-ab70e8248b8f488de.jsonl bytes_read 1999030 sha256_of_bytes_read a8d8b7baba28a2da2a1710db175caa0c9aba269191e95b21cbf965c9a13e5392 calls_in_window 0 unparsed_lines 0
agent_record A28 agent-aebfde246b12af03c.jsonl bytes_read 1545907 sha256_of_bytes_read 2fdae7aa1d5ed8b4bcce3510d5bf1e0cf66d50a52a86f022b3658deddef4d969 calls_in_window 0 unparsed_lines 0
agent_records_found 28
delivered_manifests SHA256SUMS_CL417_STAGE_A.txt, SHA256SUMS_CL417_LAUNCH.txt, SHA256SUMS_CL417_SUPP09_S1.txt, SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt, SHA256SUMS_CL417_CL514_31B.txt, SHA256SUMS_CL417_CL521.txt, SHA256SUMS_CL417_CORRECTION_NOTE.txt
window: after line 4765 11-22 23:36:00 (Write of note_body.md)
window: last main-session call line 5065 11-23 00:00:35
tool_calls_scanned 40 {'Bash': 14, 'Grep': 2, 'Read': 1, 'SendUserFile': 1, 'Write': 18, 'mcp__ccd_turn__update_plan': 4}
fields scanned: Bash/PowerShell command; Write content; Edit new_string; TaskStop, Agent and every file-writing tool listed
== file-writing tool calls: 18
  L4766 11-22 23:36:18 Write created DELIVERED-NAME D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\finish_note.sh
  L4806 11-22 23:38:49 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\recon_my_241.sh
  L4822 11-22 23:40:05 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\cl417_lib.py
  L4823 11-22 23:40:31 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\check_my_prestart.py
  L4824 11-22 23:40:40 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\collect_my_241.sh
  L4825 11-22 23:41:05 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\verify_my_241.py
  L4826 11-22 23:41:14 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\run_my_checks.sh
  L4882 11-22 23:45:58 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\check_rule13_text.py
  L4884 11-22 23:46:05 Write created outside-task C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\rule13-scope-application.md
  L4903 11-22 23:47:51 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\build_package.py
  L4932 11-22 23:49:45 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\make_fixtures.py
  L4933 11-22 23:50:58 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\sandbox_case.py
  L4934 11-22 23:52:13 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\rehearse_package.py
  L4935 11-22 23:52:20 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\run_package_rehearsal.sh
  L4936 11-22 23:52:23 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\wsl_rehearsal.sh
  L5062 11-22 23:59:47 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\audit_rehearsal_01.py
  L5063 11-23 00:00:12 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\stop_body_rehearsal_01.md
  L5064 11-23 00:00:34 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\finish_stop_rehearsal.sh
== TaskStop calls: 0
== agent calls: 0
== delete: 0 matching lines
== move: 1 matching lines
  L4933 11-22 23:50:58 Write content of sandbox_case.py:447 | os.rename(link, link + '.was')
== in_place_or_append: 3 matching lines
  L4766 11-22 23:36:18 Write content of finish_note.sh:45 | grep -E '^PASS|^FAIL' "$R/rebuild_01/verdict_AB.txt" >> "$F/rebuild_verdict.txt"
  L4885 11-22 23:46:07 Bash command:1 | printf '%s\n' '- [Rule 13 scope (CL530)](rule13-scope-application.md) — not retroactive; default scope = task dirs + own record + named files; explicit file lists in scripts; CL417: no agent
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:31 | echo "read_rc=$?" >> "$F/wsl_copies.txt"
== redirect_write: 60 matching lines
  L4766 11-22 23:36:18 Write content of finish_note.sh:16 | sed "s/'SHA256SUMS_CL417_CL514_31B.txt')/'SHA256SUMS_CL417_CL514_31B.txt', 'SHA256SUMS_CL417_CL521.txt')/" "$OLD" > "$D/scan_commands_v5.py" || { echo "STOP: scan v5"; exit 3; }
  L4766 11-22 23:36:18 Write content of finish_note.sh:17 | diff "$OLD" "$D/scan_commands_v5.py" > "$F/scan_v4_to_v5.diff"
  L4766 11-22 23:36:18 Write content of finish_note.sh:19 | ( cd "$D" && sha256sum scan_commands_v5.py ) > "$F/scan_frozen.sha256"
  L4766 11-22 23:36:18 Write content of finish_note.sh:21 | ( cd "$D" && sha256sum -c "$R/$rec/frozen.sha256" ) > "$F/frozen_$rec.txt" 2>&1 || { echo "STOP: a frozen script changed ($rec)"; exit 3; }
  L4766 11-22 23:36:18 Write content of finish_note.sh:24 | ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
  L4766 11-22 23:36:18 Write content of finish_note.sh:27 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2>/dev/null
  L4766 11-22 23:36:18 Write content of finish_note.sh:29 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2>/dev/null
  L4766 11-22 23:36:18 Write content of finish_note.sh:31 | find "$C" -type f -newermt '2026-11-22 23:11:39 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort -k3 > "$F/files_changed_since_last_delivery.txt"
  L4766 11-22 23:36:18 Write content of finish_note.sh:32 | python -I -B "$(cygpath -m "$D/scan_commands_v5.py")" "$J" STATUS_CL417_2026-11-21_2216_restart_on_evo.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
  L4766 11-22 23:36:18 Write content of finish_note.sh:36 | cat "$P"/event_*.txt > "$F/poll_events.txt"
  L4766 11-22 23:36:18 Write content of finish_note.sh:44 | grep -E '^RESULT|^RECORD' "$R/rebuild_01/verdict_AB.txt" > "$F/rebuild_verdict.txt"
  L4766 11-22 23:36:18 Write content of finish_note.sh:55 | } > "$C/$S"
  L4766 11-22 23:36:18 Write content of finish_note.sh:56 | ( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261122_cl526 -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )
  L4807 11-22 23:38:52 Bash command:2 | sha256sum recon_my_241.sh send_one.py > "$R/frozen.sha256"
  L4807 11-22 23:38:52 Bash command:3 | python -I -B send_one.py "$(cygpath -m "$D/recon_my_241.sh")" "$(cygpath -m "$R/recon")" 90 > "$R/send.txt" 2>&1; echo "send_rc=$?"; cat "$R/send.txt" "$R/recon.stdout.txt"
  L4822 11-22 23:40:05 Write content of cl417_lib.py:205 | ok = not bad and compared > 0
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:11 | sha256sum cl417_lib.py check_my_prestart.py collect_my_241.sh verify_my_241.py send_one.py run_my_checks.sh > "$R/frozen.sha256"
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:13 | ( cd "$C/launch" && sha256sum make_payload_cl417.py placement_241_r2.json ) > "$R/generator.sha256"
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:20 | { gen && gen --smoke --smoke-tag b2 && gen --smoke --smoke-tag b3; } > "$R/regen.txt" 2>&1 || { echo "STOP: regeneration"; tail -5 "$R/regen.txt"; exit 3; }
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:21 | python -I -B "$(w "$D/check_my_prestart.py")" "$(w "$R/regen")" > "$R/prestart.txt" 2>&1
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:23 | echo "rc=$c" > "$R/prestart.rc"
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:27 | python -I -B "$(w "$D/send_one.py")" "$(w "$D/collect_my_241.sh")" "$(w "$R/collect")" 150 > "$R/send.txt" 2>&1
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:31 | python -I -B "$(w "$D/verify_my_241.py")" "$(w "$R/collect.stdout.txt")" > "$R/bytes_241.txt" 2>&1
  L4826 11-22 23:41:14 Write content of run_my_checks.sh:33 | echo "rc=$c" > "$R/bytes_241.rc"
  L4883 11-22 23:46:01 Bash command:2 | sha256sum check_rule13_text.py > "$R/frozen.sha256"; python -I -B check_rule13_text.py > "$R/output.txt" 2>&1; echo "rc=$?"; cat "$R/output.txt"; sha256sum -c --quiet "$R/frozen.sha256" && e
  L4903 11-22 23:47:51 Write content of build_package.py:208 | CPU=$(timeout 300 env -u ATEN_CPU_CAPABILITY -u MKL_CBWR CUDA_VISIBLE_DEVICES= "$PY" -B -I "$CTL/cpu_probe.py" < /dev/null 2> "$PRE/cpu_probe.err"); rc=$?
  L4903 11-22 23:47:51 Write content of build_package.py:210 | echo "$CPU_REC"; printf '%s\n' "$CPU_REC" > "$PRE/cpu_probe.txt"
  L4903 11-22 23:47:51 Write content of build_package.py:213 | ( cd "$RB" && timeout 600 env -u PYTHONPATH -u ATEN_CPU_CAPABILITY -u MKL_CBWR @ENV@ nice -n 19 "$PY" -B "$RB/bin/diag_init.py" "$RB/src" "$RB/inputs/my.json" @INPUT_SHA@ "$PRE/rebuild" nocu
  L4903 11-22 23:47:51 Write content of build_package.py:227 | RECORD = r'''printf '%s\n' "$SNAP" "$CPU_REC" "$RB_REC" > "$DDIR/job/start_gpu.txt" < /dev/null'''
  L4903 11-22 23:47:51 Write content of build_package.py:236 | rx = re.compile(r'(base64 -d > "([^"]+)" <<\'B64_EOF\'\n)(.*?)(^B64_EOF$)', re.S | re.M)
  L4903 11-22 23:47:51 Write content of build_package.py:290 | cat > "$W/watch_241_v4.py" <<'WATCH_V4_EOF'
  L4903 11-22 23:47:51 Write content of build_package.py:292 | cat > "$W/cpu_probe.py" <<'CPU_PROBE_EOF'
  L4903 11-22 23:47:51 Write content of build_package.py:294 | cat > "$W/SCRIPT_SHA256.json" <<'PINS_EOF'
  L4903 11-22 23:47:51 Write content of build_package.py:304 | } > "$W/scripts/@BUS@/@MY_ID@/start_241.sh"
  L4903 11-22 23:47:51 Write content of build_package.py:315 | nohup setsid python3 -B -I "$W/watch_241_v4.py" "$W" > "$W/watch.out" 2> "$W/watch.err" < /dev/null &
  L4903 11-22 23:47:51 Write content of build_package.py:317 | echo "$WP" > "$W/watch.pid"
  L4904 11-22 23:47:54 Bash command:2 | sha256sum build_package.py cl417_lib.py > "$R/frozen.sha256"
  L4904 11-22 23:47:54 Bash command:3 | python -I -B build_package.py "$(cygpath -m "$R/package")" > "$R/build.txt" 2>&1; echo "rc=$?"; cat "$R/build.txt"; sha256sum -c --quiet "$R/frozen.sha256" && echo unchanged
  L4933 11-22 23:50:58 Write content of sandbox_case.py:373 | if fast_sleep.n > SPEC.get('max_sleeps', 80):
  L4934 11-22 23:52:13 Write content of rehearse_package.py:80 | elif isinstance(node, ast.Name) and node.id == 'state' and line > 1000:
  L4935 11-22 23:52:20 Write content of run_package_rehearsal.sh:10 | sha256sum cl417_lib.py make_fixtures.py sandbox_case.py rehearse_package.py run_package_rehearsal.sh > "$R/frozen.sha256"
  L4935 11-22 23:52:20 Write content of run_package_rehearsal.sh:11 | ( cd "$PKG" && find . -type f | sort | xargs sha256sum ) > "$R/package.sha256"
  L4935 11-22 23:52:20 Write content of run_package_rehearsal.sh:12 | python -I -B make_fixtures.py "$(cygpath -m "$PKG")" "$(cygpath -m "$R/fixtures")" > "$R/fixtures.txt" 2>&1 || { echo "STOP: fixtures"; cat "$R/fixtures.txt"; exit 3; }
  L4935 11-22 23:52:20 Write content of run_package_rehearsal.sh:14 | MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- bash "$WD/wsl_rehearsal.sh" "$WD" "$WD/records/$2/fixtures" > "$R/output.txt" 2> "$R/stderr.txt"
  L4935 11-22 23:52:20 Write content of run_package_rehearsal.sh:16 | echo "rc=$c" > "$R/rc.txt"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:18 | ( cd "$D" && sha256sum -c "$RH/frozen.sha256" ) > "$F/check_frozen.txt" 2>&1 || { echo "STOP: a frozen script changed"; cat "$F/check_frozen.txt"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:19 | ( cd "$R/package_build_01/package" && sha256sum -c "$RH/package.sha256" ) > "$F/check_package.txt" 2>&1 || { echo "STOP: the package changed"; cat "$F/check_package.txt"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:21 | ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:23 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2>/dev/null
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:25 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2>/dev/null
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:28 | ( cd "$D" && sha256sum audit_rehearsal_01.py stop_body_rehearsal_01.md finish_stop_rehearsal.sh wsl_rehearsal.sh ) > "$F/frozen.sha256"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:29 | python -I -B "$(cygpath -m "$D/audit_rehearsal_01.py")" "$(cygpath -m "$D")" "$J" > "$F/audit.txt" || { echo "STOP: audit"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:30 | MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- sha256sum "$W/sandbox_case.py" "$W/rehearse_package.py" > "$F/wsl_copies.txt" 2>&1
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:32 | ( cd "$D" && sha256sum -c "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" || { echo "STOP: a finish script changed"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:34 | sed "s/'SHA256SUMS_CL417_CL521.txt')/'SHA256SUMS_CL417_CL521.txt', 'SHA256SUMS_CL417_CORRECTION_NOTE.txt')/" "$D/scan_commands_v5.py" > "$D/scan_commands_v6.py" || { echo "STOP: scan v6"; ex
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:35 | diff "$D/scan_commands_v5.py" "$D/scan_commands_v6.py" > "$F/scan_v5_to_v6.diff"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:37 | find "$C" -type f -newermt '2026-11-22 23:36:46 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort > "$F/files_changed_since_last_delivery.txt"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:38 | python -I -B "$(cygpath -m "$D/scan_commands_v6.py")" "$J" note_body.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:61 | } > "$C/$S"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:62 | ( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261122_cl526 -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )
== copy_or_open_for_write: 7 matching lines
  L4766 11-22 23:36:18 Write content of finish_note.sh:37 | cp "$P/$last" "$F/poll_latest.txt"
  L4903 11-22 23:47:51 Write content of build_package.py:264 | copies = '\n'.join('cp "$V3/scripts/{b}/{r}/start_241.sh" "$W/scripts/{b}/{r}/start_241.sh" < /dev/null || stop "copy {r}"'.format(b=BUS, r=r) for r in L.SMOKE_IDS)
  L4933 11-22 23:50:58 Write content of sandbox_case.py:38 | with open(path, 'wb') as f:  # only inside this case's tmpfs
  L4933 11-22 23:50:58 Write content of sandbox_case.py:118 | with open('/home/thsxw/.seen.jsonl', 'a') as f:
  L4936 11-22 23:52:23 Write content of wsl_rehearsal.sh:6 | cp -r "$2" "$S/fixtures" || { echo "STOP: copy fixtures"; exit 3; }
  L4936 11-22 23:52:23 Write content of wsl_rehearsal.sh:7 | cp "$1/sandbox_case.py" "$1/rehearse_package.py" "$S/" || { echo "STOP: copy scripts"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:42 | cp "$P/$last" "$F/poll_latest.txt"
== signal: 4 matching lines
  L4933 11-22 23:50:58 Write content of sandbox_case.py:8 | in the watcher (in-process)    os.kill is recorded and never sent; time is fast; the smoke run's process table is a stand-in
  L4933 11-22 23:50:58 Write content of sandbox_case.py:404 | real_kill = os.kill
  L4933 11-22 23:50:58 Write content of sandbox_case.py:411 | os.kill = no_signal
  L4933 11-22 23:50:58 Write content of sandbox_case.py:421 | os.kill = real_kill
== retired_runner: 2 matching lines
  L4766 11-22 23:36:18 Write content of finish_note.sh:30 | [ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || { echo "STOP: launch manifest"; grep -v ': OK$' 
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:26 | [ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || { echo "STOP: launch manifest"; exit 3; }
not covered: processes or other sessions not started by a tool call of this session; files a called program writes without naming them in the call
scan_end

~~~~

## Appendix F. Files changed in the task directory since the correction note

~~~~text
2026-11-22 23:38:52 checks/20261122_cl526/recon_my_241.sh
2026-11-22 23:38:53 checks/20261122_cl526/records/my_recon_01/frozen.sha256
2026-11-22 23:39:01 checks/20261122_cl526/records/my_recon_01/recon.wrapper_stderr.txt
2026-11-22 23:39:03 checks/20261122_cl526/records/my_recon_01/recon.stdout.txt
2026-11-22 23:39:03 checks/20261122_cl526/records/my_recon_01/recon.wrapper_output.txt
2026-11-22 23:39:03 checks/20261122_cl526/records/my_recon_01/send.txt
2026-11-22 23:40:38 checks/20261122_cl514/records/poll_03/done_00017.txt
2026-11-22 23:40:38 checks/20261122_cl514/records/poll_03/tick_00017.txt
2026-11-22 23:40:46 checks/20261122_supp09_s1/records/poll_02/tick_17.txt
2026-11-22 23:41:15 checks/20261122_cl526/check_my_prestart.py
2026-11-22 23:41:15 checks/20261122_cl526/cl417_lib.py
2026-11-22 23:41:15 checks/20261122_cl526/collect_my_241.sh
2026-11-22 23:41:15 checks/20261122_cl526/run_my_checks.sh
2026-11-22 23:41:15 checks/20261122_cl526/verify_my_241.py
2026-11-22 23:41:24 checks/20261122_cl526/records/my_checks_01/frozen.sha256
2026-11-22 23:41:25 checks/20261122_cl526/records/my_checks_01/generator.sha256
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/MADE.json
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/formal_application.json
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/frozen_roots.json
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/job.json
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/job_payload.json
2026-11-22 23:41:26 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/MADE.json
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/formal_application.json
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/frozen_roots.json
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/job.json
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/job_payload.json
2026-11-22 23:41:28 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen.txt
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/MADE.json
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/formal_application.json
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/frozen_roots.json
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/job.json
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/job_payload.json
2026-11-22 23:41:29 checks/20261122_cl526/records/my_checks_01/regen/241/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh
2026-11-22 23:41:31 checks/20261122_cl526/records/my_checks_01/prestart.rc
2026-11-22 23:41:31 checks/20261122_cl526/records/my_checks_01/prestart.txt
2026-11-22 23:41:33 checks/20261122_cl526/records/my_checks_01/collect.wrapper_stderr.txt
2026-11-22 23:42:17 checks/20261122_cl526/records/my_checks_01/collect.stdout.txt
2026-11-22 23:42:17 checks/20261122_cl526/records/my_checks_01/collect.wrapper_output.txt
2026-11-22 23:42:17 checks/20261122_cl526/records/my_checks_01/send.txt
2026-11-22 23:42:25 checks/20261122_cl526/records/my_checks_01/bytes_241.rc
2026-11-22 23:42:25 checks/20261122_cl526/records/my_checks_01/bytes_241.txt
2026-11-22 23:45:43 checks/20261122_cl514/records/poll_03/done_00018.txt
2026-11-22 23:45:43 checks/20261122_cl514/records/poll_03/tick_00018.txt
2026-11-22 23:46:07 checks/20261122_cl526/check_rule13_text.py
2026-11-22 23:46:08 checks/20261122_cl526/records/rule13_text_01/frozen.sha256
2026-11-22 23:46:08 checks/20261122_cl526/records/rule13_text_01/output.txt
2026-11-22 23:47:54 checks/20261122_cl526/build_package.py
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/build.txt
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/frozen.sha256
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/DIFF_start_my_to_cl526.diff
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/DIFF_watch_v3_to_v4.diff
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/SCRIPT_SHA256.json
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/cpu_probe.py
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/install_watch4_241.sh
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/plain/cl417-my-smokeb2-s20261007-v1.start_241.plain.txt
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/plain/cl417-my-smokeb3-s20261007-v1.start_241.plain.txt
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/plain/start_241_my_cl526.plain.txt
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/start_241_my_cl526.sh
2026-11-22 23:47:56 checks/20261122_cl526/records/package_build_01/package/watch_241_v4.py
2026-11-22 23:50:48 checks/20261122_cl514/records/poll_03/done_00019.txt
2026-11-22 23:50:48 checks/20261122_cl514/records/poll_03/tick_00019.txt
2026-11-22 23:51:01 checks/20261122_supp09_s1/records/poll_02/tick_18.txt
2026-11-22 23:52:25 checks/20261122_cl526/make_fixtures.py
2026-11-22 23:52:25 checks/20261122_cl526/rehearse_package.py
2026-11-22 23:52:25 checks/20261122_cl526/run_package_rehearsal.sh
2026-11-22 23:52:25 checks/20261122_cl526/sandbox_case.py
2026-11-22 23:52:25 checks/20261122_cl526/wsl_rehearsal.sh
2026-11-22 23:52:27 checks/20261122_cl526/records/rehearsal_01/frozen.sha256
2026-11-22 23:52:29 checks/20261122_cl526/records/rehearsal_01/package.sha256
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures.txt
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/TODAY.json
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/job/job_formal_local.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/job/mx_v2.job.json
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/job/mx_v2.job_payload.json
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/package/SCRIPT_SHA256.json
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/package/cpu_probe.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/package/install_watch4_241.sh
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/package/start_241_my_cl526.sh
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/package/watch_241_v4.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/bin/diag_init.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/inputs/my.json
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_budget.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_checkpoint.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_config.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_determinism.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_env.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_launcher.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_ledger.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_lr_adapter.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_samples.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_stop.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/entry_verification.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/lineage_check.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/rebuild/src/train_entry.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/v3/SCRIPT_SHA256.json.b64.installer
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/v3/watch_241_v3.py
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/watch3_scripts/cl417-my-s20261007-v1/start_241.sh
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/watch3_scripts/cl417-my-smokeb2-s20261007-v1/start_241.sh
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/fixtures/watch3_scripts/cl417-my-smokeb3-s20261007-v1/start_241.sh
2026-11-22 23:52:30 checks/20261122_cl526/records/rehearsal_01/stderr.txt
2026-11-22 23:53:40 checks/20261122_cl526/records/rehearsal_01/output.txt
2026-11-22 23:53:40 checks/20261122_cl526/records/rehearsal_01/rc.txt
2026-11-22 23:55:54 checks/20261122_cl514/records/poll_03/done_00020.txt
2026-11-22 23:55:54 checks/20261122_cl514/records/poll_03/tick_00020.txt
2026-11-23 00:00:35 checks/20261122_cl526/audit_rehearsal_01.py
2026-11-23 00:00:35 checks/20261122_cl526/finish_stop_rehearsal.sh
2026-11-23 00:00:35 checks/20261122_cl526/stop_body_rehearsal_01.md
2026-11-23 00:00:36 checks/20261122_cl526/records/finish_stop_rehearsal/check_frozen.txt
2026-11-23 00:00:37 checks/20261122_cl526/records/finish_stop_rehearsal/check_SHA256SUMS_CL417_SUPP09_S1.txt
2026-11-23 00:00:37 checks/20261122_cl526/records/finish_stop_rehearsal/check_SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt
2026-11-23 00:00:37 checks/20261122_cl526/records/finish_stop_rehearsal/check_package.txt
2026-11-23 00:00:38 checks/20261122_cl526/records/finish_stop_rehearsal/check_SHA256SUMS_CL417_CL514_31B.txt
2026-11-23 00:00:38 checks/20261122_cl526/records/finish_stop_rehearsal/check_SHA256SUMS_CL417_CL521.txt
2026-11-23 00:00:38 checks/20261122_cl526/records/finish_stop_rehearsal/check_SHA256SUMS_CL417_CORRECTION_NOTE.txt
2026-11-23 00:00:39 checks/20261122_cl526/records/finish_stop_rehearsal/check_stage_a.txt
2026-11-23 00:00:40 checks/20261122_cl526/records/finish_stop_rehearsal/check_launch.txt
2026-11-23 00:00:41 checks/20261122_cl526/records/finish_stop_rehearsal/frozen.sha256
2026-11-23 00:00:42 checks/20261122_cl526/records/finish_stop_rehearsal/audit.txt
2026-11-23 00:00:54 checks/20261122_cl514/records/poll_03/tick_00021.txt
2026-11-23 00:00:55 checks/20261122_cl526/records/finish_stop_rehearsal/check_finish_frozen.txt
2026-11-23 00:00:55 checks/20261122_cl526/records/finish_stop_rehearsal/wsl_copies.txt
2026-11-23 00:00:55 checks/20261122_cl526/scan_commands_v6.py
2026-11-23 00:00:56 checks/20261122_cl526/records/finish_stop_rehearsal/files_changed_since_last_delivery.txt
2026-11-23 00:00:56 checks/20261122_cl526/records/finish_stop_rehearsal/scan_v5_to_v6.diff

~~~~
