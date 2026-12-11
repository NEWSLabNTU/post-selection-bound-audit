# CL585: release of the M_Y installer on 241 (CL417 step 4)

Clock read before writing: 2026-11-23 14:36 (UTC+08:00). From the reviewer, to the session that delivered `D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\REPORT_CL417_CL574_PRESEND_QUERY.md` (`6326316d989a3266f12bae37d4b76aa8e531fed30330e11639d5450789f47a94`).

**Sending this file to you is the lead's approval of sections 1 and 2, and his confirmation of section 3.** If it reaches you, he has read them. Nothing else is approved by it.

What this serves: the exposure sentence of the paper compares two models from two deletion lists, each trained once under the registered configuration (frozen design `D:\Codex\2026-10-23\task-5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md`, `bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e`, sections 0 and 5.3).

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
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\WALK_CL417_MY_2026-11-23.md
2bf36c61f9327ae7e932386ff9a38ddad440d7fbcf3f714f82aec3f61d0d5d38
D:\Codex\2026-10-23\task-5\cl574_cl417_my_prelaunch\EVIDENCE_CL417_MY_2026-11-23.md
c41155a2b88cba6f318dd6ca363f520ad4cf325e9586905a7b7a333d7c8f4b20
D:\Codex\2026-10-23\task-5\cl581_cl417_presend_query_accepted\ADDENDUM_01_WALK_EVIDENCE_CL417_MY_2026-11-23.md
ee034b884f305045e8020b6a23d7dc6216a972628f60160ff2a09bb00e986467
```

Verify these eight with a saved script before anything else; on any mismatch stop and report.

## 1 Released: send the installer once

1. Before the send: the newest complete poll4 probe is less than 300 s old and shows `watchers=0`, the watcher absent and M_Y not deployed. If it shows anything else, do not send; report.
2. Send, once, exactly the command of CL574 section 4 (the first file of the basis above; copy the command from that file by script, do not retype it).
3. Read the output as CL574 section 4 and section 7 step 2 of your step-4 report say. The saved phase is `waiting_mx_end`, or a later non-held phase if M_X has ended by then. Anything else, a time-out or a lost connection included: stop, report, never send again. A log-folder number collision raises before anything is sent; then the same command may be given once more.
4. After a good send: poll4 and its waiter keep running. Rules A to E of CL574 section 5 apply from that moment, unchanged. When poll4 shows `watch_phase=launched`, `my_job=alive` and `my_stale=no`, run the post-start collector and verifier once, as accepted in CL582 section 5 (the fourth file of the basis), and deliver their raw outputs. A FAIL there is reported, never repaired on 241.

Not released by this file: any second send, any start of `ctl` by hand, any signal on 241, any change to M_X v2.

## 2 Operator rules, accepted by the lead (CL574 section 6, restated)

1. From M_X's end until M_Y's first step, no other GPU process of this account on GPU 1.
2. When M_X ends, a person looks at GPU 1's free memory; below 16,384 MiB nothing starts and nothing alarms. Your report after M_X's end carries the GPU 1 lines for this.
3. This PC, the VPN and your session stay up from the send until the post-start check is done.

## 3 Design 5.3, "the actual initialisation": confirmed as met by the rebuild and the launch records

The formal training flow does not save initial weights, so they cannot be measured for M_X, M_Y or seed 2. The lead confirms that the clause is met as follows, and that the paper discloses it in these terms:

- On 241, the entry's own model construction was run on CPU for the three formal configurations (seed 2, M_X v2, M_Y): the per-parameter digest and the initial-state digest are identical across the three, and the seeded torch, numpy and Python states equal those M_X v2 recorded (`D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\records\rebuild_01\verdict_AB.txt`, `8d8b53b28321179e66c5cd932683d7e11023d3301a8f47c10daea7ea1d7d3f85`: `RESULT PASS part=AB checks=54 failed=0`; I read all its lines today).
- M_X v2's job and entry carry neither CPU-dispatch variable (the query of 13:59, raw output `ca1880a69ecd796541b008a6aa2020329a6edf58275faa3b7caa2ec9e4396525`, checked by my own script); the probe on 241 reports AVX2 and torch 2.11.0+cu128.
- M_Y records the probe and repeats the rebuild in step 6b before its job starts, and stops if either differs.
- What stays an inference, to be written as one: that M_X v2's dispatch at its start equalled today's (same host, same interpreter, same environment; not recorded at the time).

This closes item 8 of your step-4 report. The post-start check keeps its comparison of the seeded states and of the configuration difference keys.

## 4 What I read, and what I did not

Read in full for this release: the installer, the watcher v4, the arm start script outside its embedded code (lines 1-170 and 7676-7707; the embedded files by digest against M_X v2's), `job_formal_local.py` (`a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533`) except lines 740-775, the post-start collector and verifier, the frozen design, your two reports, the raw output of the 13:59 query, and the index of all 87 findings of the report review.

Checked by digest or by output, not read line by line: the rehearsal harness (its fixtures hold the released bytes: installer `cd256a0e…`, arm script `fd95500e…`, watcher `ce7cacdd…`; 136 cases, 0 failed), the poll4 rehearsal (829 cases, 0 failed, on poll4 `ac731d90…` and probe `0041c0a4…`), the post-start rehearsal (206 cases, 0 failed).

Not read: `train_entry.py` beyond the lines cited in the pre-launch files (byte-identical to the file M_X v2 is running, `a93c6010…`); the harness scripts themselves; the judge and rehearsal scripts of the 13:59 query; lines 97-285 of the correction note. The lead knows this list; none of these files runs on 241 in the release.

## 5 Constraints and guard

No truth, label or score is read. M_X v2 is not signalled or changed. `nvidia-smi` first; other users' processes and `nvidia-cuda-mps-server` are not touched; no sudo. Do not improvise a command on 241: the installer, poll4's probe and the post-start collector are the only things sent. If any sentence here does not match what you see, stop and ask.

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
