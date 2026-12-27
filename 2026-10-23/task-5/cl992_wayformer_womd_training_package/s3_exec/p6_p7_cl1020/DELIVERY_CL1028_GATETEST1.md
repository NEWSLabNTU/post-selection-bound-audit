# CL1028 first return: segment 1 switched, hand-over started, batch 128 compared bit for bit after all [C01]

Tier 1 - if this is wrong the coordinator plans the card on a wrong state; recovered by: both waiters log every change, and no label is read [N01].
Action: none

Written 2026-12-12 20:16, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1028 r2 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

## 1 Both scripts ran once and returned 0

| | `switch_241.sh` [C02] | `deploy_and_start_handover_241.sh` [C03] |
|---|---|---|
| Console, whole | `records\SWITCH_241_console.txt` [C04] | `records\DEPLOY_HANDOVER_console.txt` [C05] |
| SSH record | `ssh_log\7163_10.4.42.241`, stdout lines 1-41 | `ssh_log\7164_10.4.42.241`, stdout lines 1-60 |
| Run | 20:10:16 to 20:12:55 [C06][C07] | 20:13:06 to 20:13:11 [C08][C09] |

- The old release was renamed at 20:10:17 [C10]. The first waiter logged the missing file at 20:10:43 and had not launched [C11].
- The allocator setting was read back from the new waiter [C12]; after that the new release was placed. The waiter accepted it at 20:12:42 [C13].
- The hand-over is armed and sees the sealed input gates [C14]. Segment 1 has not started: the fit still runs.

All events of both waiters and of the hand-over are in `records\FIRST_RETURN_241.txt`, lines 29-44 [C15].

## 2 The default arm had already finished: batch 128 is identical

Your section 4 asked me to end the queued process. There was none left: it got its 27,536 MiB and finished at 19:28:29 [C16], before your release was written. **I signalled nothing.**

| Batch 128, all 5,858 windows | Process peak, MiB | Reserved, MiB | Lowest free on GPU0, MiB |
|---|---|---|---|
| expandable [C17] | 22,670 | 22,024 | 619 |
| default [C18] | 27,260 | 26,614 | 165 |

- **All four outputs are bit for bit the same under both settings** [C19].
- This replaces reason 3 in section 0 of your release (no measurement at batch 128) [C20]. The sentence for records can now say: compared at batch 12, 24 and 128, identical on all windows, seed 06, RTX 5090.
- My last delivery reported the 19:01 reading, when this arm was still waiting. It was right then and is out of date now.
- A cost you should know: 165 MiB were left on GPU0 for up to two minutes. Every process there now started after 19:28 [C21], so I cannot tell whether another job failed for lack of memory at that time.

Before I found this out I sent the ending script twice; neither signalled anything:
1. The SSH wrapper refused the first for the word it does not allow [C22]. Nothing reached 241.
2. I then used the wrapper's own option for one's own approved process. The script stopped at its first check: no such tmux session [C23].

## 3 The fit on GPU1

Our process on GPU1 changed from 3628197 to 1498207 at 19:21 [C24]. It is the same fit: the new one is a child of the fit's launcher started at 13:33 [C25]. The fit's `EXIT.json` did not exist at 20:14 [C26]. For about three minutes none of our processes held the card, but both waiters also need the fit's exit, so nothing started.

## 4 Seeds 07 and 08 (142, read at 20:15)

| Seed | Checkpoints of 150 | Last one | Pace, last 12 epochs | Estimated end |
|---|---|---|---|---|
| 07 [C27] | 112 | 12-12 20:04 | 1,665 s per epoch | 12-13 13:38 |
| 08 [C28] | 41 | 12-12 20:09 | 1,646 s per epoch | 12-14 21:59 |

P6 for a seed can begin once its training has written its end record; I plan 07 for the afternoon of 12-13 and 08 for the night of 12-14. The estimates assume that the pace holds.

## 5 What I read next

- One read-only observer [C29] waits for segment 1, reads the card every 15 s while it runs, and collects the hand-over's threshold, release digest and ALLOCATOR line. That is the second return.
- Later segments: one reading every 30 minutes until all twelve are sealed or one stops.
- I report if segment 1 has not started two hours after the fit exits, and at any stopped or FAILED.

Nothing is needed from you now [N01].

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl1028_wfwomd_switch_handover_gate
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | pc  | T5\cl471_wayformer_training\remote\ssh142.py
WRITE  | pc  | T5\cl471_wayformer_training\remote\ssh142_log\*
WRITE  | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
READ   | 142 | /tmp3/thsxw_wf/womd_v1
```

```claims
C01 | sha | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 6786557508614f863abb8ef2e08b111941dd615422565868c72c25f20bbb7b8f
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_seg1x_T22928\switch_241.sh | 62c386b950b1ae282bb821b658d2ea8c51cce305418f4d2318b795299741e3ed
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\release_handover_s06_x\deploy_and_start_handover_241.sh | 738000cd2ee292ba3fb6357caf4b62f6ff5f2b2358d3e56ca2bf9e698bf8eb47
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 8c11d7a3e89219e313ac2525bfac9269fb4a398483c413b89202d4736cf7106e
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DEPLOY_HANDOVER_console.txt | ecfee892109d7490333a47f8a93e47c905d3c1878b44c83ae1f3afb2dd2df127
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 32 | contains "2026-12-12 20:10:16"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 41 | contains "2026-12-12 20:12:55"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DEPLOY_HANDOVER_console.txt | 32 | contains "20:13:06"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\DEPLOY_HANDOVER_console.txt | 60 | contains "20:13:11"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 34 | contains "MOVED ASIDE 2026-12-12 20:10:17"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 37 | contains ""release": "no release file with sidecar", "seen": null, "time": "2026-12-12T20:10:43+08:00""
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\SWITCH_241_console.txt | 36 | contains "PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 41 | contains ""release": "ok""
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 44 | contains ""input_gates_sealed": true, "kind": "state", "reference_sealed": false, "segment_1": null"
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 1f16c253145bed52e8755025daa1d00fc13655672a9793f3addd9c8a0039869a
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 28 | contains "{"kind": "done", "time": "2026-12-12T19:28:29+08:00"}"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 24 | contains ""least_free_on_card_mib": 619, "process_peak_mib": 22670, "rc": 0, "readings": 287, "reserved_mib": 22024.0"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 26 | contains ""least_free_on_card_mib": 165, "process_peak_mib": 27260, "rc": 0, "readings": 222, "reserved_mib": 26614.0"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 27 | contains "{"all_identical": true, "batch": 128"
C20 | line | T5\cl1028_wfwomd_switch_handover_gate\RELEASE_CL1028_WFWOMD_S06_SWITCH_AND_HANDOVER_r2.md | 24 | contains "没有测量"
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\GPU0_STARTS_241.txt | 0741fc2f2fa4e201194ae34c6bd6d25cb8acc9aa02816582b9b88d7f839537c2
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\END_MEMTEST_refused_by_wrapper.txt | 1 | contains "REFUSED: denied word"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\END_MEMTEST_console.txt | 12 | contains "STOP no tmux session"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIRST_RETURN_241.txt | 35 | contains ""ours": []}, "time": "2026-12-12T19:21:35+08:00""
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIT_IDENTITY_241.txt | 9 | contains "Sat Dec 12 19:21:18 2026"
C26 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\FIT_IDENTITY_241.txt | f6ab74d7f940addbb127a6b8aa9cbb91b45ee71d8272aa95bef160785437b2a9
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 1 | contains "seed 07: 112 of 150 checkpoints, last 12-12 20:04, 1665 s per epoch over the last 12, end about 12-13 13:38"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\ETA_0708.txt | 2 | contains "seed 08: 41 of 150 checkpoints, last 12-12 20:09, 1646 s per epoch over the last 12, end about 12-14 21:59"
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\observe_seg1x_241.sh | 2e78e9c3e9f30a5664ba046ad8953006114a85249d66e5a350c92dd276edde6d
N01 | nocode | my statement of state and plan at writing
```
