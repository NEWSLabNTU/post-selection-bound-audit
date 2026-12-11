# CL722 Supplement 04. Compression, transfer routes, and host 241 measurements

Tier 1 - these measurements feed the MTR map and WOMD host decisions. Repeating a bounded measurement or recomputing a count from the bound evidence can recover an erroneous number.
Action: none

The reviewed dispatch and 241 measurement ruling matched their SHA-256 digests and adjoining PASS receipts. The four items are below. [C01][C02]

## 1. Batch 0001 LZF on 243 and eight-worker decode on 142

The source was the 15,772-row nuPlan MTR training batch `0.h5` plus `file_list.pkl` under `/mnt/disk1/thsxw/cl680_mtr_pilot/a/out`. The batch HDF5 was 31,018,435,554 B. The repack followed the live CL465 Wayformer `repack_h5.py` method inspected on 142, with one LZF chunk per array field, contiguous scalars, and copied attributes. The 256 version took the first 256 entries of each of the three map fields before compression. Both versions and the first 1,024 contiguous rows in original manifest order passed readback. Every checked record digest covers the ordered field names, dtypes, shapes, byte counts and C-order contents. Reopening the HDF5 products and recomputing the digests yielded equality for every record. The verification output records digests and metadata. [C03][C04]

| Product | Rows | HDF5 B | HDF5 B/row | HDF5 + manifest B/row | Uncompressed numeric B/row | Raw/HDF5 ratio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 768 LZF | 15,772 | 6,797,268,088 | 430,970.59 | 431,518.47 | 1,957,464 | 4.5420× |
| First 256 LZF | 15,772 | 3,283,365,523 | 208,176.87 | 208,724.75 | 753,240 | 3.6183× |
| First 1,024 rows, 768 LZF | 1,024 | 426,300,738 | 416,309.31 | 417,976.18 | 1,957,464 | — |

The single-worker pass wrote both full products, the subset, and the record-digest file in 585.214 s wall and 157.391 CPU-seconds. It had affinity to 32 CPUs and used one compression worker. Total wall including source SHA-256 verification, all readbacks, and output digests was 1,070.743 s. The two full products were emitted in the same pass, so their standalone write times were not measured. The per-record digest file and product SHA-256 values remain on 243 under `/mnt/disk1/thsxw/cl722_supp04_20261129` and are bound in receipt 3160. [C04][C05]

The 142 CPU-only run consumed all 1,024 rows using the deployed `MTRDataset.__getitem__` and collate with eight workers, batch 64 and prefetch 2. The elapsed timer includes iterator and worker startup. No model or GPU was used. The result was **357.51 samples/s** in 2.8643 s, or **2.797 ms/sample**. Worker CPU-seconds by ascending PID were `2.40, 2.38, 2.16, 2.16, 2.29, 2.31, 2.33, 2.45`. Samples were discarded in memory. [C06]

For the pre-stated thresholds, 0.431 MB/row including the manifest is below 0.87 MB/row, and the observed decode time of 2.797 ms/sample is below 10.6 ms/sample. The decode timed the dispatched native buffered loader just after landing and verifying the subset. The schedule also mentions direct I/O. The deployed h5py 3.16.0 exposes no direct driver, and the 22:30 cache readback found 426,008,576 of 426,300,738 HDF5 bytes resident. The decode figure reflects the native loader under the observed cache conditions. Supplement 03 provides a separate physical-disk observation. [C01][C04][C06][C07][C08][C46]

## 2. Routes to 142 and formal Wayformer during the relay

The prior Wayformer path was 243 → PC → 142. The CL471 pipeline used `xfer_batch.sh` with resumable `dd` chunks and `zstd -T4` level 3, followed by verification on 142. The archived log covers 16 batches with full start-to-verified intervals. Their summed batch intervals were 21,165 s, covering 879,761,680,268 uncompressed HDF5 B and 61,858,364,728 compressed payload B. This is **41.57 MB/s uncompressed-equivalent** and **2.92 MB/s compressed payload** across the covered batch intervals. The log started after batches 0001–0004 had transferred. [C09][C10][C11]

| Current route to 142 | Payload B | Elapsed | Payload MB/s |
| --- | ---: | --- | ---: |
| 243 → 142 direct | 0 | TCP port 22 timed out in 6.006 s before SSH authentication | — [C12] |
| 241 → 142 direct | 0 | TCP port 22 timed out in 6.007 s before SSH authentication | — [C13] |
| 243 → PC → 142 | 427,007,604 | 28.313 s streaming, 31.516 s through reassembly and verification | 15.08 streaming, 13.55 verified [C14] |

The PC relay used four disjoint HDF5 streams and one manifest stream. The receiver had a 16 MiB/s aggregate throttle. Reassembly on 142 matched both source-file digests. Direct probes ran once per source. Existing host pins were used with strict checking, and no SSH agent or SSH setting change was needed. The parallel relay rate represents this capped test. [C12][C13][C14][C15]

The paired formal timing file retained device 2080 and inode 147861876. Its relay interval spans byte offsets 46,722,236–46,732,516. The matching previous 75 completed rows begin at 46,711,947, beyond the preceding measurement's closeout at 32,336,640. The during window includes the transfer and local reassembly up to the post-write snapshot, with final digest verification recorded after that snapshot. Formal seed `formal-s20261008-v1` stayed on GPU 1 as PID 1040823 at the recorded boundaries and through the receiver checks. [C14][C16][C17]

| Formal Wayformer timing | Before, 75 rows | During, 75 rows |
| --- | ---: | ---: |
| Step time mean / median | 0.392926 / 0.391377 s | 0.392633 / 0.392283 s |
| Batch wait mean / median | 0.009667 / 0.009584 s | 0.009658 / 0.009588 s |

## 3. Host 241

### Occupancy and storage

Both cards are RTX 5090s reporting 32,607 MiB each. At 21:57 Taipei time, GPU 0 had no compute process and used 20 MiB. GPU 1 used 7,727 MiB with PID 700094 (`waynech+` in that receipt, 3,284 MiB) and PID 793103 (`thsxw`, 4,408 MiB). At 22:22, GPU 0 used 3,220 MiB with PID 3188451 (`waynecheng191`, 3,192 MiB). GPU 1 used 7,247 MiB with PID 3236384 (`waynecheng191`, 2,804 MiB) and PID 3236535 (`thsxw`, 4,408 MiB). The mount inventory contains all 97 mount rows including virtual filesystems. Blank rotation flags indicate no matching block device. WOMD converted training scenes are on `/mnt/evo`. [C18][C19][C20]

| Mount | Device | Capacity B | Available B | Rotational |
| --- | --- | ---: | ---: | --- |
| `/home` | `/dev/sdb1` | 7,937,302,376,448 | 4,332,258,025,472 | Yes |
| `/mnt/toshiba` | `/dev/sda1` | 5,952,693,100,544 | 3,097,226,825,728 | Yes |
| `/mnt/evo` | `/dev/nvme1n1p1` | 1,967,846,068,224 | 122,234,093,568 | No |
| `/` | `/dev/nvme0n1p2` | 1,967,355,297,792 | 50,052,939,776 | No |

### Direct I/O on disks with at least 0.5 TB available

The amended source ruling used fresh 16 GiB random files and read-only `O_DIRECT` descriptors. The parallel mode assigned eight disjoint spans. Each read was bounded by 60 s and 16 GiB. Each pair had a 60 s gap. The two mount tests overlapped in wall time on separate rotating disks. The Toshiba mount root denied writes. An owner-directed first-level listing and effective permission test identified `/mnt/toshiba/allen0814` as writable via its group mode. The test used an exclusive private child there. The full first-level listing is in receipt 0170. [C02][C21][C22][C23]

| Disk | Write s / MB/s | One reader B / s / MB/s | Eight readers B / s / MB/s |
| --- | ---: | ---: | ---: |
| `/home` | 214.561 / 80.07 | 4,949,278,720 / 55.002 / 89.98 | 5,997,854,720 / 55.297 / 108.47 [C22] |
| `/mnt/toshiba` | 94.459 / 181.88 | 13,023,313,920 / 55.009 / 236.75 | 10,166,992,896 / 55.172 / 184.28 [C23] |

Both 17,179,869,184 B test files remain in place. Their paths are `/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin` and `/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin`. The initial authorized `/home` check using the existing opaque training HDF5 measured 60.84 MB/s with one reader and 87.21 MB/s with eight. It used a different file and was limited by its approximately 3.23 GB aligned extent. The matched synthetic readings above apply the amended ruling. [C02][C22][C23][C24][C25]

### WOMD capacity with a 20% margin

The uncompressed numbers use Supplement 03's tensor sizes on the existing 486,484-row WOMD count. The LZF estimate uses the 768-polyline nuPlan batch's observed HDF5 bytes per row projected to that WOMD count, rounded up to the next byte. WOMD LZF bytes per row have not been measured. Adding the observed nuPlan manifest allowance would bring that projection to approximately 209.927 GB. The table uses `ceil(1.2 × footprint)` for the margin. Requiring the footprint to occupy at most 80% of available space gives the same yes/no outcomes. [C04][C08][C19][C26]

| WOMD format | Footprint B | Free B required with margin | `/home` | `/mnt/toshiba` | `/mnt/evo` | `/` |
| --- | ---: | ---: | --- | --- | --- | --- |
| 乙 768 uncompressed | 952,274,916,576 | 1,142,729,899,892 | Yes | Yes | No | No |
| 乙 768 LZF, projected | 209,660,294,733 | 251,592,353,680 | Yes | Yes | No | No |
| 甲 256 uncompressed | 366,439,208,160 | 439,727,049,792 | Yes | Yes | No | No |

### 241 training speed and one-shard WOMD build

The same 1,024-row nuPlan subset landed and passed both digest checks under `/home/thsxw/cl722_supp04_20261129/sample1024`. Its transfer through the PC took 30.703 s streaming and 32.625 s verified. Both CUDA operators built for `sm_120` with the installed CUDA 12.8 and Torch 2.11.0+cu128. All 187 static source checksums matched before and after the build, and the deployed MTR model, loader and trial helper passed the CPU-only import check. [C41][C43][C44]

**Item 3.4 blocked by occupancy.** The prelaunch readbacks showed both cards occupied after the subset became available. At 22:28:54 Taipei time GPU 0 used 2,546 MiB with PID 3841713 (`waynecheng191`, 2,518 MiB). GPU 1 used 7,247 MiB with the same two compute PIDs as the 22:22 readback. The 22:30:44 recheck showed all three PIDs still present. Neither B64 at 768 nor B128 at first 256 launched, so 241 wait, compute, and peak memory remain unmeasured. The staged requests bind eight workers, prefetch 2, four warm-up steps, expandable segments, the LambdaLR adapter and the seven-call check. The current readings supply the 241 build and disk components of the host comparison. Its 241 training-time component remains open. [C01][C20][C41][C42][C43][C44][C45][C47]

The existing WOMD training shard `00008` under `/mnt/evo/thsxw/womd_train/converted_v2` was 331,931,586 apparent B. `/home` had over 4.3 TB available, including more than three times the 3,231,078,608 B historical HDF5 from that shard. The CPU-only native MTR build traversed 472 converted training scenes in **42.970 s**, emitting **4,728** records against **4,722** CL211 identity-manifest rows. It produced **9,298,351,274 B** of HDF5 and **1,895,760 B** of manifest, 9,300,247,034 B total. The native rate was 110.03 emitted rows/s and 216.39 HDF5 MB/s for this shard. The wrapper ran from 22:10:27 to 22:11:14 Taipei time including startup and checks. [C28][C29]

The raw key strings use different dataset-name prefixes. Both manifests use worker 0. Removing the prefix for a structural comparison gives 4,722 shared `(worker, scene_position, record_position)` tuples and six additional MTR tuples. Positional overlap leaves object-identity equivalence unverified. The full WOMD projection retains the bound existing-cache size basis. The shard work stayed on 241, and the two output digests are in receipt 0179. [C08][C29][C30][C31][C32][C42]

## 4. WOMD noise-control work per seed at K=31

Frozen WOMD Addendum 04 registers items 9 and 10 for the existing AutoBot study. This corrects Supplement 03's scoped reading, which omitted Addendum 04. Wayformer WOMD module v0.4 is unsigned, so these are planning counts when applied to the new models. The script used the full 5,858-window label-free base and the same count implementation as Supplement 03. With `L = max(N − 31, 0)`, N1 and N1b each take `31L` actions per amplitude. N2 includes `1 + min(N,31) + 31L` native, deletion, and replacement actions at each positive amplitude and once at zero. Ceilings for the B=128 column are applied separately by window. [C08][C09][C33][C34][C35][C36]

| Arm | Amplitudes, m | Windows per amplitude | Forward samples per amplitude | B=128 calls per amplitude |
| --- | --- | ---: | ---: | ---: |
| N1 | 0.1, 0.3, 1.0, 3.0 | 3,247 | 2,996,460 | 24,998 |
| N1b | 0.1, 0.3, 1.0, 3.0 | 3,247 | 2,996,460 | 24,998 |
| N2 | 0.01, 0.1 | 5,858 | 3,150,786 | 28,375 |
| R, shared by N1 and N1b | 0 | 3,247 | 2,996,460 | 24,998 |
| V, full N2 grid | 0 | 5,858 | 3,150,786 | 28,375 |
| P, fixed U32 and prefix reuse, Scheme C ledger reuse | — | — | 0 | 0 |
| **Total per seed, across amplitudes** | | | **36,420,498** | **310,107** |

The N1, N1b, N2, R and V forward arms and amplitudes are the same as nuPlan. Addendum 04 lines 207–212 require WOMD scene-weighted aggregation, the 5,858-window base for its stream, a 30-frame xy scope for R, and 100 draws in the fixed U32 comparator versus nuPlan's 200. That comparator reuses existing work. At K=31 the unsigned model module specifies N1's first 32 draws per slot and N1b's first 992 draws for the matched U32 result. Lines 217 and 234 of the Addendum reuse Scheme C target ledgers and place downstream scoring in one read per seed, with zero extra model forwards. The CL308 action specification excludes perturbed order generation on WOMD. [C33][C34][C36][C37][C38]

## Evidence and deviations

The receipt inventory binds the exact remote requests and raw stdout/stderr. The script inventory binds the native build, direct reads, transfer control and timer scripts. For 241 receipt 0164, the first shard-launch environment omitted the existing MetaDrive and ScenarioNet paths and stopped on import before visiting scenarios. The revised request reused the paths from CL211 and preserved the original stderr. Receipt 0168 preserved the Toshiba mount-root refusal, as well as a `dd` flag error in the first `/home` synthetic write request. The revised write used `conv=excl,fsync` and `oflag=direct`. The two successful synthetic files were created exclusively. The missing evidence is the two 241 GPU timing results and a direct-I/O measurement of the native LZF decode path. [C02][C06][C07][C21][C22][C23][C27][C39][C40][C42][C45]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_SUPPLEMENT_04_COMPRESSION_ROUTES_241_r2.md | 0cc7213771fafc5581ee8b64e5506959d1f505dfbf79efc7e791deec0d534b1b
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_SUPP04_241_READ_SOURCE_r2.md | 3d302c1b830dcfadff5bc54e533f1111cb93ffe99d6bd7cb26de4ec9e302de8a
C03 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0166_10.2.15.142\stdout.txt | b8d18406005b0871e67b7db5ae1142f11088e019d8f9420fd96d2989d4525f0e
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3160_10.4.42.243\stdout.txt | 75312afe74498303e3a720002d5e52d289fdc5032a5e168b2dbd27d6b894a09d
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3158_10.4.42.243\stdout.txt | 27aafc7270a569c580508bfbc6c909ff7c8e56098aa53212de6e9916c791be37
C06 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0169_10.2.15.142\stdout.txt | fab604a5ceec0da0fed6a15dcb79cea02ac9831b9255e608f0c2c6406221c3e9
C07 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C08 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\local_counts.txt | 99469fe5b96f68f4558cfc2576de4889c6d70e17139e827a8a63d8f120033cdd
C10 | sha | T5\cl447_wayformer_train_h5_build\records\final20\cl471_pipeline_local_snapshot.log | 607d695023f5e21ae977c76e7278140c0264ba9a7468b0475c8a35ebd47e1dfa
C11 | sha | T5\cl471_wayformer_training\remote\xfer_batch.sh | 6981049fed6fb8007f30616c539ccb8e0b3df0cd1dd2f814d4e65ff4ce867bb4
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3161_10.4.42.243\stdout.txt | c3978da1124807bbc641c8f69838ac81c341d34505d6fb486a86fd38fd935aa4
C13 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0160_10.4.42.241\stdout.txt | 7fd1af8480c82b2b6c6e7dfe9a0e1d5feead0fcd5c1e3ad2fefabd8ab9fe23ff
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\relay_142_result.json | a368f5991a50e546813414adca1ce590647923ece1147bc0e5b462378460b846
C15 | sha | T5\cl722_mtr_trial_dispatch\supp04_relay_subset.py | af4e0111f64228ead7b8035ffe137b6a64d8a8ec84391fa943c5283cdd098aae
C16 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0168_10.2.15.142\stdout.txt | 694148ef26664fd1852b3abc457e9fe60b9598ed0bfe562b51edaab35fdb65e9
C17 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0165_10.2.15.142\stdout.txt | 8a1afcadb7e8f05e0b1eb08b64743fd4e4f8405d920307a5a76c5dff91615e20
C18 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0157_10.4.42.241\stdout.txt | c4f333e0d63d128e6df9ec39e3081b0dd3c299fe1d60e1432bfc426be04fe6e8
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\241_mount_inventory.tsv | a03845b2ccc5a2c7879878022d5733246bbf21659d2c16f6258f3004eba27057
C20 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0174_10.4.42.241\stdout.txt | f252af73aed50f2ecea9f335de3c056eac7241edd68cad914b6acdda641db444
C21 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0170_10.4.42.241\stdout.txt | 790ba4050ceece892523bb547d7daa6f35d32216d7b954397133ed5089622e7b
C22 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0169_10.4.42.241\stdout.txt | 590fc28f6d6f5e0a35409a3b21611c6611604fd787a1fc470539cc0e3b930661
C23 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0172_10.4.42.241\stdout.txt | cef067970c65f583fdc7158bc5b78592d72e09dd5199bb6aa89e20fdd4dda6b6
C24 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0162_10.4.42.241\stdout.txt | 82fde460ad738e7a4c4fd2b9512678621938d8e08857eaf825cc7fc27b6ac0c3
C25 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0163_10.4.42.241\stdout.txt | 7ccf3f600c69a051ea0b3bd23e3a807bd6ba385ee5fac89e00b70ca79c1e72d4
C26 | sha | T5\cl722_mtr_trial_dispatch\records\supp03_20261129\tensor_estimate_r2.txt | 6dc05bba058382e7a6a881e23c2575e929ad33a42b0291243671b388c7c67cec
C27 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0168_10.4.42.241\stderr.txt | b1db1ca9b9c60e8691cd53ac2e4351a98a0085dd41577d3e59202ff2256801cd
C28 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0159_10.4.42.241\stdout.txt | 232048e5c20764753be46b6559c178018e374edab47800c0cec532c8e0a4fdc4
C29 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0166_10.4.42.241\stdout.txt | d395f26d2d47d86da2264307e5d818bef83ef7b2487fc050df413028c83ea32f
C30 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0173_10.4.42.241\stdout.txt | 41b3155f692e01af27e2a4e05d530feca2e3012f8d07978c17f4a71cc8c91db3
C31 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0175_10.4.42.241\stdout.txt | f2d7765dfaa2d86b25794c51a633d27498ac2eeae27f424f03d77b21ff6da81a
C32 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0176_10.4.42.241\stdout.txt | 9be8422732ab8df77b131ce03c85883d846d08d4b59a013a4f0e602fad0cb211
C33 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C34 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e
C35 | sha | T5\cl722_mtr_trial_dispatch\supp04_local_counts.py | c2eb8c53b275d9abb4effe658f48ea799e6d3ceb9d163063166e6da10b65ab61
C36 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\records\s01_out_run1.txt | 039351b8afef76890b529562349c8c75bca4ec844b885331e6d6a41f24316e43
C37 | sha | T5\cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md | 5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b
C38 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C39 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0164_10.4.42.241\stderr.txt | e651bc5a78edd80988f74edf0ebaff0d67e95e57fb3f13bab971a3ce37bea8b3
C40 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\receipt_inventory.tsv | 6261af7c378921492fb9497fc015908176748bcba0d437f500a53db47a5178de
C41 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\relay_241_result.json | 73d7796a2dd755a640263a765e6973ff5cef80fb84e815c2eec80e2bd51142a5
C42 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0179_10.4.42.241\stdout.txt | 344df900b0190dcc3c2635f8f6f17fd941dbb6a6eaa1f022747518f6bc9dc391
C43 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0167_10.4.42.241\stdout.txt | d3257ccf98551bf794583af69fa0ba1fd0f245b24f1590cfd755734516b96012
C44 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0171_10.4.42.241\stdout.txt | 3386843f2377ff43aa868ed5e86deb0ffaa1269d38ae46dc2b059c5613d71d79
C45 | sha | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\script_and_relay_digests.tsv | b1a8cad0717b055e7d68a7cef74e43b4c63ebd92761db115e110a66af02e5345
C46 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0170_10.2.15.142\stdout.txt | ea251ae12ad51486510ebb4d6edc532791719586d8332d929614ca4dcba8838e
C47 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0180_10.4.42.241\stdout.txt | 4ef4866ffa717b62aef6725dadfed132e5f8bf98eff72da507a0152b3b3a2276
```
