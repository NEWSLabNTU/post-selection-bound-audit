# CL722 supplement 03 schedule measurements

Tier 1 - wrong rates or counts can distort the schedule and both open MTR rulings. The original inputs, receipts and scripts allow the measurements to be reproduced.
Action: none

The supplied dispatch matched its SHA-256 and adjoining PASS receipt. This delivery covers disk space and formal I/O paths, numeric tensor and sample counts, and registered noise-control forwards. [C01]

## 1. 142 mounts and direct I/O

The mount inventory has 94 rows and retains the source, mount point, filesystem type, major/minor number, size, user-available bytes and block device rotation flag. A blank size or flag means the host did not provide a value or the mount has no matching block device. Receipt 0161 captured these tables before its later formal-config parsing error. [C02]

| Filesystem | Block device | Capacity B | Available B | Rotational | Observed formal use |
| --- | --- | --- | --- | --- | --- |
| /tmp3 | /dev/sdc | 5,952,694,763,520 | 3,475,600,322,560 | Yes | 20 training roots, output and timing |
| /home | /dev/sda1 | 19,919,927,513,088 | 10,131,574,784 | Yes | Working directory, deployed source and environment |
| / | /dev/mapper/ubuntu--vg-ubuntu--lv | 1,885,859,434,496 | 51,194,519,552 | No | System filesystem |

The sole eligible mounted filesystem at the decimal 1.5 TB threshold was `/tmp3`. Formal seed `formal-s20261008-v1` was live as PID 1040823 on GPU 1 at both readbacks. Receipt 0161 observed two write descriptors on `/tmp3` and device descriptors on `/dev`. The corrected configuration readback 0162 identified all 20 training roots plus the run output and timing record on `/tmp3`. [C02][C05]

The source ruling accepts the partial delivery and permits the bound `0.h5` as an opaque direct-I/O input. The read-only descriptors used `O_DIRECT`, and the anonymous buffer contents were discarded without HDF5 parsing. The modes assigned one span of up to 16 GiB or eight disjoint spans of up to 2 GiB each. MB/s uses decimal megabytes. Both measured under the observed concurrent Wayformer load. [C26][C27][C28][C29][C30]

| Mode | Receipt | Bytes read | Elapsed s | Aggregate MB/s |
| --- | --- | --- | --- | --- |
| 1 sequential | 0164 [C33] | 10,884,218,880 | 55.010 | 197.86 |
| 8 concurrent | 0165 [C34] | 9,126,805,504 | 55.183 | 165.39 |

The runner left a 60-second gap after the first wrapper returned. The preceding window admitted complete rows at or beyond the previous end offset. The floors were the saved Phase C closeout and the first direct-I/O closeout, respectively. Both measurements kept the same formal seed identity, PID, running state, GPU card and timing file identity. Each numbered stdout also contains the reader offsets, the assigned and completed bytes, and the GPU 1 compute PID checks. [C31][C32]

| Mode | Previous-end / first-baseline offset | Offset check | Before / during step counts | Before → during wait mean / median s | Before → during step mean / median s |
| --- | --- | --- | --- | --- | --- |
| 1 sequential | 21253851 / 32285535 | pass [C33] | 97 / 97 | 0.0094 / 0.0092 → 0.0727 / 0.0698 | 0.3977 / 0.3965 → 0.4904 / 0.4883 |
| 8 concurrent | 32312028 / 32329037 | pass [C34] | 28 / 28 | 0.0106 / 0.0103 → 0.5260 / 0.5063 | 0.3908 / 0.3960 → 1.4521 / 1.4715 |

## 2. Tensor bytes and training sample counts

The deployed layout has 21 history frames, 60 future frames, 32 object slots including the target, and 20 points per map polyline. History and future are the existing WOMD training settings and the bound MTR/nuPlan read settings. No separate signed WOMD MTR build config was located among the bound files. The two active map candidates use the same history, horizon, slots and points, with 768 or 256 polylines. [C13][C12][C14]

Agent history channels are 6 state, 5 type/role, 22 time, 2 heading, 2 velocity and 2 acceleration. Fixed-width float32, int64/float64 and bool contribute 4, 8 and 1 bytes per numeric element. The output retains all per-field dimensions and byte contributions via the script and 243 field-shape receipt. Receipt 0163 verifies the deployed dataset source and records the numbered shape and selection code. The numeric-only reference excludes string identifiers and `center_objects_type`, a categorical field present in the HDF5 metadata. First applying the formula to nuPlan reproduces 1,957,464 B and 753,240 B at 768 and 256 polylines. [C03][C15][C16][C07]

| Map cap | Numeric B/sample | WOMD at 486,484 rows B | nuPlan batch 0001 B | nuPlan historical full-count projection B |
| --- | --- | --- | --- | --- |
| 768 | 1,957,464 | 952,274,916,576 | 30,873,122,208 | 1,381,640,730,048 |
| 256 | 753,240 | 366,439,208,160 | 11,880,101,280 | 531,660,895,680 |

**WOMD.** The live identity manifest had 486,484 rows and the SHA-256 bound in the 100-shard CL211 report. The CL211 and MTR pilot build receipts bind identical `base_dataset.py` bytes. The registered `only_train_on_ego=False` path on converted training scenes without `tracks_to_predict` uses the shared `trajectory_filter` followed by the vehicle and current-validity filter. This runs before the object cap and map tensor construction. CL211 recorded 69 preprocessing skips, including map and difficulty errors. The 486,484 figure is the verified existing-cache count for the shared selection rule and a size basis. A separate count of rows emitted by a new MTR build remains open because map/preprocessing success can differ. [C03][C06][C11][C12]

**nuPlan.** MTR batch 0001 has 15,772 records in the bound manifest and build receipt. Its keys are identical to Wayformer batch 0001 in the paired check. The independently built 20-root Wayformer/AutoBot key count was 705,832, six above the 705,826 registered pre-build targets. The last table column uses this observed comparator as a planning projection. The MTR pipeline has a verified build for batch 0001. The existing 768-polyline MTR HDF5 for that batch is 31,018,435,554 B. The numeric tensor totals are uncompressed tensor sums, and exclude serialization overhead. [C03][C08][C09][C10]

## 3. Registered noise-control forwards per seed

For each window with object count N, L = max(N−K,0). The N1/N1b group uses K·L actions. The full N2 ledger uses 1 + min(N,K) + K·L, with one ceiling division by batch size per window. Wayformer uses one action per model call under the owner ruling. MTR and Wayformer have the same action counts by construction. The B=128 column gives the MTR batch alternative while its batching ruling remains open. [C01][C04][C25]

| Arm | Amplitude m | Windows with forwards | Sample forwards / B=1 calls | B=128 calls |
| --- | --- | --- | --- | --- |
| N1 | 0.1 | 1,915 | 2,484,681 | 20,353 |
| N1 | 0.3 | 1,915 | 2,484,681 | 20,353 |
| N1 | 1.0 | 1,915 | 2,484,681 | 20,353 |
| N1 | 3.0 | 1,915 | 2,484,681 | 20,353 |
| N1b | 0.1 | 1,915 | 2,484,681 | 20,353 |
| N1b | 0.3 | 1,915 | 2,484,681 | 20,353 |
| N1b | 1.0 | 1,915 | 2,484,681 | 20,353 |
| N1b | 3.0 | 1,915 | 2,484,681 | 20,353 |
| N2 | 0.01 | 2,915 | 2,563,170 | 21,815 |
| N2 | 0.1 | 2,915 | 2,563,170 | 21,815 |
| R_N1_N1b_shared | 0 | 1,915 | 2,484,681 | 20,353 |
| V_N2 | 0 | 2,915 | 2,563,170 | 21,815 |
| P_zero_input_check | n/a | 0 | 0 | 0 |
| U32_and_prefix_reuse | n/a | 0 | 0 | 0 |
| C_target_ledger_reuse | n/a | 0 | 0 | 0 |
| Total | per seed | — | 30,051,639 | 248,622 |

The R zero-amplitude pass is shared by N1 and N1b. P compares inputs and K uses a stub. The fixed U32 control reuses the baseline and the perturbation prefixes. Scheme C looks up the same keys in the two existing perturbed target ledgers. These add zero model forwards. The AutoBot K=14 check reproduced R at 2,455 windows, 14,066 batches and 1,647,996 rows, and N2 V at 2,915 windows, 14,828 batches and 1,688,922 actions. The same check reproduced the recorded positive N1, N1b and N2 counts. [C04]

No WOMD noise arm is registered in the checked scope. The search covered `WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` and Addenda 01–03, the Wayformer plan §2.4 and source register NC through NC3, and the MTR design r9. The positive and zero-amplitude controls in these sources are assigned to nuPlan development. [C04][C14]

## 4. Premises and records

- Configuration, scope and numerical authority are bound above. The raw stdout, stderr, request digest and exit status are in the numbered wrapper folders for 142 receipts 0161–0163 and 241 receipts 0150–0151. [C01][C02][C05][C06][C07]
- The first 142 request captured the filesystem and block-device tables, then stopped at a `train_roots` key error. Receipt 0162 used the accepted `formal_fields()` reader for the wrapped config and preserved the existing mount evidence. The first tensor calculation was 8 B high because it included a categorical scalar. The next calculation applied the explicit 3103 exclusion. Both outputs and the tensor diff remain under `records/supp03_20261129`. [C17][C18][C19][C20][C21][C22][C23][C24][C16][C03]
- The authoring and local execution scope comprised these label-free counting and readback scripts, the released CL684 counter, and the active commit checker. The network calls were read-only and used the existing host-key-pinned tools. The verifier compared their request, stdout and stderr digests. Its scoped administrative-command scan matched `[]`. [C17][C18][C19][C20][C21][C22][C23][C24][C25]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_03_SCHEDULE_MEASUREMENTS_r2.md | e89a043644f163fc82be3afd90ce9b929cd721f6356adc3ffedfb72c79715a10
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\142_mount_inventory.tsv | 94e5ac32c435e4e37eec954cf2f1aeebe8f395580e30bd46995720302106abf8
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\tensor_estimate_r2.txt | 6dc05bba058382e7a6a881e23c2575e929ad33a42b0291243671b388c7c67cec
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\noise_counts.txt | 118135a33d14b5d0d165b9d5b8e85697555f3a8cff460781fd85df9bf827e99d
C05 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0162_10.2.15.142\stdout.txt | regex ^CL722_FORMAL_CONFIG_TRAIN_ROOTS  | exactly 1
C06 | output | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0151_10.4.42.241\stdout.txt | regex ^CL722_WOMD_IDENTITY_MANIFEST  | exactly 1
C07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0163_10.2.15.142\stdout.txt | regex ^src/unitraj/datasets/base_dataset\.py: OK$ | exactly 1
C08 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0162_10.2.15.142\stdout.txt | regex ^CL722_MTR_BATCH_0001_MANIFEST  | exactly 1
C09 | output | T5\cl680_cl678_mtr_pilot_build_exec\fetched_r2\a\checks_r2\p1_stdout.txt | regex ^P1_COUNTS  | exactly 1
C10 | sha | T5\cl447_wayformer_train_h5_build\REPORT_CL447_FINAL20_20261123_1255.md | 5ae10875b679445f4ae121f6fc066dce23a3447b4c3cce5ea73c4e72c00c939f
C11 | sha | T5\cl211_womd_train_repilot\REPORT_CL211.md | 61e3335ce009fc6a9a02007304d628ab421a2396ae4a339fb3a3493ae921d83c
C12 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C13 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_read_config.json | c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b
C14 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C15 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3103_10.4.42.243\stdout.txt | regex ^MAX_TENSOR_BYTES_PER_RECORD  | exactly 1
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3103_10.4.42.243\request.txt | aa6a606fe2c491d55264ee0803e31d967c12488e105dcaca4be22670b49488f9
C17 | sha | T5\cl722_mtr_trial_dispatch\supp03_142_mounts_20261129.sh | 716588e77389450ff50c7b670ff9f3069059f7c1c9b0aa30c3433d4ee9793a10
C18 | sha | T5\cl722_mtr_trial_dispatch\supp03_142_metadata_r2_20261129.sh | be22ada30225e769c0721f5196558b130d54a51ab03a72b7e215c4410a164df3
C19 | sha | T5\cl722_mtr_trial_dispatch\supp03_142_dataset_source_20261129.sh | 80656520266b711cf48a06770864f245a7fd2afec5ca3cd4915576fa1b03ef89
C20 | sha | T5\cl722_mtr_trial_dispatch\supp03_241_metadata_20261129.sh | c9d02444242f031c5eb730399d3b1bf368e1f0cb63e4304eb3cf5dcc35e7b3d6
C21 | sha | T5\cl722_mtr_trial_dispatch\supp03_241_cached_sample_count_20261129.sh | 637c7630a3f690fae8671180228a0aff0ee74e9c346c1dba5c9060a4615c6160
C22 | sha | T5\cl722_mtr_trial_dispatch\supp03_mount_inventory_20261129.py | 02e6cb605710404507d3263f37aef39def5ef925b8c64399010c9ac231a57bae
C23 | sha | T5\cl722_mtr_trial_dispatch\supp03_tensor_estimate_r2_20261129.py | 3e53ff3706706e8199094b71b8da25514964466b421798eaf1895f56cdded045
C24 | sha | T5\cl722_mtr_trial_dispatch\supp03_noise_counts_20261129.py | e1a0c72e3da9bb2d4096270032a63c23261ce323b32200650cc038cb0460daf0
C25 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\cl684_readback.txt | 6d932d281a45dbd40f6732441d03621d8a845edb5e2853d6fc2dbe437830388c
C26 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_SUPP03_COLD_READ_SOURCE.md | 3468cead868537d738d4c36a1e21770fb77b8ed3908fe62888df2e1d32565573
C27 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_PARTIAL_20261129.md | 8b21182185853e1c3594280f4dbd3a89f187f6e59b3ad9a3c0c0575044456b58
C28 | sha | T5\cl722_mtr_trial_dispatch\supp03_disk_direct_20261129.py | f336ca37fb29c9a5fc181a4f82e9614c6b09884a3d01f80317b75b0cc82ddcff
C29 | sha | T5\cl722_mtr_trial_dispatch\run_supp03_disk_20261129.py | 42113d7946270cc57e713b6919b57f034d5db05cf3d8a6f926034f7db0a47a18
C30 | output | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\cold_read_local_check.txt | regex ^CL722_COLD_READ_PREFLIGHT_PASS  | exactly 1
C31 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\cold_read_receipts.json | 92b1eb5e4a9d34e56f3ef6776cc41a016dbdf63245aa8dac4c8939bf58ec9596
C32 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w8\r7_wayformer_timing.json | fa63a21e2d35d7c14a30eb6058ca6e66dadb8bb19af744e8f9a785e52ee663d2
C33 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0164_10.2.15.142\stdout.txt | regex ^CL722_DIRECT_DISK  | exactly 1
C34 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0165_10.2.15.142\stdout.txt | regex ^CL722_DIRECT_DISK  | exactly 1
```
