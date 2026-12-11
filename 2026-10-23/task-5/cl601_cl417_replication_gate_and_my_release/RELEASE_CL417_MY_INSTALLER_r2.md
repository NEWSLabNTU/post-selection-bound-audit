# CL601: release of the M_Y installer on 241 (CL417 step 4), and the reading of design 5.3

Clock read before writing: 2026-11-23 19:03 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL587_REPLICATION.md` (`509c43cc6e1837448c25900bc3d5e6eb50616117b8d0969111b7ffa0edebc6ae`).

**Sending this file to you is the lead's approval of sections 1, 2 and 4, and his confirmation of section 3.** If it reaches you, he has read them. Nothing else is approved by it. It replaces `D:\Codex\2026-10-23\task-5\cl585_cl417_my_release\RELEASE_CL417_MY_INSTALLER.md`, which was never sent and is void.

What this serves: the exposure sentence of the paper compares two models from two deletion lists, each trained once under the registered configuration (frozen design `D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`, `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, line 116: "另核实际初始化、软硬件及数据顺序").

## 0 Basis (all digests recomputed by me on the PC today)

```text
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\package_my\install_watch4_241.sh
cd256a0e750cc78e1fb0b34f6170e140481c28a9532ab236d8d9261aa953ad0d
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\ssh_log_pinned_cl574.py
6d906d7de759c012e25fe1f87e8008f6e7ce6d8e9dd4b1d4cf87905bfcf7b3cb
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\RULING_CL417_STEP4_PRESEND_QUERY.md
f406950a0d3613e4215e1d13d999652358fae3dc63e65bbfbc3f7b342aa04b1c
D:\Codex\2026-10-23\task-5\cl582_addendum_cl580_and_cl417_query\RULING_CL417_PRESEND_QUERY_ACCEPTED_r2.md
b84343253e3b8630d4dcca4bee0f79e283b095ed2db33d131e2480b9e011123b
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_STEP4_MY_PACKAGE.md
e5cfcddabceb8d888dfedd6c80961d06b9131e3cf9c51c308b2205b8e3248810
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl587\build_replication_cl587_r2.py
8695ffa5cbbdc0e81fc54a4e0db2b95e03300e82ccc6dc0fa3913a3c817519bc
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl587\judge_replication_cl587_r2.py
e6e7ee0deff8dd8579d8b4fb0c3cc0858b7dc7eae5e384df452c22b8ee71e264
D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261123_cl587\records\send_01\mx.stdout.txt
cfcfe3a27dee66b89e35671ed9f5d20aee302c935dd90516bd3e512eb308b567
```

Verify these eight with a saved script before anything else; on any mismatch stop and report. My pre-launch files for this release (for your information; you need not open them): the walk, the evidence inventory and their two addenda under `cl574_cl417_my_prelaunch\`, `cl581_cl417_presend_query_accepted\` and this folder.

## 1 Released: send the installer once

1. Before the send: the newest complete poll4 probe is less than 300 s old and shows `watchers=0`, the watcher absent and M_Y not deployed. If it shows anything else, do not send; report.
2. Send, once, exactly the command of CL574 section 4 (the third file of the basis; copy the command from that file by script, do not retype it).
3. Read the output as CL574 section 4 and section 7 step 2 of your step-4 report say. The saved phase is `waiting_mx_end`, or a later non-held phase if M_X has ended by then. Anything else, a time-out or a lost connection included: stop, report, never send again. A log-folder number collision raises before anything is sent; then the same command may be given once more.
4. After a good send: poll4 and its waiter keep running. Rules A to E of CL574 section 5 apply from that moment, unchanged. When poll4 shows `watch_phase=launched`, `my_job=alive` and `my_stale=no`, run the post-start collector and verifier once, as accepted in CL582 section 5 (the fourth file of the basis), and deliver their raw outputs. A FAIL there is reported, never repaired on 241.

Not released by this file: any second send, any start of `ctl` by hand, any signal on 241, any change to M_X v2.

## 2 Operator rules, accepted by the lead (CL574 section 6, restated)

1. From M_X's end until M_Y's first step, no other GPU process of this account on GPU 1.
2. When M_X ends, a person looks at GPU 1's free memory; below 16,384 MiB nothing starts and nothing alarms. Your report after M_X's end carries the GPU 1 lines for this. Your last estimate (about 17,800 MiB free once M_X ends, about 1,400 above the threshold) is noted; it depends on other accounts.
3. This PC, the VPN and your session stay up from the send until the post-start check is done.

## 3 Design line 116, "the actual initialisation": how it is met, for the lead's confirmation

The formal training flow does not save initial weights (`train_entry.py:845, 931`), so M_X's cannot be measured directly. The clause is met by the following, and the paper states it in these terms:

- **Measured (CL587, your report above; I recomputed the result from the raw output):** three launches of M_X's registered configuration on 241 (start check b1, formal v1, formal v2; v1 and v2 in different data directories) are bit-identical in their seeded Python, NumPy and torch states, dataset manifest and shuffle trace, in the loss and learning-rate bytes of every one of 16,478 steps, in the order of samples drawn, and in the full training state at epochs 1, 2 and 3. The only checkpoint difference is the configuration hash that records the run's name and directories.
- **Measured (11-22 rebuild, `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`, `8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85`, 54 checks PASS):** the entry's own model construction, run on CPU on 241 for seed 2, M_X v2 and M_Y, gives identical parameter bytes for the three, from seeded states equal to those the three real launches recorded (the same digests appear in the CL587 raw output and in the rebuild outputs).
- **Inference, to be written as one:** M_X's actual initial weights are the rebuilt ones. Not measured: the weights themselves at M_X's start.
- **M_Y, to be measured:** step 6b of its start script repeats the rebuild before the job starts and stops on any difference; the post-start verifier compares M_Y's seeded event with M_X's (D7s) and the rebuild (D10); section 4 adds the replication comparison for M_Y.
- **Software, hardware and data order:** the 13:59 query (job and shell environments agree; AVX2, torch 2.11.0+cu128), verifier checks D2, D8 and D9 after M_Y's start, and E2/E4 of the replication comparisons.
- **Scope:** one host, one environment. Nothing is claimed about other machines.

This closes item 8 of your step-4 report.

## 4 After M_Y's post-start check passes: one replication comparison for M_Y

Purpose: the same measurement for M_Y that CL587 gave for M_X. Read-only, once.

1. Build a script from `build_replication_cl587_r2.py` (basis, sixth file) in a **new** builder file whose only differences are the run table and the pairs:
   - runs: `yb2` = `/home/thsxw/cl417_exposure/smoke/my_r2_b2/runtime`, identity `cl417-my-smokeb2-s20261007-v1`; `yb3` = `/home/thsxw/cl417_exposure/smoke/my_r2_b3/runtime`, identity `cl417-my-smokeb3-s20261007-v1`; `my` = `/home/thsxw/cl417_exposure/my_r2/runtime`, identity `cl417-my-s20261007-v1`. (I read these three `WD` values from lines 5-9 of the three `start_241.sh` under `launch\out_r2\241\00000000_04_00.0\`; your builder reads them from those files, not from this text.)
   - pairs: (`yb2`, `my`) and (`yb3`, `my`); the growing side is `my`.
   - Print the diff of the two builders; the copied `deep_compare` lines stay byte-equal (your `check_copied_text.py`).
2. The judge is `judge_replication_cl587_r2.py`, unchanged. A start check that did not run (absent directory, or `yb3` when b2 succeeded) is a result, "not compared", and does not count against the reading.
3. One local run of your r2 test with the world's three paths renamed is enough; it is your own tool, and the self-resolved rules of note 02 apply.
4. Send once, between two poll4 probes, with `send_one.py` as for CL587; nice 19, no GPU, `my`'s growing logs read only through the first K lines.
5. Additionally, by a saved local script and without another send: the four E1 values of M_Y (from this output) against the four E1 values of M_X in the CL587 raw output (basis, eighth file). Print observed beside expected.

Expected, written now: for every start check that ran, E1-E4 hold with K at least 50; no checkpoint is expected on the start-check side (E5′ `NONE`). The cross-arm E1 values are equal.

How it will be read: all hold — M_Y's launch from its configuration is bit-reproducible on this host, as M_X's is. A difference at step row 0 or in E1/E2, or a cross-arm E1 difference: M_Y did not start as its start check did, or not from M_X's random state. Stop and report; M_Y is **not** signalled; I rule. A first difference at a later row with row 0 equal: report the row; I rule.

Deliver the raw outputs, the judge output, the scope statement and the scan. Then stop.

## 5 What I read for this release

Read in full: the installer, watcher v4, the arm start script outside its embedded code (lines 1-170 and 7676-7707; the embedded files by digest against M_X v2's), `job_formal_local.py` (all 1,022 lines), `train_entry.py` (all 988), `compare_runs.py`, the post-start collector, its builder and the verifier, the six harness scripts, the post-start and poll4 rehearsal drivers, the 13:59 query with its builder, judge, world and cases, the correction note with its appendices, the frozen design, your reports, the CL587 script r2 and judge r2, and the CL587 raw output.

Not read: superseded versions of your scripts (r1 files, earlier worlds and judges), the agent scope audit scripts, the line-by-line hits of your rule-12 scans (I read their count lines), and the local test world of CL587.

## 6 Constraints and guard

No truth, label or score is read. M_X v2 is not signalled or changed. `nvidia-smi` first; other users' processes and `nvidia-cuda-mps-server` are not touched; no sudo. Do not improvise a command on 241: the installer, poll4's probe, the post-start collector and the section-4 script are the only things sent. Guard against: a second installer send after an unclear first one; editing a judge or an expectation after an output is seen; reading M_Y's growing logs beyond K. If any sentence here does not match what you see, stop and ask.

Check discipline v3 and its three application texts stay in force, unchanged:

```text
D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md
e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9
D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md
7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d
D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md
60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185
D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md
d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1
```
