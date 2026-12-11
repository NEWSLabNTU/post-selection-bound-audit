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
