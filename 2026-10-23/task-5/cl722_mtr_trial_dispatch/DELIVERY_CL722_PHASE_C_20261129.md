# CL722 Phase C delivery

Tier 2 - incorrect step, memory or timing evidence can distort the map and evaluation decisions. The released configuration and raw receipts permit rechecking all reported readings.
Action: none

Phase C ran the full-pass and concurrency segments under Supplement 02 and the subsequent Step 0 ruling. The addendum and diff bind the task-local revision. All recorded pre/post reads found the formal Wayformer at PID 1040823 on GPU 1 and the GPU 0 MIG idle. [C01][C02][C03][C04][C05][C08]

## 1. Launch and terminal readbacks

Each readback is retained in the pinned SSH wrapper log. The monitor ledger includes complete pre/post process, device and resource readbacks, the wall time required and observed before each next launch, and all output digests. Phase C used the closing R5 snapshot from Phase B as its initial R7 floor. The live timing file reproduced the bound R5 statistics at that offset. [C08]

| Label | Before / launch / after receipt | Terminal Taipei time and status | Classification | Required / observed cooldown s |
| --- | --- | --- | --- | --- |
| C1 | 0103 / 0104 / 0110 | 2026-11-29T01:04:26,646218149+08:00 rc=0 [C11] | complete | Initial Phase C segment |
| C2 | 0113 / 0114 / 0118 | 2026-11-29T01:09:12,057654317+08:00 rc=0 [C12] | complete | 168.14 / 173.88 |
| C3 | 0120 / 0121 / 0127 | 2026-11-29T01:14:19,774670581+08:00 rc=0 [C13] | complete | 112.01 / 117.50 |
| C4m1 | 0129 / 0130 / 0132 | 2026-11-29T01:18:11,789872737+08:00 rc=0 [C14] | complete | 190.73 / 193.78 |
| C4m4 | 0134 / 0135 / 0137 | 2026-11-29T01:19:31,665632773+08:00 rc=0 [C15] | complete | 38.62 / 42.05 |
| C4m8 | 0139 / 0140 / 0143 | 2026-11-29T01:20:54,423437138+08:00 rc=0 [C16] | complete | 38.25 / 41.84 |
| C4w1 | 0145 / 0146 / 0149 | 2026-11-29T01:22:17,918019334+08:00 rc=0 [C17] | complete | 41.32 / 44.56 |
| C4w4 | 0151 / 0152 / 0154 | 2026-11-29T01:23:36,428135373+08:00 rc=0 [C18] | complete | 39.33 / 42.50 |
| C4w8 | 0156 / 0157 / 0159 | 2026-11-29T01:24:53,889989413+08:00 rc=0 [C19] | complete | 36.41 / 39.75 |

## 2. C1–C3 full-pass MTR training

All segments used file order, drop-last, eight workers, prefetch two, four warmup steps, `32-true` precision and the requested `expandable_segments:True` allocator setting. Peak step indices are zero-based. Allocation and reservation are divided by 2²⁰ and compared with the Torch capacity of 40,442 MiB. The observed step is the first batch boundary at which the cumulative maximum increased to that value. [C06][C07][C08]

| Label | Batch / polylines | Complete / requested steps | Timed rows | Dropped tail | OOM index | Allocated MiB @ step | Reserved MiB @ step | GPU 0 sampled MiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | 128 / 768 | 123 / 123 | 119 | 28 | None | 37,874.53 @ 46 | 39,518.00 @ 46 | 40026 |
| C2 | 256 / 256 | 61 / 61 | 57 | 156 | None | 37,633.81 @ 24 | 38,662.00 @ 25 | 39170 |
| C3 | 64 / 768 | 246 / 246 | 242 | 28 | None | 19,492.91 @ 164 | 20,358.00 @ 34 | 20866 |

The result JSONs retain all recorded timing rows, the first native-step trace, the sampled GPU series and the original OOM messages where applicable. [C08]

| Label | HDF5 resident bytes / total before launch | wait_s mean / p50 / p90 / p95 | compute_s mean / p50 / p90 / p95 | Shared bound / free B | Host bound / available B |
| --- | --- | --- | --- | --- | --- |
| C1 | 30,473,248,768 / 31,018,435,554 (98.24%) | 0.0706 / 0.0470 / 0.0778 / 0.1239 | 1.1545 / 1.1581 / 1.1863 / 1.1972 | 4,008,886,272 / 267,262,361,600 | 8,518,883,328 / 503,650,091,008 |
| C2 | 31,014,133,760 / 31,018,435,554 (99.99%) | 0.0396 / 0.0307 / 0.0800 / 0.1028 | 1.5346 / 1.5346 / 1.5422 / 1.5427 | 3,085,271,040 / 267,317,764,096 | 9,022,451,712 / 503,156,105,216 |
| C3 | 31,014,133,760 / 31,018,435,554 (99.99%) | 0.0300 / 0.0296 / 0.0320 / 0.0348 | 0.6766 / 0.6758 / 0.6965 / 0.7012 | 2,004,443,136 / 267,262,361,600 | 4,259,441,664 / 502,806,818,816 |

C2 reads the 768-polyline file and slices to the first 256, so its wait describes that loader path. Training compute begins after device transfer. The earlier Phase B R4 derivation of 69.01 ms per batch describes the measured difference between MTR full-forward loops at batch 128 and provides a separate collation plus copy estimate. [C08]

## 3. C4 concurrent batch-one throughput

Each worker ran full native forward in eval mode, without gradients, on untrained weights. The workers preloaded disjoint shares of 384 records and cycled through their own RAM records. Rates count samples wholly inside the observed overlap of all timed loops. Hours per seed are estimates using 2,563,170 nuPlan development and 3,150,786 WOMD forwards, excluding noise-control forwards. [C08][C10]

| Model | N | Outcome | Overlap s | Samples | Samples/s | nuPlan h/seed | WOMD h/seed | GPU 0 sampled MiB | Per-worker allocated peaks MiB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MTR | 1 | complete | 23.9999 | 258 | 10.75 | 66.23 | 81.42 | 844 | 0=299.0 |
| MTR | 4 | complete | 23.9999 | 517 | 21.54 | 33.05 | 40.63 | 3364 | 0=299.0, 1=299.0, 2=299.0, 3=299.0 |
| MTR | 8 | complete | 23.9999 | 622 | 25.92 | 27.47 | 33.77 | 6726 | 0=299.0, 1=299.0, 2=299.0, 3=299.0, 4=299.0, 5=299.0, 6=299.0, 7=299.0 |
| Wayformer | 1 | complete | 23.9999 | 876 | 36.50 | 19.51 | 23.98 | 678 | 0=203.1 |
| Wayformer | 4 | complete | 23.9999 | 2305 | 96.04 | 7.41 | 9.11 | 2700 | 0=203.1, 1=203.1, 2=203.1, 3=203.1 |
| Wayformer | 8 | complete | 23.9999 | 3086 | 128.58 | 5.54 | 6.81 | 5398 | 0=203.1, 1=203.1, 2=203.1, 3=203.1, 4=203.1, 5=203.1, 6=203.1, 7=203.1 |

## 4. R7 clean Wayformer timing windows

Each preceding window uses complete rows beginning at or beyond the prior segment’s end, up to the current during count. Training summaries show mean and median. Eval summaries show means and bracket the timed loops, with the recorded startup interval for a startup failure. [C08]

| Label | Prior end offset | First preceding row offset | Check | Preceding / during counts | Preceding wait s | During wait s | Preceding step s | During step s |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | 20338759 | 20770725 | pass | 260 / 260 | 0.0831 / 0.0859 | 0.0681 / 0.0420 | 0.5086 / 0.5177 | 0.5442 / 0.4644 |
| C2 | 20841556 | 20871844 | pass | 245 / 245 | 0.0108 / 0.0089 | 0.0162 / 0.0130 | 0.3833 / 0.3778 | 0.4025 / 0.4024 |
| C3 | 20939008 | 20939008 | pass | 303 / 453 | 0.0177 / 0.0154 | 0.0101 / 0.0087 | 0.3994 / 0.3993 | 0.3910 / 0.3934 |
| C4m1 | 21042637 | 21102141 | pass | 61 / 61 | 0.0087 | 0.0087 | 0.3930 | 0.3903 |
| C4m4 | 21118733 | 21129078 | pass | 60 / 60 | 0.0094 | 0.0113 | 0.3982 | 0.3996 |
| C4m8 | 21145413 | 21156448 | pass | 60 / 60 | 0.0087 | 0.0093 | 0.3999 | 0.4004 |
| C4w1 | 21172796 | 21184921 | pass | 60 / 60 | 0.0118 | 0.0092 | 0.3955 | 0.3959 |
| C4w4 | 21201257 | 21210918 | pass | 61 / 61 | 0.0089 | 0.0093 | 0.4003 | 0.3913 |
| C4w8 | 21227529 | 21237119 | pass | 61 / 61 | 0.0101 | 0.0108 | 0.3878 | 0.3898 |

## 5. Result digests, acceptance and closeout

Local copies below match the remote SHA-256 and size in the post readbacks. Worker logs and detailed per-forward event streams on 142 are listed with their digests in the ledger. [C08]

| Label | Result JSON | SHA-256 |
| --- | --- | --- |
| C1 | trial_c1/before.json | `ef9819bc787f37c5694a3c7f864225abf54116ebcd0603fb19028d49b76f4f69` [C20] |
| C1 | trial_c1/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C21] |
| C1 | trial_c1/trial_result.json | `fa22d794517255fe95ceceecbe4f744599a273cb654450663f068c698ec201c4` [C22] |
| C1 | trial_c1/r7_wayformer_timing.json | `9c78eef780c74f68dd62730b2fc76121bdabfc521d28327dc25fc6a0945cc150` [C23] |
| C2 | trial_c2/before.json | `0ab5a18e2bc66adb9d702c32bc99757ff3d98cc3e5590d81a830f8b47f32c52d` [C24] |
| C2 | trial_c2/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C25] |
| C2 | trial_c2/trial_result.json | `6ba7917adff5e67883895ce2c66b5daa49a8d2839de594594c05789a3391f57c` [C26] |
| C2 | trial_c2/r7_wayformer_timing.json | `bbb0a3405f7e3f57e23f2d827d49056650a4887d42742ace04bc472e76274312` [C27] |
| C3 | trial_c3/before.json | `a5a3a44792e5913c7e02ef9f9fd069b41ffb613918efb3ef0de851d220a4c1c9` [C28] |
| C3 | trial_c3/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C29] |
| C3 | trial_c3/trial_result.json | `083eb6c0704771f1b439857b71055cba8b9c86ddbca0a154f40327caaf7f7c7c` [C30] |
| C3 | trial_c3/r7_wayformer_timing.json | `649663062b494bd3cee913cac42099f145d2b35c126a8c45fb18e11e27c456f9` [C31] |
| C4m1 | trial_c4m1/before.json | `8fd072f8519696fd679b1dd8610a93681fcc724ecee784cadd46c78655230365` [C32] |
| C4m1 | trial_c4m1/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C33] |
| C4m1 | trial_c4m1/trial_result.json | `a46844c1d24929e3ad1a585ceafed18baa693add7ed39adfc1fb03d78f11ccc3` [C34] |
| C4m1 | trial_c4m1/r7_wayformer_timing.json | `7c5a90e0490116d0a7296599cfab98bfa2e7a4ed1a92f157798a8788433a1a60` [C35] |
| C4m4 | trial_c4m4/before.json | `a017fee14b870ec69eee8fc1e869c7d14483f448061a529260f5940d4858b42e` [C36] |
| C4m4 | trial_c4m4/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C37] |
| C4m4 | trial_c4m4/trial_result.json | `b45a6405b92d766f7b48402fa59797768a69cf56b2c691d1967496bf29d22db4` [C38] |
| C4m4 | trial_c4m4/r7_wayformer_timing.json | `4ed45cb2206e6f08518f067de79bc2dd7966b8002d758f8392d5d2027271963b` [C39] |
| C4m8 | trial_c4m8/before.json | `837c9e27c4e1093296d2732b4dfc478bd5c651b19551f90caa58a030147ad741` [C40] |
| C4m8 | trial_c4m8/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C41] |
| C4m8 | trial_c4m8/trial_result.json | `0506976640efdf1b1e22278e110c1d2acfe60d46f9f46a3ada2d80983c725f54` [C42] |
| C4m8 | trial_c4m8/r7_wayformer_timing.json | `34e1d5cc1d25bab2f89e3fb442c6aff5bfb1312580c3d2a445abe220dded5163` [C43] |
| C4w1 | trial_c4w1/before.json | `2c7fd2cab4dcc632e432075313ed8769d0b34baf3f70cf9fc26f0432c5fe5908` [C44] |
| C4w1 | trial_c4w1/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C45] |
| C4w1 | trial_c4w1/trial_result.json | `7636f005041955234c120f696325a34b66b34a3f969805cb94e3484f5e0685a3` [C46] |
| C4w1 | trial_c4w1/r7_wayformer_timing.json | `c4d12f4481cc65083cf46ef0067e685b37706fa7b6bb2c9066071083ebe0d85d` [C47] |
| C4w4 | trial_c4w4/before.json | `4a05835a63b2451a6268b18314ab6cdfb5c6f042752aac3fdc6d1289445df96e` [C48] |
| C4w4 | trial_c4w4/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C49] |
| C4w4 | trial_c4w4/trial_result.json | `72392f8e61e9ba86922499110171a5f868f80b65ff40880a4a290c3cf04fe735` [C50] |
| C4w4 | trial_c4w4/r7_wayformer_timing.json | `e92ea9c4be0c8dd24363440afc5f6576933e8802ac933c36a6c024d19df2c02f` [C51] |
| C4w8 | trial_c4w8/before.json | `f046e1e606911cb2c85db7aa61c636f5516e9e724e74f511d46b295f15e9f3ae` [C52] |
| C4w8 | trial_c4w8/after.json | `dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872` [C53] |
| C4w8 | trial_c4w8/trial_result.json | `db451a7fc6ab4a125dda44de7e43b3e221c92cba7de630b180751b4d734f0da3` [C54] |
| C4w8 | trial_c4w8/r7_wayformer_timing.json | `fa63a21e2d35d7c14a30eb6058ca6e66dadb8bb19af744e8f9a785e52ee663d2` [C55] |

The read-only inventory is receipt 0160. It records 183 modified or new regular files totaling 677,616 B and 0 non-regular file nodes under the task root since staging. The allocator diagnostic scan is in the same receipt. [C09]

The acceptance record binds the local boundary fixtures and the production guards. Live first steps with completed training validated the native seven-call trace. The numbered requests and raw wrapper streams were checked against the tool metadata for receipts 0102–0160. The scoped request scan has administrative or watched-process keyword hits `[]`. The runner and staged diff separately preserve the launcher’s own bounded child groups. [C01][C02][C03][C04][C05][C06][C07][C08]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md | 461bfe24a05f2922d3ca9024bce4e2c9f11b392efeaf704346d76e05ce1a515e
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_PHASE_C_STEP0_UNITS_AND_R7_BASELINE.md | a07afcb123af0958b7f03e56fe12f7c815d9ec76e2645e2ddaa0de7c4bc5be94
C03 | sha | T5\cl722_mtr_trial_dispatch\TRIAL_PHASE_C_RELEASE_ADDENDUM_20261129.md | 6c410ab76027af37349c2c47774d823b07cf729baac1226ba0a629cc4aeb63f4
C04 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_c_diff_20261129.diff | 2ba9a7ef6ec1854ee6fe534113ca01535146849def69a870b25c6a43f3b96eae
C05 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_c_binding_20261129.json | f63999093a51621c491b49953663b3bfefb1f54a29088fd3bbc4e1a412eae797
C06 | sha | T5\cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_C_20261129.md | 94b0c49294d143ed793716f868c05c9b961f9f3908b754bd9d6cfffa65f11cb6
C07 | output | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\candidate_check.txt | regex ^CL722_PHASE_C_LOCAL_CHECK_PASS$ | exactly 1
C08 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\monitor.jsonl | 4a6fa43ef99ece24fefb081725b3ea246b339f9bb8a15ec30cbfdbd94c7b59c7
C09 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0160_10.2.15.142\stdout.txt | regex ^PHASE_C_INVENTORY  | exactly 1
C10 | sha | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | c6e21e25f0f2415df473d7bdf199a8002dbf72167bb139cce1906b43c32c8647
C11 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0110_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C1  | exactly 1
C12 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0118_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C2  | exactly 1
C13 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0127_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C3  | exactly 1
C14 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0132_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4m1  | exactly 1
C15 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0137_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4m4  | exactly 1
C16 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0143_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4m8  | exactly 1
C17 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0149_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4w1  | exactly 1
C18 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0154_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4w4  | exactly 1
C19 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0159_10.2.15.142\stdout.txt | regex ^PHASE_C_TERMINAL C4w8  | exactly 1
C20 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c1\before.json | ef9819bc787f37c5694a3c7f864225abf54116ebcd0603fb19028d49b76f4f69
C21 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c1\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C22 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c1\trial_result.json | fa22d794517255fe95ceceecbe4f744599a273cb654450663f068c698ec201c4
C23 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c1\r7_wayformer_timing.json | 9c78eef780c74f68dd62730b2fc76121bdabfc521d28327dc25fc6a0945cc150
C24 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c2\before.json | 0ab5a18e2bc66adb9d702c32bc99757ff3d98cc3e5590d81a830f8b47f32c52d
C25 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c2\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C26 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c2\trial_result.json | 6ba7917adff5e67883895ce2c66b5daa49a8d2839de594594c05789a3391f57c
C27 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c2\r7_wayformer_timing.json | bbb0a3405f7e3f57e23f2d827d49056650a4887d42742ace04bc472e76274312
C28 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c3\before.json | a5a3a44792e5913c7e02ef9f9fd069b41ffb613918efb3ef0de851d220a4c1c9
C29 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c3\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C30 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c3\trial_result.json | 083eb6c0704771f1b439857b71055cba8b9c86ddbca0a154f40327caaf7f7c7c
C31 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c3\r7_wayformer_timing.json | 649663062b494bd3cee913cac42099f145d2b35c126a8c45fb18e11e27c456f9
C32 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m1\before.json | 8fd072f8519696fd679b1dd8610a93681fcc724ecee784cadd46c78655230365
C33 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m1\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C34 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m1\trial_result.json | a46844c1d24929e3ad1a585ceafed18baa693add7ed39adfc1fb03d78f11ccc3
C35 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m1\r7_wayformer_timing.json | 7c5a90e0490116d0a7296599cfab98bfa2e7a4ed1a92f157798a8788433a1a60
C36 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m4\before.json | a017fee14b870ec69eee8fc1e869c7d14483f448061a529260f5940d4858b42e
C37 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m4\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C38 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m4\trial_result.json | b45a6405b92d766f7b48402fa59797768a69cf56b2c691d1967496bf29d22db4
C39 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m4\r7_wayformer_timing.json | 4ed45cb2206e6f08518f067de79bc2dd7966b8002d758f8392d5d2027271963b
C40 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m8\before.json | 837c9e27c4e1093296d2732b4dfc478bd5c651b19551f90caa58a030147ad741
C41 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m8\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C42 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m8\trial_result.json | 0506976640efdf1b1e22278e110c1d2acfe60d46f9f46a3ada2d80983c725f54
C43 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4m8\r7_wayformer_timing.json | 34e1d5cc1d25bab2f89e3fb442c6aff5bfb1312580c3d2a445abe220dded5163
C44 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w1\before.json | 2c7fd2cab4dcc632e432075313ed8769d0b34baf3f70cf9fc26f0432c5fe5908
C45 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w1\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C46 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w1\trial_result.json | 7636f005041955234c120f696325a34b66b34a3f969805cb94e3484f5e0685a3
C47 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w1\r7_wayformer_timing.json | c4d12f4481cc65083cf46ef0067e685b37706fa7b6bb2c9066071083ebe0d85d
C48 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w4\before.json | 4a05835a63b2451a6268b18314ab6cdfb5c6f042752aac3fdc6d1289445df96e
C49 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w4\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C50 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w4\trial_result.json | 72392f8e61e9ba86922499110171a5f868f80b65ff40880a4a290c3cf04fe735
C51 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w4\r7_wayformer_timing.json | e92ea9c4be0c8dd24363440afc5f6576933e8802ac933c36a6c024d19df2c02f
C52 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w8\before.json | f046e1e606911cb2c85db7aa61c636f5516e9e724e74f511d46b295f15e9f3ae
C53 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w8\after.json | dfea55ce35b0fa3b8068bec36e5c244385f08716b9e5586ab74febad680c5872
C54 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w8\trial_result.json | db451a7fc6ab4a125dda44de7e43b3e221c92cba7de630b180751b4d734f0da3
C55 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c4w8\r7_wayformer_timing.json | fa63a21e2d35d7c14a30eb6058ca6e66dadb8bb19af744e8f9a785e52ee663d2
```
