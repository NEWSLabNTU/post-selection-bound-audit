# CL722 Supplement 05 cleanup closeout

Tier 1 - incorrect closeout evidence could misstate which files were removed or retained. The original wrapper receipts and this readback can be checked again.
Action: none

This closeout completes the cleanup that was pending in the partial delivery. The release and its adjoining PASS receipt bound the exact apply request. The existing pinned 241 wrapper ran it once from 23:16:21 to 23:16:22 Taipei time and returned 0 with empty stderr. Receipt 0186 records both file removals and the subsequent removal of the emptied Toshiba task directory. [C01][C02][C03][C06][C08][C10][C12]

The read-only recheck at 23:16:56 verified that `/mnt/toshiba/allen0814/cl722_supp04_20261129` and `/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin` were absent. The `/home` task directory retained the same device and inode. Its entry list differs from the preflight by the test filename. The eight staged artifacts have matching device, inode, size and modification time. [C03][C04][C05][C09][C11]

Remaining `/home` task entries are `cache`, `mtr_read_config.json`, `sample1024`, `source_copied_after.sha256`, `source_copied_before.sha256`, `source_deployed.sha256`, `src`, `supp04_gpu_guard_241.py`, `supp04_train_241.py`, `supp04_womd_shard_241.py`, `tmp`, `trial_data.py`, `trial_import_route_r4.py`, `trial_stats.py`, `trial_train_r5.py`, `womd_build_work`, `womd_shard_00008`. [C04]

| Mount | Before cleanup, available B | Immediately after, available B | Read-only recheck, available B |
| --- | ---: | ---: | ---: |
| `/mnt/toshiba` | 3,080,045,809,664 | 3,097,225,687,040 | 3,097,225,687,040 |
| `/home` | 4,290,930,499,584 | 4,308,110,376,960 | 4,308,110,225,408 |

The immediate available-byte change on each mount was 17,179,877,376 B and 17,179,877,376 B, respectively. The later `/home` observation was 151,552 B lower on the shared filesystem. [C03][C04][C09]

The earlier GPU 1 findings stand as accepted in the release. No further process investigation was ordered. [C01][C08]

## Full cleanup stdout, receipt 0186 [C03][C10]

```text
GPU 0: NVIDIA GeForce RTX 5090 (UUID: GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f)
GPU 1: NVIDIA GeForce RTX 5090 (UUID: GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581)
2026-11-29T23:16:21,077388354+08:00
SUPP05_HOST {"address": "10.4.42.241", "hostname": "newslab-server-241", "mode": "apply", "uid": 1000090}
SUPP05_FREE {"available_bytes": 3080045809664, "mount": "/mnt/toshiba", "point": "before"}
SUPP05_FREE {"available_bytes": 4290930499584, "mount": "/home", "point": "before"}
SUPP05_PATH {"blocks_512": 8, "ctime_ns": 1795961989133851203, "device": 2049, "inode": 29032449, "links": 2, "mode": 16832, "mode_octal": "0o700", "mtime_ns": 1795961989133851203, "owner": "thsxw", "owner_uid": 1000090, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "size": 4096}
SUPP05_PATH {"blocks_512": 33554440, "ctime_ns": 1795962083537053682, "device": 2049, "inode": 29032450, "links": 1, "mode": 33152, "mode_octal": "0o600", "mtime_ns": 1795962083537053682, "owner": "thsxw", "owner_uid": 1000090, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin", "size": 17179869184}
SUPP05_EXPECTED {"folder": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "mode_mask": "0o700", "mount": "/mnt/toshiba", "mtime_ns": 1795962083537053682, "observed_entries": ["direct_io_random16g.bin"], "observed_mount": "/mnt/toshiba", "only_child_for_removed_folder": ["direct_io_random16g.bin"], "owner_uid": 1000090, "prior_receipt": 172, "size": 17179869184}
SUPP05_PATH {"blocks_512": 8, "ctime_ns": 1795962266710266861, "device": 2065, "inode": 41372503, "links": 8, "mode": 16832, "mode_octal": "0o700", "mtime_ns": 1795962266710266861, "owner": "thsxw", "owner_uid": 1000090, "path": "/home/thsxw/cl722_supp04_20261129", "size": 4096}
SUPP05_PATH {"blocks_512": 33554448, "ctime_ns": 1795962060727279982, "device": 2065, "inode": 41372580, "links": 1, "mode": 33152, "mode_octal": "0o600", "mtime_ns": 1795962060727279982, "owner": "thsxw", "owner_uid": 1000090, "path": "/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin", "size": 17179869184}
SUPP05_EXPECTED {"folder": "/home/thsxw/cl722_supp04_20261129", "mode_mask": "0o700", "mount": "/home", "mtime_ns": 1795962060727279982, "observed_entries": ["cache", "direct_io_random16g.bin", "mtr_read_config.json", "sample1024", "source_copied_after.sha256", "source_copied_before.sha256", "source_deployed.sha256", "src", "supp04_gpu_guard_241.py", "supp04_train_241.py", "supp04_womd_shard_241.py", "tmp", "trial_data.py", "trial_import_route_r4.py", "trial_stats.py", "trial_train_r5.py", "womd_build_work", "womd_shard_00008"], "observed_mount": "/home", "only_child_for_removed_folder": null, "owner_uid": 1000090, "prior_receipt": 169, "size": 17179869184}
SUPP05_PATH {"blocks_512": 8, "ctime_ns": 1795961989133851203, "device": 2049, "inode": 29032449, "links": 2, "mode": 16832, "mode_octal": "0o700", "mtime_ns": 1795961989133851203, "owner": "thsxw", "owner_uid": 1000090, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "size": 4096}
SUPP05_PATH {"blocks_512": 33554440, "ctime_ns": 1795962083537053682, "device": 2049, "inode": 29032450, "links": 1, "mode": 33152, "mode_octal": "0o600", "mtime_ns": 1795962083537053682, "owner": "thsxw", "owner_uid": 1000090, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin", "size": 17179869184}
SUPP05_EXPECTED {"folder": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "mode_mask": "0o700", "mount": "/mnt/toshiba", "mtime_ns": 1795962083537053682, "observed_entries": ["direct_io_random16g.bin"], "observed_mount": "/mnt/toshiba", "only_child_for_removed_folder": ["direct_io_random16g.bin"], "owner_uid": 1000090, "prior_receipt": 172, "size": 17179869184}
SUPP05_UNLINKED {"inode": 29032450, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129/direct_io_random16g.bin"}
SUPP05_PATH {"blocks_512": 8, "ctime_ns": 1795965381162065371, "device": 2049, "inode": 29032449, "links": 2, "mode": 16832, "mode_octal": "0o700", "mtime_ns": 1795965381162065371, "owner": "thsxw", "owner_uid": 1000090, "path": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "size": 4096}
SUPP05_FOLDER_AFTER {"path": "/mnt/toshiba/allen0814/cl722_supp04_20261129", "state": "absent"}
SUPP05_PATH {"blocks_512": 8, "ctime_ns": 1795962266710266861, "device": 2065, "inode": 41372503, "links": 8, "mode": 16832, "mode_octal": "0o700", "mtime_ns": 1795962266710266861, "owner": "thsxw", "owner_uid": 1000090, "path": "/home/thsxw/cl722_supp04_20261129", "size": 4096}
SUPP05_PATH {"blocks_512": 33554448, "ctime_ns": 1795962060727279982, "device": 2065, "inode": 41372580, "links": 1, "mode": 33152, "mode_octal": "0o600", "mtime_ns": 1795962060727279982, "owner": "thsxw", "owner_uid": 1000090, "path": "/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin", "size": 17179869184}
SUPP05_EXPECTED {"folder": "/home/thsxw/cl722_supp04_20261129", "mode_mask": "0o700", "mount": "/home", "mtime_ns": 1795962060727279982, "observed_entries": ["cache", "direct_io_random16g.bin", "mtr_read_config.json", "sample1024", "source_copied_after.sha256", "source_copied_before.sha256", "source_deployed.sha256", "src", "supp04_gpu_guard_241.py", "supp04_train_241.py", "supp04_womd_shard_241.py", "tmp", "trial_data.py", "trial_import_route_r4.py", "trial_stats.py", "trial_train_r5.py", "womd_build_work", "womd_shard_00008"], "observed_mount": "/home", "only_child_for_removed_folder": null, "owner_uid": 1000090, "prior_receipt": 169, "size": 17179869184}
SUPP05_UNLINKED {"inode": 41372580, "path": "/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin"}
SUPP05_FOLDER_AFTER {"entries": ["cache", "mtr_read_config.json", "sample1024", "source_copied_after.sha256", "source_copied_before.sha256", "source_deployed.sha256", "src", "supp04_gpu_guard_241.py", "supp04_train_241.py", "supp04_womd_shard_241.py", "tmp", "trial_data.py", "trial_import_route_r4.py", "trial_stats.py", "trial_train_r5.py", "womd_build_work", "womd_shard_00008"], "path": "/home/thsxw/cl722_supp04_20261129", "state": "directory"}
SUPP05_PRESERVED {"sample1024/0.h5": [[2065, 42158973], 426300738, 1795962298492344900], "sample1024/file_list.pkl": [[2065, 42158974], 706866, 1795962298494344968], "src/unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so": [[2065, 41896864], 1184264, 1795961737000000000], "src/unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so": [[2065, 41896863], 607608, 1795961693000000000], "supp04_gpu_guard_241.py": [[2065, 41372586], 3401, 1795961953849653348], "supp04_train_241.py": [[2065, 41372585], 5710, 1795961953847653280], "trial_data.py": [[2065, 41372581], 1996, 1795961953840653042], "trial_train_r5.py": [[2065, 41372584], 6391, 1795961953845653212]}
SUPP05_FREE {"available_bytes": 3097225687040, "mount": "/mnt/toshiba", "point": "after"}
SUPP05_FREE {"available_bytes": 4308110376960, "mount": "/home", "point": "after"}
SUPP05_CLEANUP_COMPLETE {"mode": "apply"}
2026-11-29T23:16:22,834909916+08:00
```

## Independent postcheck stdout, receipt 0187 [C04][C11]

```text
GPU 0: NVIDIA GeForce RTX 5090 (UUID: GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f)
GPU 1: NVIDIA GeForce RTX 5090 (UUID: GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581)
2026-11-29T23:16:56,262012482+08:00
SUPP05_POSTCHECK_ABSENT "/mnt/toshiba/allen0814/cl722_supp04_20261129"
SUPP05_POSTCHECK_ABSENT "/home/thsxw/cl722_supp04_20261129/direct_io_random16g.bin"
SUPP05_POSTCHECK_HOME {"device": 2065, "entries": ["cache", "mtr_read_config.json", "sample1024", "source_copied_after.sha256", "source_copied_before.sha256", "source_deployed.sha256", "src", "supp04_gpu_guard_241.py", "supp04_train_241.py", "supp04_womd_shard_241.py", "tmp", "trial_data.py", "trial_import_route_r4.py", "trial_stats.py", "trial_train_r5.py", "womd_build_work", "womd_shard_00008"], "inode": 41372503, "path": "/home/thsxw/cl722_supp04_20261129"}
SUPP05_POSTCHECK_PRESERVED {"sample1024/0.h5": [[2065, 42158973], 426300738, 1795962298492344900], "sample1024/file_list.pkl": [[2065, 42158974], 706866, 1795962298494344968], "src/unitraj/models/mtr/ops/attention/attention_cuda.cpython-310-x86_64-linux-gnu.so": [[2065, 41896864], 1184264, 1795961737000000000], "src/unitraj/models/mtr/ops/knn/knn_cuda.cpython-310-x86_64-linux-gnu.so": [[2065, 41896863], 607608, 1795961693000000000], "supp04_gpu_guard_241.py": [[2065, 41372586], 3401, 1795961953849653348], "supp04_train_241.py": [[2065, 41372585], 5710, 1795961953847653280], "trial_data.py": [[2065, 41372581], 1996, 1795961953840653042], "trial_train_r5.py": [[2065, 41372584], 6391, 1795961953845653212]}
SUPP05_POSTCHECK_FREE {"available_bytes": 3097225687040, "mount": "/mnt/toshiba"}
SUPP05_POSTCHECK_FREE {"available_bytes": 4308110225408, "mount": "/home"}
SUPP05_POSTCHECK_COMPLETE
2026-11-29T23:16:56,282191029+08:00
```

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RELEASE_CL722_SUPP05_CLEANUP_SCRIPT_r2.md | 41d3b711ac21a95e1b0c949520951b866bb69bf01b7aac21e58d395ccfc22742
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\cleanup_apply_241.sh | d8d346e735a2f19959f412cd1b8f55f40479493f5d284c5b9d7d095e398d1ad9
C03 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0186_10.4.42.241\stdout.txt | 1cd464c20eccf85c3bd200d1040dbc967df2c02c427e0365fabdb40da88c86e8
C04 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0187_10.4.42.241\stdout.txt | 0cfa64f3d0b4543629b5cca9f59aabb5684365d03c8f2ec3cea4ba14b8b14bc9
C05 | sha | T5\cl722_mtr_trial_dispatch\supp05_cleanup_postcheck_241.sh | d8b7421389e1093784a6ddb2990883579c395b769805999895aa8906a16eb086
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\applied_receipts.tsv | 00fd164ed096f488161ec8476eb298702c321bc9eabda078873c0f995dabbceb
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp05_20261129\applied_scan.txt | e4b5f36dcce076069609b8f4cfdd2bd9d63e4db73785bab1e9072fe7f3f18168
C08 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_05_20261129.md | 272c22a50d6ecf42418d86da829d965edd3eb00214621842ad4f789e0b9acc79
C09 | sha | T5\cl722_mtr_trial_dispatch\supp05_cleanup_closeout_report.py | 6110dd4d0f53187f8d5e76bf24469874decc11f23bbfce5669e5a474fbdfe175
C10 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0186_10.4.42.241\meta.json | a36940a376b6dcd959a40147727a1b3a74b75f5a1e130dc6356ea3e0c3266b07
C11 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0187_10.4.42.241\meta.json | 2b634ee8a0cf5e9859fdf863047c1cff92f7ff193e003d010789af6b6075cb24
C12 | sha | T5\cl722_mtr_trial_dispatch\CLAIMS_RELEASE_CL722_SUPP05_CLEANUP_SCRIPT_r2_2.txt | e94ef4f7fff4ca72b210aa7fa896b30eb1251e4d70c6124bb71731152b3943af
```
