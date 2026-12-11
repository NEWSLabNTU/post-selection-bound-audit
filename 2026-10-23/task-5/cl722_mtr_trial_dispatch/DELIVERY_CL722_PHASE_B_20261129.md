# CL722 Phase B delivery — MTR trial and forward throughput

Tier 2 - a wrong reading can misattribute timing or memory under shared load. The verified raw evidence and released settings permit review of each reading.
Action: none

R1 and R2 returned CUDA out-of-memory readings at 768 polylines. R3 completed the 24-step trial with the first 256 polylines, and both forward-throughput segments completed. The formal Wayformer ran on GPU 1 throughout the segment readbacks. [C07]

## 1. Release, preconditions and disposition

The r3 release and its PASS receipt matched locally. Receipt 0069 verified the byte-identical 142 copy. Receipt 0068 matched the remote entry and input-plan bindings, confirmed the formal seed and idle MIG, and ran the exact R1 sampler query once. It returned status 0, stdout `1` followed by a newline, and empty stderr. [C01][C02][C11][C12][C13]

142 writes were confined to `/tmp3/thsxw_cl722_mtr_trial_20261128`. R1–R4 used its MTR training products, and R5 used the formal Wayformer batch 0001 training cache. The runner retained the native forward and training computations, used training labels in the specified boundaries, and collected no metric values, trajectory values or checkpoints. [C01][C02][C03][C06]

Each stage below records status after the detached process exited. Before and after every listed attempt the readbacks identified `formal-s20261008-v1`, PID 1040823, `running`, on GPU 1. GPU 0 had zero compute applications and no CL722 workload process remained at the readback boundaries. The selected GPU 0 query returned the authorized exact status 14 and warning throughout. All times are local to Taipei. [C02][C07]

| Selection | Actual label | Before | After | Terminal time and status |
| --- | --- | --- | --- | --- |
| R1 | R1 | 00:26:47 / 0070 [C18] | 00:27:20 / 0073 [C19] | 2026-11-29T00:27:12,349154812+08:00 rc=1 |
| R1 | R1r5 | 00:31:13 / 0076 [C20] | 00:32:12 / 0080 [C21] | 2026-11-29T00:32:07,271123022+08:00 rc=0 |
| R2 | R2r5 | 00:32:15 / 0081 [C22] | 00:33:24 / 0085 [C23] | 2026-11-29T00:33:21,764458074+08:00 rc=0 |
| R3 | R3r5 | 00:33:27 / 0086 [C24] | 00:34:38 / 0090 [C25] | 2026-11-29T00:34:36,051338540+08:00 rc=0 |
| R4 | R4 | 00:34:40 / 0091 [C26] | 00:36:06 / 0095 [C27] | 2026-11-29T00:36:01,720019227+08:00 rc=0 |
| R5 | R5 | 00:36:09 / 0096 [C28] | 00:36:55 / 0099 [C29] | 2026-11-29T00:36:49,241414213+08:00 rc=0 |

The original R1 label was consumed by an optimizer setup error before the first batch. In Torch 2.11.0+cu128, the native scheduler constructor rejected its legacy `verbose=True` argument. Receipt 0075 reproduced the failure on CPU, then confirmed the same AdamW and LambdaLR classes, the expected six learning-rate values, and restoration of the original constructor [C15][C10]. Release section 5 revision 1 scoped the API adapter to the CL722 trial process. The revised launcher covered R1r5, R2r5 and R3r5. The original launcher covered R4 and R5. [C14][C15][C04][C05][C06][C10]

## 2. MTR training and MIG memory

The MIG total was 40,443 MiB in nvidia-smi and 42,406,903,808 B in Torch. Each run requested 24 steps with 4 warmup steps, eight workers, prefetch 2, Lightning `32-true` precision and `medium` fp32 matmul. The R3 native-step trace contained all seven required calls. [C02][C03][C07]

| Reading | Batch / polylines | Outcome | Measured steps | Allocated peak MiB | Reserved peak MiB | Sampled parent peak MiB |
| --- | --- | --- | --- | --- | --- | --- |
| R1 | 256 / 768 | oom | 0 | 39728.10 | 39902.00 | 40262 |
| R2 | 128 / 768 | oom | 15 | 37839.66 | 39342.00 | 39850 |
| R3 | 256 / 256 | complete | 20 | 37623.33 | 39550.00 | 40058 |

The original OOM messages and parent memory samples are retained in each result. The driver records the measured-step count when OOM occurs and omits incomplete timing summaries. R2 reached 15 of the 20 measured steps before OOM. [C07]

| Reading | HDF5 resident bytes before launch | Resident fraction | wait_s mean / p50 / p90 / p95 | compute_s mean / p50 / p90 / p95 |
| --- | --- | --- | --- | --- |
| R1 | 30,762,389,504 / 31,018,435,554 | 99.17% | Unavailable (OOM) | Unavailable (OOM) |
| R2 | 29,605,650,432 / 31,018,435,554 | 95.45% | Unavailable (OOM) | Unavailable (OOM) |
| R3 | 30,157,611,008 / 31,018,435,554 | 97.22% | 0.0554 / 0.0364 / 0.1303 / 0.1426 | 1.5323 / 1.5317 / 1.5407 / 1.5409 |

**Collation plus host-to-device copy, derived estimate from R4 at MTR batch 128.** The full-forward RAM loop averaged 389.82 ms/batch and the GPU-resident loop averaged 320.81 ms/batch. Their difference was 69.01 ms/batch. The GPU-resident loop reused one batch, while the RAM loop cycled the prepared records, so workload differences can enter the estimate. [C01][C07]

Fincore measured residency without dropping caches. These R1–R3 readings were obtained with a mostly resident input file and Wayformer active on the same host. R3 read the existing 768-polyline records and sliced them in the loader. Its `wait_s` describes that path. A 256-polyline HDF5 file would require a separate loading measurement. Device transfer is outside both training timing columns. [C01][C02][C07]

| Reading | Worker-shared bound B | Free /dev/shm B | Host tensor bound B | Available host B |
| --- | --- | --- | --- | --- |
| R1 | 8,017,772,544 | 267,303,714,816 | 17,037,766,656 | 502,192,017,408 |
| R2 | 4,008,886,272 | 267,262,361,600 | 8,518,883,328 | 502,390,247,424 |
| R3 | 3,085,271,040 | 267,434,004,480 | 9,022,451,712 | 502,492,413,952 |

## 3. R4 and R5 throughput

Both models used untrained weights and 384 preloaded training records, eval mode, no gradients and synchronized timing. The timed loops performed no HDF5 reads. Full native forward includes loss computation and is the primary boundary. The second boundary ends at final predictions. [C01][C03][C07]

| Segment / model | Batch | Input | Forward boundary | Warmup / timed batches | Timed samples | Elapsed s | Samples/s |
| --- | --- | --- | --- | --- | --- | --- | --- |
| R4 MTR | 1 | gpu_resident | native_forward_with_loss | 8 / 128 | 128 | 11.1753 | 11.45 |
| R4 MTR | 1 | gpu_resident | final_predictions_without_loss | 8 / 128 | 128 | 9.8025 | 13.06 |
| R4 MTR | 1 | ram_collate_transfer | native_forward_with_loss | 8 / 128 | 128 | 11.5188 | 11.11 |
| R4 MTR | 1 | ram_collate_transfer | final_predictions_without_loss | 8 / 128 | 128 | 10.2188 | 12.53 |
| R4 MTR | 128 | gpu_resident | native_forward_with_loss | 3 / 12 | 1536 | 3.8497 | 399.00 |
| R4 MTR | 128 | gpu_resident | final_predictions_without_loss | 3 / 12 | 1536 | 3.7118 | 413.82 |
| R4 MTR | 128 | ram_collate_transfer | native_forward_with_loss | 3 / 12 | 1536 | 4.6778 | 328.36 |
| R4 MTR | 128 | ram_collate_transfer | final_predictions_without_loss | 3 / 12 | 1536 | 4.5697 | 336.13 |
| R5 Wayformer | 1 | gpu_resident | native_forward_with_loss | 8 / 128 | 128 | 3.3612 | 38.08 |
| R5 Wayformer | 1 | gpu_resident | final_predictions_without_loss | 8 / 128 | 128 | 3.2142 | 39.82 |
| R5 Wayformer | 1 | ram_collate_transfer | native_forward_with_loss | 8 / 128 | 128 | 3.4961 | 36.61 |
| R5 Wayformer | 1 | ram_collate_transfer | final_predictions_without_loss | 8 / 128 | 128 | 3.2990 | 38.80 |
| R5 Wayformer | 128 | gpu_resident | native_forward_with_loss | 3 / 12 | 1536 | 0.9295 | 1652.48 |
| R5 Wayformer | 128 | gpu_resident | final_predictions_without_loss | 3 / 12 | 1536 | 0.9148 | 1679.07 |
| R5 Wayformer | 128 | ram_collate_transfer | native_forward_with_loss | 3 / 12 | 1536 | 1.5629 | 982.80 |
| R5 Wayformer | 128 | ram_collate_transfer | final_predictions_without_loss | 3 / 12 | 1536 | 1.5473 | 992.69 |

## 4. R7 formal Wayformer timing

Each before/during pair uses the same number of complete lines from the formal seed’s timing file. The driver checked file identity and paired adjacent windows by byte offset. The eval measurement windows begin after input preload. These are observed windows under concurrent load. [C01][C03][C07]

| Trial | Steps per window | Before wait s | During wait s | Before step s | During step s |
| --- | --- | --- | --- | --- | --- |
| R1 setup failure | 2 | 0.0399 / 0.0399 | 0.0095 / 0.0095 | 0.3710 / 0.3710 | 0.3585 / 0.3585 |
| R1r5 | 62 | 0.0110 / 0.0090 | 0.1468 / 0.0914 | 0.3948 / 0.3942 | 0.5558 / 0.5593 |
| R2r5 | 89 | 0.0579 / 0.0151 | 0.0733 / 0.0809 | 0.4754 / 0.3953 | 0.5162 / 0.5278 |
| R3r5 | 89 | 0.0280 / 0.0155 | 0.0954 / 0.0914 | 0.4096 / 0.3930 | 0.5366 / 0.5383 |
| R4 | 162 | 0.0592 | 0.0153 | 0.4704 | 0.4018 |
| R5 | 52 | 0.0197 | 0.0122 | 0.4069 | 0.3957 |

R1–R3 cells show mean / median. R4–R5 cells show the mean. Wait is the formal run’s `before_batch_s`. Step is its `batch_s`. [C07]

## 5. Artifact digests and readback scope

Remote result paths are relative to the CL722 task folder. The audit bundle retains all reported artifact hashes, sizes, readback times, and metadata for each SSH request. Copies below were reconstructed from the receipt, then checked against the remote SHA-256. [C07][C08]

| Label | Remote file | Bytes | SHA-256 |
| --- | --- | --- | --- |
| R1 | trial_r1/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C30] |
| R1 | trial_r1/before.json | 1015 | `e45bd4e1ad959a40ff1e5c5e04260ef0544ddcd6e3a4f10364c17ab7a99c0ad7` [C31] |
| R1 | trial_r1/r7_wayformer_timing.json | 518 | `b03fdb698f822782b37d95613f86070d9dd09dec3b6ed47df5b266299653ade6` [C32] |
| R1r5 | trial_r1r5/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C33] |
| R1r5 | trial_r1r5/before.json | 1015 | `e09ec45ff451e2c59cedad9777cf1d2a09d914df1d55bba711c671705d1fa984` [C34] |
| R1r5 | trial_r1r5/r7_wayformer_timing.json | 519 | `6c842d711d1bf4e2c599ebb6b4d2c018c5eed7f7385d4305fecbbae3a689c6af` [C35] |
| R1r5 | trial_r1r5/trial_result.json | 1586 | `829d762c9b9df318d04c167e088db9ede8196b36792b7be2515a24d3fcc81f38` [C36] |
| R2r5 | trial_r2r5/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C37] |
| R2r5 | trial_r2r5/before.json | 1014 | `2f61a76e8f4d26e11ad6d4bcbcad3f965872a77e9dafa98547dd580e72547d41` [C38] |
| R2r5 | trial_r2r5/r7_wayformer_timing.json | 520 | `8ecbabb541a1a5c726a90914cff2d2f758dc56bf349abcbd583bee6d924d29e6` [C39] |
| R2r5 | trial_r2r5/trial_result.json | 1697 | `aee82e617ffb8937c9af51d7bd8b9038a37fcc338f464a773f91fc889e94113b` [C40] |
| R3r5 | trial_r3r5/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C41] |
| R3r5 | trial_r3r5/before.json | 1014 | `33c97bd8eb8457de51925fe752ee6bd7e1943b7e4fc261f8b775593ba82fdd3e` [C42] |
| R3r5 | trial_r3r5/r7_wayformer_timing.json | 521 | `01a886b45257340fde2a52ce40f47ee51526d73aab7d5135e0da66c4820830c4` [C43] |
| R3r5 | trial_r3r5/trial_result.json | 3742 | `5c1fecf22d305196558eaf10bf57b17fc22872a0a89feb761f1db12b4673601e` [C44] |
| R4 | trial_r4/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C45] |
| R4 | trial_r4/before.json | 650 | `4f1cbe5a53999314ecd5687703fbed639f99e69e7251547f9e013feafdac776a` [C46] |
| R4 | trial_r4/r7_wayformer_timing.json | 376 | `5fef119731d78fcab4171f87317210e3740369bdb17b5629b0a8900f3378bd25` [C47] |
| R4 | trial_r4/trial_result.json | 2721 | `ed487648d75976cb1c05d374782a011c83efc561392d7566577ea6a5de51f97e` [C48] |
| R5 | trial_r5/after.json | 297 | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C49] |
| R5 | trial_r5/before.json | 650 | `4f1cbe5a53999314ecd5687703fbed639f99e69e7251547f9e013feafdac776a` [C50] |
| R5 | trial_r5/r7_wayformer_timing.json | 372 | `80a2cc9ac8e392307a1367e0402830b85579d0fa749ad8b70cc99312260c7343` [C51] |
| R5 | trial_r5/trial_result.json | 2732 | `5aff5ee65523ec7801c182e2b98f3d039f7dd38988e55376e01f685a6700be57` [C52] |

Inventory receipt 0100 lists 54 regular files totaling 70,263 B and the task directories modified since the Phase B preflight. Receipt 0101 records the special-file scan. The task retains `tmp/pymp-ylyz_weq/listener-c8pdr24s` (type `s`, 0 B). [C16][C17]

## 6. Acceptance, premises and command scan

- **Acceptance.** The Phase A r4 acceptance plan binds the live native-step, dimension, device and timing checks. The r5 CPU check adds the exact failing constructor signature, restoration, the learning-rate sequence and refusal of an unexpected `verbose` value. [C03][C05][C10][C15]
- **Premises for release and launch.** The release and its PASS gate, input plan, r5 binding and task-local digests establish the authority and settings for the submitted segments. The binding preserves the failed R1 evidence and the r4-to-r5 diff. [C01][C02][C04][C05][C06][C12][C13][C14]
- **Premises for results.** The segment receipts establish process and GPU state, resource margins, page residency, terminal outcomes and JSON content. The audit bundle provides the numbered requests and their timestamps. The original R1 result JSON and both OOM timing summaries are the absent outputs listed above. [C07][C08]
- **Tooling.** The existing pinned-host SSH wrapper and the local monitor produced the numbered records. Network access was approved through the workspace permission path used for this task, under the prior SSH-permission ruling. [C07][C09]
- **Command scan.** The local verifier checked the request, stdout and stderr digests for receipts 0068–0101 and scanned their request lines for administrative, deletion and watched-process names. Matching receipt/line entries were `[]`. Separately, review of the bound launchers identifies `timeout -k 10s 1200s` as the cap for their own detached child groups. The scanner’s scope is the numbered wrapper requests. The local generators, monitor and decoded revision diff are identified in the record and were read directly. [C01][C05][C06][C07][C08]

```claims
C01 | sha | T5\cl756_cl722_prelaunch\RELEASE_CL722_PHASE_B_20261129_r3.md | c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1
C02 | sha | T5\cl722_mtr_trial_dispatch\trial_input_plan_142_r3_20261128.json | b4d7746b16f46fa8a164b593b9c5ed7d8b87d816f68464e2f0376625a0cd9acc
C03 | sha | T5\cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_r4_20261128.md | b908da6515847697d358cc9d99967cbfcb6af2ea8ee68721223077a80b0547e1
C04 | sha | T5\cl722_mtr_trial_dispatch\TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md | a103251e91aec76c2b311ee566882cdd8b127dd799e2d9f464a4279d2a1a9b0d
C05 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_b_r4_to_r5_20261129.diff | 18a9b9bcef31cc54839c336a62ee50f0f7b5d2fd92a1150bc2503febfa5bce07
C06 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_b_binding_r5_20261129.json | 96519cd2d9ab0063ec53584a0870e124e503996a9302c8042a6040914b9da17f
C07 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\verified_records.json | ab510dcfa64f70a99452622145771cb7ab86aaff5a312b6b7c8760e45324a23f
C08 | sha | T5\cl722_mtr_trial_dispatch\collect_phase_b_records_20261129.py | 66c9445cd3155ffd1b2425a0c9e0b5d41d642ad1d3362c0b55c0e38abdc42374
C09 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP1_SSH_PERMISSION.md | d8fd4f77fbc100894cd84c3b4d80a48862d1383d04372e5485e86d04d86090ec
C10 | sha | T5\cl722_mtr_trial_dispatch\check_phase_b_lambda_lr_r5.py | 6e10c89610138cbd53e976cd7001f2a5bea8983b344c095840ab2078c00dcd7a
C11 | sha | T5\cl756_cl722_prelaunch\CLAIMS_RELEASE_CL722_PHASE_B_20261129_r3_2.txt | 42445a45f4a0a044b7022d3b89ad32035efe1a7b0d763bdbedcf66f58ac5461a
C12 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0068_10.2.15.142\stdout.txt | regex ^R1_SAMPLER \{.*"status": 0 | exactly 1
C13 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0069_10.2.15.142\stdout.txt | regex ^RELEASE_READBACK  | exactly 1
C14 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0073_10.2.15.142\stdout.txt | regex ^TypeError: LambdaLR\.__init__\(\) got an unexpected keyword argument | exactly 1
C15 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0075_10.2.15.142\stdout.txt | regex ^CL722_R5_CPU_COMPATIBILITY_PASS$ | exactly 1
C16 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0100_10.2.15.142\stdout.txt | regex ^PHASE_B_REGULAR_FILES_MTIME_SINCE_PREFLIGHT  | exactly 1
C17 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0101_10.2.15.142\stdout.txt | regex ^PHASE_B_SPECIAL_NODES_MTIME_SINCE_PREFLIGHT  | exactly 1
C18 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0070_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R1 pre$ | exactly 1
C19 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0073_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R1 post$ | exactly 1
C20 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0076_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R1r5 pre$ | exactly 1
C21 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0080_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R1r5 post$ | exactly 1
C22 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0081_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R2r5 pre$ | exactly 1
C23 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0085_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R2r5 post$ | exactly 1
C24 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0086_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R3r5 pre$ | exactly 1
C25 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0090_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R3r5 post$ | exactly 1
C26 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0091_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R4 pre$ | exactly 1
C27 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0095_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R4 post$ | exactly 1
C28 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0096_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R5 pre$ | exactly 1
C29 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0099_10.2.15.142\stdout.txt | regex ^CL722_PHASE_B_READBACK_PASS R5 post$ | exactly 1
C30 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C31 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1\before.json | e45bd4e1ad959a40ff1e5c5e04260ef0544ddcd6e3a4f10364c17ab7a99c0ad7
C32 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1\r7_wayformer_timing.json | b03fdb698f822782b37d95613f86070d9dd09dec3b6ed47df5b266299653ade6
C33 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1r5\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C34 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1r5\before.json | e09ec45ff451e2c59cedad9777cf1d2a09d914df1d55bba711c671705d1fa984
C35 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1r5\r7_wayformer_timing.json | 6c842d711d1bf4e2c599ebb6b4d2c018c5eed7f7385d4305fecbbae3a689c6af
C36 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1r5\trial_result.json | 829d762c9b9df318d04c167e088db9ede8196b36792b7be2515a24d3fcc81f38
C37 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C38 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\before.json | 2f61a76e8f4d26e11ad6d4bcbcad3f965872a77e9dafa98547dd580e72547d41
C39 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\r7_wayformer_timing.json | 8ecbabb541a1a5c726a90914cff2d2f758dc56bf349abcbd583bee6d924d29e6
C40 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\trial_result.json | aee82e617ffb8937c9af51d7bd8b9038a37fcc338f464a773f91fc889e94113b
C41 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C42 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\before.json | 33c97bd8eb8457de51925fe752ee6bd7e1943b7e4fc261f8b775593ba82fdd3e
C43 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\r7_wayformer_timing.json | 01a886b45257340fde2a52ce40f47ee51526d73aab7d5135e0da66c4820830c4
C44 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\trial_result.json | 5c1fecf22d305196558eaf10bf57b17fc22872a0a89feb761f1db12b4673601e
C45 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C46 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\before.json | 4f1cbe5a53999314ecd5687703fbed639f99e69e7251547f9e013feafdac776a
C47 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\r7_wayformer_timing.json | 5fef119731d78fcab4171f87317210e3740369bdb17b5629b0a8900f3378bd25
C48 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\trial_result.json | ed487648d75976cb1c05d374782a011c83efc561392d7566577ea6a5de51f97e
C49 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r5\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C50 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r5\before.json | 4f1cbe5a53999314ecd5687703fbed639f99e69e7251547f9e013feafdac776a
C51 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r5\r7_wayformer_timing.json | 80a2cc9ac8e392307a1367e0402830b85579d0fa749ad8b70cc99312260c7343
C52 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r5\trial_result.json | 5aff5ee65523ec7801c182e2b98f3d039f7dd38988e55376e01f685a6700be57
```
