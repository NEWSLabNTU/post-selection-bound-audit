# CL722 Phase A transfer delivery and GPU 0 binding refusal

Tier 2 - the eventual MTR measurement shares host 142 with an active formal Wayformer run. The GPU binding must establish the intended MIG identity, capacity and occupancy before any trial launch.
Action: none
Scope is the completed transfer, the direct-route probe and cleanup, and the attempted Phase A receiver-plan binding. [C01][C02][C03][C04]

## 1. Transfer complete

At 23:24:59 Taipei time, 142 completed both independent whole-file SHA-256 checks. The original transfer token `ee03feda7b3d4f06a64baf2f3703c0bb` and certified prefix were preserved. The ledger contains 117 verified chunks, totaling 31,027,076,844 bytes, with median certified chunk rate 1.89 MiB/s and a receiver cap of 16 MiB/s. The final readback confirmed both destination files and their matching hard-link anchors. [C03][C04]

| Receiver file under `/tmp3/thsxw_cl722_mtr_trial_20261128` | Bytes | Receiver inode | Matching receiver and source SHA-256 |
|---|---:|---:|---|
| `0.h5` | 31,018,435,554 | 67174762 | `0f8c114949ac…` [C04] |
| `file_list.pkl` | 8,641,290 | 67174763 | `9947dcbda1a4…` [C04] |

The earlier 49-chunk prefix remained the starting point. Once the owner reconnected 142's VPN, the 20:39:20 readback verified `formal-s20261008-v1`, PID 1040823, `running` on GPU 1, and inode 67174762 before any resumed data write. The transfer rewrote the unverified range starting at byte 13,153,337,344. The controller logged a five-hour absolute deadline and recorded 42 readback connection waits before the first successful resumed readback. The current receiver readback at 23:25:17 again confirmed the same run and PID. The causal attribution to the VPN is the owner's account. [C01][C03][C04][C05]

The direct route was probed under the owner's explicit temporary-agent conditions. The constrained Git OpenSSH agent loaded the existing local key without prompting for a passphrase. The 243 session verified the task-local pinned host-key file, but its SSH connection to 142 timed out before the readback, no-op and zero-block stages. The runner cleared the temporary agent identities and requested its termination before the fallback ran. The cleanup readback showed Windows `ssh-agent` still stopped and disabled, zero agent processes and no task agent socket. A 94-byte public `known_hosts_142` pin remains in `/mnt/disk1/thsxw/cl722_direct_route_20261128` on 243. The zero-data probe file on 142 was never created. [C02][C06][C07]

## 2. Phase A preparation and stop

The review copy provides the initial S1–S8 results, the 187-file source comparison and both compiled operator imports, the all-record shape scan, and the R1–R7 and native-step synthetic acceptance checks. The independent shape-based shared-memory bounds are 8,017,772,544 B for R1, 4,008,886,272 B for R2 and 3,085,271,040 B for R3. Corresponding host numeric tensor bounds are 17,037,766,656 B, 8,518,883,328 B and 9,022,451,712 B. [C08][C09]

Receipt 0057 uploaded and verified the first bound candidate scripts. The finalizer then failed while reading the formal Wayformer config's field wrappers. Receipt 0058 showed every relevant field was a `value` object, consistent with the formal config generator. The corrective revision was saved under new names and passed its local wrapper-format and digest checks. Receipt 0059 verified the four revised uploads and progressed past data/config checks to the live GPU guard. [C10][C11][C12][C13][C14]

Receipt 0059's finalizer failed at `nvidia-smi -i 0`, exit status 14. Receipt 0060 reproduced the status in a read-only diagnosis and captured the raw `infoROM is corrupted at gpu 0000:01:00.0` warning, at the same time showing the bound MIG, 1 MiB used out of 40,443 MiB, and no GPU 0 compute process. The all-GPU compute query returned prior Wayformer PID 1040823 on GPU 1. The finalizer did not create `trial_input_plan.json`. Phase A did not launch the optional smoke. Phase B remained outside this execution. [C14][C15][C16]

A corrected binding should retain the bound MIG UUID, compute occupancy and capacity checks and obtain their values through query paths with a validated status and output. The first finalizer and r2 attempt are preserved. No further plan attempt followed receipt 0060. [C12][C14][C15]

## 3. Premises and command scope

The Codex tool record, wrapper receipts 0054–0060 and the live relay ledger delimit the period. The direct probe had a separate local ephemeral-agent execution and cleanup receipt. The authorized temporary key operations affected its private agent socket and memory. The remote writes were the pinned public host-key file in the 243 task directory, the retained transfer data and anchors on 142, and the staged candidate trial files in the 142 task directory. The command record contains no remote delete, move, system or SSH configuration change, signal to a remote process, formal checkpoint read, protected data access, or model/GPU launch. [C01][C02][C03][C06][C07][C10][C14][C15]

Primary premises are the exact rulings, final ledger and receiver readback, direct probe receipt, agent cleanup, and 142 raw diagnostics. Acceptance procedures and the reviewed script/metadata lists are bound in the r1 and r2 trial-script manifests. Unavailable are the final receiver plan, runtime smoke evidence and all Phase B measurements. [C03][C04][C07][C08][C13][C16]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_RELAY_RESUME_AFTER_142_DROP.md | e740e2b44eeb2b2ca52d3fc61cfcaea9a2f2ab07f8c95241ce379a652650fa66
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md | 38c81ce4a570d6f906e16c8c64b739f86b11feb69d7f479849c7f2d68553f917
C03 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | e675974f21a049628a6be8eea927c9dba29f5f40436ac530cead90c16174e3ec
C04 | sha | T5\cl722_mtr_trial_dispatch\completed_relay_readback_20261128.json | 6a089e786b1c22cbbbed955e3b2b50cfd248bea7fccf3b8b97c074ab65c66493
C05 | sha | T5\cl722_mtr_trial_dispatch\relay_progress_complete_20261128.json | 248796fc426dd7b4b977ceb58b09722d12f8333068cdcfc65085348ff6488310
C06 | sha | T5\cl722_mtr_trial_dispatch\direct_probe_execution_20261128.txt | 090e16897a2a0ba5751522c5ae6df6f7ca9889b297767f9112885159a2820ea6
C07 | sha | T5\cl722_mtr_trial_dispatch\direct_probe_cleanup_20261128.txt | 80d36ffa8cdb9d25e6dafa087104d43398c6d3e2c2320eabfb502cb2d00c8175
C08 | sha | T5\cl722_mtr_trial_dispatch\PRE_RUN_CL722_REVIEW_COPY_20261128.md | c96a8912ddac2705e0eae7f6999b4a5038a20cdc560adffafc3827a4a3b175fc
C09 | output | T5\cl722_mtr_trial_dispatch\memory_envelope_20261128.json | regex "shared_tensor_bound_bytes": 8017772544 | exactly 1
C10 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0057_10.2.15.142\stderr.txt | regex TypeError: string indices must be integers | exactly 1
C11 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0058_10.2.15.142\stdout.txt | regex CONFIG_SHAPE train_roots | exactly 1
C12 | output | T5\cl722_mtr_trial_dispatch\check_trial_formal_config_r2_output.txt | regex (?m)^TRIAL_FORMAL_CONFIG_R2_PASS$ | exactly 1
C13 | sha | T5\cl722_mtr_trial_dispatch\trial_script_binding_r2_20261128.json | 3d59f80ab97214dfea55039c56e96e7a90d145a14a6268e6ae73cd5dbe406a79
C14 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0059_10.2.15.142\stderr.txt | regex returned non-zero exit status 14 | exactly 1
C15 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\stdout.txt | 676055db29b6f8597effe901a58da2be7a6a46c8c4a3994fd2db775d416f4409
C16 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0060_10.2.15.142\stdout.txt | regex (?m)^TRIAL_INPUT_PLAN_ABSENT$ | exactly 1
```
