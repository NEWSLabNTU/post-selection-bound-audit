# CL722 Supplement 10. nuPlan guard stop and WOMD trial wait

Tier 2 - A stopped transfer preserves its certified ranges and protects the active registered training. A later release can use the receipts to bind a continuation.
Action: none

## 1 nuPlan guard stop

At approximately 2026-12-01 21:03:43 Taipei time, the bound 142 receiver refused batch 0012 during assembly. The receiver reported `Wayformer exceeds the active guard at the minimum verification rate`. The batch was already at **1 MiB/s** and the expected Windows controller PID 14948 was absent at the subsequent process check [C04]. The receiver raises before storing the offending window in a batch certificate. The precise slowdown percentage for that window is unavailable. Supplement 08 §1 supplies the stop condition, which Supplement 10 preserves. [C01][C02][C03][C04][C08][C21]

## 2 Files on 142

The end readback at 2026-12-01T21:28:52+08:00 confirmed **11/20 batches and 33 files**, totaling **164,166,381,440 B**. The per-file sizes and SHA-256 records match the 243 source certificates. The three newly verified batches completed on December 1 as follows. Batch 0009 at 13:26:26, 0010 at 15:59:37, 0011 at 17:53:06 Taipei time. The partial path table is a progress record for the eleven completed batches. Batches 0012–0020 lack final completion receipts in that readback. [C05][C07][C08][C09]

The Windows continuation reused the bound controller and matched 22 original 0009 ranges totaling 2,952,790,016 B on both hosts. After the VPN interruption, it also rechecked the four newly retained ranges. At 2026-12-01T21:29:49+08:00, all **115** batch 0012 chunk receipts, totaling **15,175,490,804 B**, matched the PC ledger. The read-only observation found an assembled HDF5 prefix of **4,160,749,568 B** and zero running 0012 verifiers under `/tmp3/thsxw_cl722_supp06_20261129/relay_supp08_v1/train-s02-batch-0012-a1`. The range objects and the partial assembly remain in place. [C05][C06][C07][C08][C18]

## 3 WOMD on the owner mount

The first process readback at 2026-12-01T11:48:48+08:00 showed the following two commands. Both are owned CL739 processes without a draw in their own arguments, and the GPU list reported neither PID as a compute process. [C10]

- PID 1095933 `bash /home/thsxw/cl131/planted_signal_cl739/real_v13/launch_driver.sh`
- PID 1095936 `/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -m cl162.driver_planted --config /home/thsxw/cl131/planted_signal_cl739/real_v13/driver_real.json`

The old task-owned trial exited, and the replacement trial uses nice 19, idle I/O and a 48 MiB/s ceiling. The last successful 241 readback at 2026-12-01T20:27:32+08:00 confirmed **0 verified files** and the same two waiting PIDs. Its GPU children with explicit draws 16 and 17 were classified as permitted. The existing NAS mount was present. Both later readbacks timed out connecting to 241 port 22 at 21:29:06 and 21:30:55 Taipei time, so the subsequent trial state is unconfirmed. A pilot rate and full landing certificate are pending. Poll-by-poll classification evidence remains in the 241 task runtime `job_classifications_r2.jsonl`. [C11][C12][C13][C14][C19][C20]

## 4 Premises and execution records

The linked raw SSH and Windows observations carry their observed times. The 142 readback enumerates the expected completion locations and identifies the missing 0012–0020 receipts [C05]. The scoped command scan covers archived Supplement 10 requests, the local launchers and the bound data-plane code. The local receipt reader's first pass rejected the CRLF request archive. Revision 2 checks the wrapper's LF bytes, leaving stdout, stderr and expected digests in their original form [C22]. [C04][C05][C06][C15][C22]

| Claim | Role | Support | Evidence |
| --- | --- | --- | --- |
| C01 | Premise | governing release for both lanes | [SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md](SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md) |
| C02 | Premise | release’s reference for the floor stop | [SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md](SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md) |
| C03 | Premise | exact runtime refusal in §1 | [nuplan_02.stderr.txt](records/supp10_20261201/nuplan_02.stderr.txt) |
| C04 | Premise | Windows process exit observation and trace time in §1 | [nuplan_local_guard_stop.json](records/supp10_20261201/nuplan_local_guard_stop.json) |
| C05 | Premise | 142 landing paths and pending receipts in §2 | [142_guard_stop_landing_stdout.txt](records/supp10_20261201/142_guard_stop_landing_stdout.txt) |
| C06 | Premise | 142 retained ranges and assembly state in §2 | [142_batch12_guard_stop_stdout.txt](records/supp10_20261201/142_batch12_guard_stop_stdout.txt) |
| C07 | Premise | 243 source certificate manifest in §2 | [243_r2_stdout.txt](records/supp07_20261201/243_r2_stdout.txt) |
| C08 | Premise | PC prefix, range and guard ledger in §§1–2 | [relay_resume_candidate_events.jsonl](records/supp08_09_20261201/relay_resume_candidate_events.jsonl) |
| C09 | Premise | 33 verified landing paths in §2 | [nuplan_guard_stop_142_verified_paths.tsv](records/supp10_20261201/nuplan_guard_stop_142_verified_paths.tsv) |
| C10 | Premise | first exact CL739 command lines in §3 | [241_preflight_stdout.txt](records/supp10_20261201/241_preflight_stdout.txt) |
| C11 | Premise | last authenticated 241 trial and classification observations in §3 | [241_womd_r2_status_2027_stdout.txt](records/supp10_20261201/241_womd_r2_status_2027_stdout.txt) |
| C12 | Premise | 241 connection failures in §3 | [241_womd_r2_status_2128_stderr.txt](records/supp10_20261201/241_womd_r2_status_2128_stderr.txt) |
| C13 | Premise | 241 connection retry in §3 | [241_womd_r2_status_2131_retry_stderr.txt](records/supp10_20261201/241_womd_r2_status_2131_retry_stderr.txt) |
| C14 | Tool | deployed WOMD guard and uploader source in §3 | [womd_owner_mount_241_r2.py](records/supp10_20261201/womd_owner_mount_241_r2.py) |
| C15 | Tool | command scope scan in §4 | [guard_stop_command_scope.txt](records/supp10_20261201/guard_stop_command_scope.txt) |
| C16 | Tool | bound relay acceptance plan | [ACCEPTANCE_RELAY.md](records/supp10_20261201/ACCEPTANCE_RELAY.md) |
| C17 | Tool | uploader acceptance plan | [ACCEPTANCE_WOMD_R2.md](records/supp10_20261201/ACCEPTANCE_WOMD_R2.md) |
| C18 | Premise | post-VPN restart receipt | [nuplan_02_launch.json](records/supp10_20261201/nuplan_02_launch.json) |
| C19 | Premise | previous WOMD pilot termination receipt in §3 | [241_old_trial_end_stdout.txt](records/supp10_20261201/241_old_trial_end_stdout.txt) |
| C20 | Premise | replacement WOMD pilot start receipt in §3 | [241_womd_r2_trial_stdout.txt](records/supp10_20261201/241_womd_r2_trial_stdout.txt) |
| C21 | Tool | bound receiver’s exact refusal before collection in §1 | [relay_receipt_142_candidate.py](records/supp08_09_20261201/relay_receipt_142_candidate.py) |
| C22 | Premise | local receipt-reader line-ending diagnosis and diff in §4 | [guard_stop_parser_diagnosis.txt](records/supp10_20261201/guard_stop_parser_diagnosis.txt) |

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_10_CL722_RELAY_REBIND_AND_WOMD_PHASE2.md | f7e8b5d188e66b527696dc839801e99b5135b6d8cf9e1918bfe068c0bb73ddc1
C02 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_08_CL722_RELAY_RESUME_AND_WOMD_TO_LABDRIVE.md | a897290b63bb8bd45f73c404bcf084ca24bc905ccb4fa913c4ca94b87f83476d
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_02.stderr.txt | 1abbdc7f939b40aee7e4039bc3a2276a8ac4c87eb1d857e4cd226d803cb91836
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_local_guard_stop.json | 9a2b4077b02e44051bf0f76d7ca5e292fc3d810b586588770a822cc137cc152f
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\142_guard_stop_landing_stdout.txt | aad7868c801ca3f864b6ebc066ee1eb8846f1e77d58433c5582b1926bf5feafd
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\142_batch12_guard_stop_stdout.txt | db0bc389c8b7f3bf3683bc8570d647e582b0042ed32bd090c09d515c8371af08
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp07_20261201\243_r2_stdout.txt | a161fca59da8fed9c842325a7c41ed65a7a67ec5b05554549fcc650c5f17f42f
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_resume_candidate_events.jsonl | a4a682b9b49d5c008a506e7ddf6cdde001cba2e00351db608a5c89a628b55484
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_guard_stop_142_verified_paths.tsv | 31b88ebdd4b3e0f4139992583faa25de1815b93acdd0c752bbbec3475a9b0f8d
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_preflight_stdout.txt | 004e125c2688a4e6a6efd2f7ae2ffb77ff9e56bfe35948cfdb2c7110ed138705
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_womd_r2_status_2027_stdout.txt | 302c83187009dd8c0a6d027cac43281087fd292f439c7a71ef00ad97e225ce95
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_womd_r2_status_2128_stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_womd_r2_status_2131_retry_stderr.txt | bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\womd_owner_mount_241_r2.py | 419957098e3328e5ad57a9a123845b8b2611b659733a7b27d389540bcbe73fb5
C15 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\guard_stop_command_scope.txt | 8ca17cd5768794026d783a13cbb3148b166a4c7384d3c9530a8f083c3c3df388
C16 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\ACCEPTANCE_RELAY.md | 38b0c159fff34032668119b4b67ddafbdaf6b29e07e4148ff0b078f38dd3a503
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\ACCEPTANCE_WOMD_R2.md | 943cbf176b034b4a3ad4617cc2ab8a3e73158657f0044488109a6b6932b19d13
C18 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\nuplan_02_launch.json | b83299bf6de68bd9cace624ca6ac62e1a8e2d2ace29009afb374843ce0a90d2d
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_old_trial_end_stdout.txt | 01fec1a53db7a41e7b77ada8f9e5bf8151b7446f4854ff987f73d64f9b89ffcd
C20 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\241_womd_r2_trial_stdout.txt | 686481b5ca67d0c5c91f6617b3c4a5465fd04470dfbcee341df0f75d8ea1a82d
C21 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\relay_receipt_142_candidate.py | bf8d668c03e65fa0c691bc60917b7e4c87d6273eabf7e38cde2fe0030686da6d
C22 | sha | T5\cl722_mtr_trial_dispatch\records\supp10_20261201\guard_stop_parser_diagnosis.txt | 1d9cbe4f2f705ae5f61832c351b02d94de30d87db62910087dd781cd1bf278a1
```
