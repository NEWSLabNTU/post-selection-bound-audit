# CL722 Supplement 09. Owner mount passed, pilot waiting for a quiet slot

Tier 2 - a premature copy could interfere with the registered work on 241. The pilot uses the bound source manifest and waits for a quiet slot when live job-owned timing is unavailable.
Action: none

## 1 Mount and source

241 confirmed `thsxw@140.112.28.100:/home` at `/home/thsxw/labdrive_home` as `fuse.sshfs`, device `0:90`, with the two expected directories present and 21,197,439,643,648 B available at the write probe. The named destination `mtr_womd_lzf_v1` was created. The 1,600-byte exclusive write, fsync, reopen and SHA-256 comparison passed. The explicitly authorized test file was then removed. These were operations through the owner's existing mount. [C01][C02][C03][C09]

The bound PC source snapshot covers 100 certified WOMD training shards, 300 files, 486,991 records and 207,770,522,588 B. The staged 241 copy uses that manifest and verifies the source certificate for each shard. It streams the training files as bytes and compares both the source stream and mounted readback to the certified file digest. [C04][C05][C08]

## 2 Pilot disposition at 11:31:56 Taipei time

The pilot was started at 11:14:25, wrapper PID 3812457 and worker PID 3812461. After the idle-I/O source check, the worker reported `SUPP09_WOMD_START` and `SUPP09_WAIT_FOR_QUIET_SLOT`. It had zero verified destination files. CL739 PIDs 3780434 and 3806238 remained active at 11:29:31, with both declared live timing paths absent. The pilot is waiting in the background without bulk data I/O until the job guard sees a quiet slot. [C06][C07][C10]

The one-shard timing and all-file hash certificate are pending. The 100-shard entry is gated by the successful pilot exit and its three file receipts. [C08][C10]

## 3 Premises and scope

- **Premise.** The bound Supplement 09, current mount readback and exclusive probe support §1. The 241 stage and process receipts, and the two CL739 timing-path presence checks, support §2. [C01][C02][C03][C04][C06][C07][C10]
- **Tools.** The named 241 wrapper saved raw requests, stdout, stderr and metadata under `records/supp08_09_20261201`. Relevant receipts are 4949, 4951, 4956, 4957, 4971 and 4974. The probe removed its exact temporary name through the destination directory descriptor. Source and mount commands and write scopes were reviewed against both acceptance plans. [C02][C03][C04][C07][C08][C09][C10]
- **Expected later evidence.** The successful pilot, rate estimate, visible per-file proof and landing certificate belong to the completion delivery. NuPlan has a separate replacement-binding stop report. [C08][C11]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\SUPPLEMENT_09_CL722_WOMD_VIA_OWNER_MOUNT.md | 775947007c28f607e49cfc5b9f4d78dd59a7a60aa2425d8b38b79ddf1a417e42
C02 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_stdout.txt | 8d7303f7913297d80e283f1327c860cf93a64f37e79250fc2f3b3083d89b3288
C03 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_mount_probe_stdout.txt | b3279d7f00408d65758a5b8c0e93c4746221c7cd7dbfce4d75e1d4a6ffd45911
C04 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_stage_stdout.txt | c5633d57e7e353f705f4af8f90a19cb72bfd171eb076ef729805fbcb7b427963
C05 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\womd_source_manifest.json | da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1
C06 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_timing_check02_stdout.txt | f44e33bc577ba74b19b539b1422b6daa90567d7fa6994de81327eb4f1fffc5d2
C07 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_trial_start_stdout.txt | c842aafbe78e586c84f6fd0a4c0de10612bd918b28c83de84dd5cc80184601d2
C08 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\ACCEPTANCE_WOMD_TRANSFER.md | ba593cb55115a33d3f52ce9ddd2e7579af8f3d30554fc04c09b9fbc9d652eeb5
C09 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\ACCEPTANCE_PREFLIGHT.md | 3e148ec35713eeaf646cf86f76ccb6db533f01bf7dc1a148c49e7a96313625d5
C10 | sha | T5\cl722_mtr_trial_dispatch\records\supp08_09_20261201\241_trial_check08_stdout.txt | ab273a776c294471b94f3682f8d5f9fa75f9e3bee21b8673031df87d4b5a6f81
C11 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_SUPP08_RELAY_BINDING_20261201.md | e78bd2c2a15da4d7535ffa9dd8bdce00b1400edf68cf907b9445a16a12f4b4b9
```
