# CL722 Supplement 12 WOMD landing and nuPlan release status

Tier 1 - The artifact binds data landing and production receipts for subsequent review.
Action: none

## 1 WOMD landing

The source manifest, NAS landing certificate and per-file receipts agree on **100 shards, 300 files, 486,991 records and 207,770,522,588 B**. The uploader computed the source digest during write and read the NAS file back through the owner SSHFS mount after fsync. The final read-back at 2026-12-02T03:06:21+08:00 matched the NAS certificate to its 241 runtime copy. The PC certificate has SHA-256 `34f9cc0f86a6a6672b8a2b79971a9eecb97ab44f793d8cad4414bc17a89a0c0a` [C08][C09][C10][C11][C19][C20].

The remote certificate is at `/home/thsxw/labdrive_home/mtr_womd_lzf_v1/MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json`. The classification audit and per-file journal accompany the certificate in this directory. [C08][C09][C10][C12]

## 2 Cutover, pilot and guard

The release verified the deployed r3 file hashes. The switch signalled the task-owned r2 trial worker identified by the bound command and PID descriptor. The old trial exited 143. The r3 trial exited 0 for shard 00008 with three matching files and the owner mount intact. Across 2,024,028,730 B, average write throughput was **30.62 MB/s** and read-back throughput was **43.14 MB/s**. The full run then started at 2026-12-02T00:03:15+08:00 and exited 0. [C01][C02][C03][C04][C05][C06][C07][C08]

The audit records **2,737 checks**, including 5 waits and 0 cap reductions. It has 5,468 observations of an allowed late controller. The recorded peaks respect the 48 MiB/s ceiling. [C12][C13][C19]

## 3 nuPlan status under the conditional release

142 retains eleven accepted nuPlan batches. The new receiver and recovery binding were deployed and their digests verified. The bound seed mark at 2026-12-02T03:06:22+08:00 returned `active`. nuPlan is waiting for the normal-completion gate. [C01][C14][C15][C21]

## 4 Execution evidence

The scope scan records archived remote requests and their receipt times. The evidence table lists the premise and tool files used in this report. [C16][C17][C18]

| Claim | Role | File | Supports |
| --- | --- | --- | --- |
| C01 | Premise | [SUPPLEMENT_12_CL722_R3_RELEASE.md](<D:/Codex/2026-10-23/task-5/cl858_handoff_wayformer_review_4/gate_cl722_s11/SUPPLEMENT_12_CL722_R3_RELEASE.md>) | Release scope and exact stage/switch/full and mark gates |
| C02 | Premise | [241_supp12_preflight_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_supp12_preflight_stdout.txt>) | 241 account, pidfd, owner mount and free space |
| C03 | Premise | [241_stage_r3_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_stage_r3_stdout.txt>) | Live stage read-back digests |
| C04 | Premise | [241_switch_trial_r3_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_switch_trial_r3_stdout.txt>) | The signal target and r3 trial launch |
| C05 | Premise | [241_trial_r3_status03_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_trial_r3_status03_stdout.txt>) | r2 exit and r3 trial exit, mount and three pilot proofs |
| C06 | Premise | [womd_trial_metrics_r3.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_trial_metrics_r3.json>) | Measured pilot rates |
| C07 | Premise | [241_launch_full_r3_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_launch_full_r3_stdout.txt>) | Full launch |
| C08 | Premise | [241_final_r3_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/241_final_r3_stdout.txt>) | Both phase exit codes and NAS and runtime receipt read-back |
| C09 | Premise | [MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json>) | PC copy of the same landing certificate |
| C10 | Premise | [womd_verified_journal.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_verified_journal.jsonl>) | All per-file receipt digests [C10] |
| C11 | Premise | [womd_source_manifest.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_source_manifest.json>) | Source per-file reference |
| C12 | Premise | [womd_job_classifications_r3.jsonl](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_job_classifications_r3.jsonl>) | Every trial and full classification observation [C12] |
| C13 | Premise | [womd_job_classifications_summary.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_job_classifications_summary.json>) | Classifications and cap aggregate |
| C14 | Premise | [142_stage_r3_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/142_stage_r3_stdout.txt>) | Receiver and recovery binding read-back |
| C15 | Premise | [142_supp12_closeout_mark_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/142_supp12_closeout_mark_stdout.txt>) | Latest bound Wayformer mark |
| C16 | Tool | [supp12_command_scope.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/supp12_command_scope.txt>) | Exact command and receipt scope |
| C17 | Tool | [validate_womd_r3.py](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/validate_womd_r3.py>) | Local validation |
| C18 | Tool | [fetch_womd_final_r3_241.sh](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/fetch_womd_final_r3_241.sh>) | Final read-only source of the raw receipt |
| C19 | Tool | [womd_owner_mount_241_r3.py](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_owner_mount_241_r3.py>) | Deployed classification and transport source |
| C20 | Premise | [womd_landing_summary.json](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/womd_landing_summary.json>) | Reconciled landing totals and digests |
| C21 | Premise | [142_completed_readback_stdout.txt](<D:/Codex/2026-10-23/task-5/cl722_mtr_trial_dispatch/records/supp11_20261201/142_completed_readback_stdout.txt>) | Supplement 11 verified nuPlan receipts |

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl722_s11\SUPPLEMENT_12_CL722_R3_RELEASE.md | 8be987fec36cc2ad3b4d52a6311a07cfaa810126e4a8aa7c38e0da09c7200994
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_supp12_preflight_stdout.txt | 34c2868dc68d0881169f880461e766accc759f15d113ef75c65d660f58e10a55
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_stage_r3_stdout.txt | e3b7cd74787f13ab3d79e83b5939325dfb25782877a2e0e2327da651bac8b0ab
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_switch_trial_r3_stdout.txt | 9fa6be4084ddfbb452380c235f304cd0226408d2337b6010b12553a150871e69
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_trial_r3_status03_stdout.txt | ce09bfe1070206bbb86c5674ac8e2a48696b5b8f49d1c6469b406ccf3d1fe6be
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_trial_metrics_r3.json | d11b740fe0882b969e0bb3a6271a85620a6153ce73153b82db7c433130def200
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_launch_full_r3_stdout.txt | 3bdcb23b7ea8f049772b6f1bb637275ac3007302fb7b9a7a4cc6e3f6cffe2594
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\241_final_r3_stdout.txt | f0d9162b8a7e185e49408ee179c3e20549d71be4da64d01057f1da8d5e19698e
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\MTR_WOMD_LZF_V1_LANDING_CERTIFICATE.json | 34f9cc0f86a6a6672b8a2b79971a9eecb97ab44f793d8cad4414bc17a89a0c0a
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_verified_journal.jsonl | 8b6db1e2d7b28a703a8cb46e05a62cdc185cab16906fac81a9ab98b593aebaf8
C11 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_source_manifest.json | da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1
C12 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_job_classifications_r3.jsonl | f00d0404fa6aea457d951c37aa2ebba4a30fd1f6cebfa0bcd00a7f1fb51b75e1
C13 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_job_classifications_summary.json | 22a98b3a04bea71755e110019530f92fe899d8fdfc7664dae404473c6ab7815f
C14 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\142_stage_r3_stdout.txt | 00816ffda3cb1dbcea858da16f583b5f258832479c5bc7e6954e61749b606d98
C15 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\142_supp12_closeout_mark_stdout.txt | 61b71cb2a22c7a61bc57a3795bfbbe74e0fbf6d59fdd66df26b5f253e3e107c7
C16 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\supp12_command_scope.txt | 6e56af9eb4f5b621a51bcd1771305af1da6cefe976de48a9adde8348638172b0
C17 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\validate_womd_r3.py | 49cbdbc0a61be29fd5dc4dd4b1e2f8583ba2c4e02528a3a61e3707d569861dc3
C18 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\fetch_womd_final_r3_241.sh | 5f46c6f82778657980422d0cf6dcc7bfea7fd7b999ca7e5a5a5cb3e31b4511a3
C19 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_owner_mount_241_r3.py | fac8dfd06f73d235fcfbf5342f9791023cdfd2efb1cb1152528616f534ace3b8
C20 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\womd_landing_summary.json | 8a71b64e31f2d804b5afbea9fed345764835c9f5f3849f72f93b0fd7d1cb9221
C21 | sha | T5\cl722_mtr_trial_dispatch\records\supp11_20261201\142_completed_readback_stdout.txt | f9acc4a0fff3060ed9596b7e0ab793d10f90a80c883a65f28710d3e5bfdad2f7
```
