# CL722 Phase A pre-run delivery

Tier 2 - a wrong binding could launch a measured run on the wrong GPU or training input beside the formal Wayformer seed. The guarded launch and the separate Phase B release are the remaining controls.
Action: none
Receiver task directory is `/tmp3/thsxw_cl722_mtr_trial_20261128` on 142. The verified input plan and the r4 candidate scripts are ready for Phase B review. The optional GPU smoke ended at import. A CPU import recheck of the corrected candidate passed. [C01][C02][C03][C04]

## 1. Step 0 and preconditions

The GPU 0 ruling was accepted at its supplied digest and its adjacent CLAIMS receipt ended in PASS. The stopped report, final transfer digest evidence, and prior InfoROM receipt matched the ruling. The selected query's code 14 and warning are recorded in the input plan. Candidate r3 acceptance consumes raw receipt 0060 and rejects a changed status, warning, address, GPU row, UUID, occupancy and missing capacity. [C01][C02][C05][C06]

The observations below are from 2026-11-28, Taipei time. Receiver receipts are under `cl447_wayformer_train_h5_build/remote/ssh142_log/`. Source receipts are under `cl131_post_seed2_tools/phase_b/ssh_log/`. Each numbered operation retains `stdout.txt`, `stderr.txt` and `meta.json` locally. [C07][C08]

| Item | Observed value, Taipei time | Raw evidence |
|---|---|---|
| S1 | 16:56, `formal-s20261008-v1`, PID 1040823, running on GPU 1. The runtime's current status line then showed epoch 10. At 23:58:20 the same PID was alive on GPU 1 with state `running`. The official timing file remains the path stored in the input plan. | 142 receipts 0045, 0067. [C02][C07][C08] |
| S2 | 23:52 binding, GPU 0's `MIG-1f985427-c4d5-5325-8248-9d6294931ce8`, 40,443 MiB total, 1 MiB used and no compute process. Selected status 14 with `WARNING: infoROM is corrupted at gpu 0000:01:00.0`. 23:58:20 compute query returned the GPU 1 formal trainer. | 142 receipts 0061, 0067. [C07][C09] |
| S3 | 16:53, daemon PID 365346, deployed digest matches its local source. The watch probe is streamed by the local watcher. The existing probe receipt prefix matches its digest. The two probed persistent paths were absent. | 142 receipt 0044, local `watch_v5_4.py` and prior probe receipt cited in the review copy. [C08] |
| S4 | 16:53, `/tmp3` free 3,512,316,170,240 B, `/dev/shm` free 267,241,525,248 B, root free 45,003,374,592 B and available RAM 498,774,380,544 B. The resource inequality was rechecked during finalization. Candidate worker jobs check the current shared-memory headroom at launch. | 142 receipts 0044, 0061 and bound memory JSON. [C08][C09][C10] |
| S5 | 16:53, 14 deployed source digests matched the cited CL680 and checkout references. After building, 187 input source files in the task copy matched the deployed manifest. | 142 receipts 0044, 0049 and `check_142_source_output.txt`. [C08] |
| S6 | The task-local MTR KNN and attention operators built with CUDA 12.8 and imported with CUDA hidden. The r4 CPU validation repeated their exact digests and the selected native source digests. | 142 receipts 0049, 0066. [C04][C08] |
| S7 | Approved 243 `0.h5` and `file_list.pkl` matched the Stage A receipt. Their 142 full-file verification completed at 23:24:59. | 243 receipt 3100, final ledger and 142 receipt 0056. [C03][C08] |
| S8 | The direct 243-to-142 probe timed out. The approved PC relay used verified 256 MiB logical chunks, receiver cap 16 MiB/s and best-effort I/O priority 7, with no local payload files. The owner's VPN reconnection preceded the successful 20:39 readback and relay resumption. | Direct probe and cleanup receipts, relay ledger and final transfer report. [C03][C11] |

## 2. Transfer receipt and shared resources

The receiver checked both whole-file SHA-256 values and 31,027,076,844 total bytes. All 117 certified chunks had matching source, PC-stream and persisted digests. Raw ledger `relay_ledger_20261128.jsonl` and receiver identity `completed_relay_readback_20261128.json` identify the two inodes and their anchors. The pinned 94-byte public host-key file is retained at `/mnt/disk1/thsxw/cl722_direct_route_20261128/known_hosts_142` on 243. The temporary agent cleared its identity and exited after the failed direct probe. Its socket is absent and the Windows service remains stopped and disabled. [C03][C11][C18]

| Segment | Batch | Collated bytes per batch | Shared tensor queue bound | Host tensor bound |
|---|---:|---:|---:|---:|
| R1 | 256 | 501,110,784 | 8,017,772,544 | 17,037,766,656 |
| R2 | 128 | 250,555,392 | 4,008,886,272 | 8,518,883,328 |
| R3 | 256 | 192,829,440 | 3,085,271,040 | 9,022,451,712 |

The calculation uses the completed 243 metadata-only shape scan over 15,772 rows, eight workers and two prefetched batches per worker. Host figures cover numeric tensor payload, worker raw/collator buffers and two main-process buffers. The figures are modeled bounds over those buffers, with live safety checks before worker launch. [C08][C10]

## 3. Candidate scripts and acceptance plan

The common launcher is `/tmp3/thsxw_cl722_mtr_trial_20261128/trial_segment_r4.sh`, SHA-256 `efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c` [C12]. It calls `trial_run_r4.py`, SHA-256 `28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d` [C13]. The receiver input plan is `trial_input_plan.json`, SHA-256 `b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc` [C02]. Its local byte-exact export is `trial_input_plan_142_r3_20261128.json`. Receipt 0067 rechecked the launcher, driver, import route, GPU guard and plan after upload. [C02][C07][C12][C13]

Each row uses `bash ./trial_segment_r4.sh <segment> <bound-plan-sha256> --phase-b-release <task-local-release> --phase-b-release-sha256 <bound-release-sha256>` from the receiver directory. The release path and digest remain to be supplied in the separately authorized release. [C12][C14]

| Segment argument | Candidate settings and data |
|---|---|
| `R1` | MTR, batch 256, 768 polylines, 8 workers, 24 steps and 4 warmup steps. |
| `R2` | MTR, batch 128, 768 polylines, 8 workers, 24 steps and 4 warmup steps. |
| `R3` | MTR, batch 256, first 256 polylines, 8 workers, 24 steps and 4 warmup steps. |
| `R4` | MTR training-cache throughput, 384 preloaded records. Batch 1 and 128, eval and no-grad, full and prediction-only forward, GPU-resident and RAM-to-device. |
| `R5` | Wayformer training batch 0001 in its formal launch-bound configuration, same throughput boundaries as R4. |
| `R6`, `R7` | No separate program argument. Each authorized segment reads the bound MIG and the formal Wayformer timing window. |

`ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md` specifies per-row checks and fixtures. `trial_script_binding_20261128.json` binds the common modules and initial synthetic checker; the r2, r3 and r4 bindings cover the scoped corrections. GPU measurements, the real CUDA allocation/delay checks and the real native step remain Phase B evidence. [C04][C05][C08][C12][C14][C15]

The optional smoke launched once at 23:52:59 and ended at 23:53:25 with rc 1. It failed before dataset opening or CUDA discovery because importing the shared UniTraj registries reached the unrelated FMAE `natten` dependency. The r4 correction follows the deployed formal dispatcher's path-only package-loading route for the two selected packages. In receipt 0066, the selected dataset, base model, MTR and Wayformer modules and both operators imported from the verified task copy. CUDA remained uninitialized during this CPU check. The r3 smoke and correction receipts remain in place. [C04][C06][C12][C16][C17]

## 4. Premises, scan and handoff

The scan covers the current Codex turn's `exec_command` and SSH wrapper records from the GPU 0 ruling to receipt 0067. `CL722_PHASE_A_COMMAND_SCAN_20261128.txt` saves the exact scan scope and results. `CL722_PHASE_A_REVIEW_REVISIONS_20261128.patch` contains the old-to-new script differences. Earlier transfer and agent operations are recorded in the preceding transfer review. Premises for sections 1–2 are the governing rulings, wrapper readbacks, stage compiler and shape receipts, final transfer receipts, and plan. Premises for section 3 are the uploaded script identities, pre-run bindings, acceptance results and the single smoke receipt. The deployed namespace function is the source of the import-route correction. [C01][C03][C04][C07][C08][C12][C13][C16][C17][C19]

Remote writes in this turn were the guarded appends of r3 and r4 files, the exclusive input plan and the smoke receipts in the receiver task directory. The scan found no remote deletes, moves, process signals to another workload, new data paths, protected data use, or configuration changes. At 23:58:20 the closeout readback showed no other task workload process and the original trainer on GPU 1. Phase B results are absent. [C07][C16]

The handoff stops at Phase A, with the r4 candidate and exact receiver plan identified for the separate Phase B release. [C01][C02][C12][C14]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_GPU0_INFOROM_STATUS.md | 04a3150e5c006e819050a8420f435000a59180ff31d4c0a2045a512eb55160e5
C02 | sha | T5\cl722_mtr_trial_dispatch\trial_input_plan_142_r3_20261128.json | b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc
C03 | sha | T5\cl722_mtr_trial_dispatch\completed_relay_readback_20261128.json | 6a089e786b1c22cbbbed955e3b2b50cfd248bea7fccf3b8b97c074ab65c66493
C04 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0066_10.2.15.142\stdout.txt | d6307674fcdeab1032b479e66620912d8e38e6b5899917496ee2bb4084d0b5da
C05 | output | T5\cl722_mtr_trial_dispatch\check_gpu0_inforom_r3_output.txt | regex CL722_GPU0_R3_ACCEPTANCE_PASS | exactly 1
C06 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\stdout.txt | 35c36daf9b99a76d0d2a4b6f539644ba21730affbe7c8b61fed7561bd50c3103
C07 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0067_10.2.15.142\stdout.txt | 7880e8b0ebc1416f6ea7ec6b7dbf6c67fe3da020e9e46d4d6f8e2a62e3d8866d
C08 | sha | T5\cl722_mtr_trial_dispatch\PRE_RUN_CL722_REVIEW_COPY_20261128.md | c96a8912ddac2705e0eae7f6999b4a5038a20cdc560adffafc3827a4a3b175fc
C09 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0061_10.2.15.142\stdout.txt | 96ecead05e97e89c91191c0481baf0288078606e5e0c2cb87abec2be53373f9c
C10 | output | T5\cl722_mtr_trial_dispatch\memory_envelope_20261128.json | regex "shared_tensor_bound_bytes": 8017772544 | exactly 1
C11 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_TRIAL_BINDING_GPU0_R2_20261128.md | 48dedb3f818c98874d634f07a6e3fb1f886575898b9d0045abedadb67203e080
C12 | sha | T5\cl722_mtr_trial_dispatch\trial_segment_r4.sh | efdf4bda1900909cde80ce0012d6c37f09f21223c6239ec4c49384741fcf566c
C13 | sha | T5\cl722_mtr_trial_dispatch\trial_run_r4.py | 28bde701e1a3ad18490ad27cbf9be63d72da97e0e1a26b608a26847d2d5de42d
C14 | sha | T5\cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md | b908da6515847697d358cc9d99967cbfcb6af2ea8ee68721223077a80b0547e1
C15 | sha | T5\cl722_mtr_trial_dispatch\trial_script_binding_r4_20261128.json | c641e6fd15eb14e099861b2a2d9cac97dee739f65fd787968b380dd6f62d4f89
C16 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0063_10.2.15.142\stdout.txt | regex ModuleNotFoundError: No module named 'natten' | exactly 1
C17 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0065_10.2.15.142\stdout.txt | regex def install_route_packages\(root\) | exactly 1
C18 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | e675974f21a049628a6be8eea927c9dba29f5f40436ac530cead90c16174e3ec
C19 | output | T5\cl722_mtr_trial_dispatch\CL722_PHASE_A_COMMAND_SCAN_20261128.txt | regex CL722_PHASE_A_SCAN files=15 destructive_command_candidates=0 | exactly 1
```
