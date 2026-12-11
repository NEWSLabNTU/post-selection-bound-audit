# CL829 nuPlan 06 launch-review addendum
Tier 1 - Bind the recoverable preparation evidence before a formal resource commitment.
Action: none

**Disposition for independent review: hold seed 06 on shared PC archive capacity.** Target installation and the single-attempt startup procedure are ready for review. The measured D-drive balance cannot cover the existing three-seed WOMD commitment and nuPlan 06 together. Preparation preserved the installed formal configuration, registration, application, receiver and protocol. The accepted target train-flow parse is SSH 1618. SSH 1619 installed the launch script through the CL471 wrapper and read its bytes back. Training and receipt service were not started. [C01][C02][C03][C04][C05][N01]

## Shared D-drive custody

| Quantity | Bytes |
|---|---:|
| Current free, LAPTOP-70AEVA30, 00:18 Taipei | 111,524,884,480 |
| WOMD 06/07/08, zero archived in each formal directory, 120 outstanding | 94,079,826,840 |
| nuPlan 06, zero formal copies, 40 outstanding | 31,359,942,280 |
| Shared minimum free space, counted once | 21,474,836,480 |
| **Shortfall before working files** | **35,389,721,120** |
| Shortfall including one retained partial file and 40 nuPlan receipt records at largest observed overhead | **36,229,910,037** |

Sizing uses 783,998,557 bytes, the largest observed checkpoint in both datasets. The 142 receiver hard-links its retained SSH binary into the archive, so a successful transfer uses one payload allocation. The working scenario includes 783,998,557 bytes for a stranded partial plus 56,190,360 bytes for nuPlan records. Additional WOMD metadata, filesystem allocation overhead, unrelated future consumption and variation in formal checkpoint sizes can increase the deficit. After nuPlan payload and the floor alone, 58,690,105,720 bytes remain against the 94,079,826,840-byte WOMD commitment. Serial WOMD training still retains the earlier checkpoints. Existing eleven nuPlan short copies and two fixture files are already reflected in free space. No additional outstanding archive allocation was quantified in the supplied scope. No files or reservations were released. A reviewer can close capacity with an owner-backed storage allocation or revised custody arrangement covering the combined requirement and working space; a changed receiver binding goes back through target parse. [C03][C04][C06][C07][C08][N01]

## 142 launch and control

At 00:17:15 Taipei the installed config still had the 1618 digest. GPU 1 was the full A100-PCIE-40GB, UUID GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe, PCI 00000001:01:00.0, MIG disabled, empty process list, 40,443 MiB free and zero utilization. The target volume had 2,882,603,507,712 free bytes. There was no active process naming this config, runner directory, output directory, stop file, request or ack. The launcher repeats admission at actual start against the 64 GiB reservation plus 20 GiB floor and the same idle card. The present snapshot does not allocate the card. [C02][C05][C09][N01]

After capacity closure, cross-family review and a seed-specific release, the executor starts the PC service below, checks a fresh successful poll from the scheduled process, and submits the exact local packet using the following command from task-5 in PowerShell. The script rehashes the installed runner before calling its submit mode. [C09][C10][C11][C12][N01]

```powershell
$review = 'cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review'
$python = 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe'
& "$review/start_receiver_after_release.ps1"
Get-ScheduledTaskInfo -TaskName 'CL829-nuPlan-142-20261006-receipts'
Get-Content "$review/receipt_service.jsonl" -Tail 2
& $python -B cl471_wayformer_training/remote/ssh142.py 10.2.15.142 --script "$review/submit_after_release.sh" --timeout 75
```

The exclusive runner directory is /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/runner-cl829-mtr-nuplan-s20261006-a0001. Submit creates it once and detaches the supervisor into its own process session with closed SSH standard streams. Under this directory runner.json and training.json record PID, boot ID and process start ticks; compare all three via the wrapper when reattaching. Runner output goes to runner.log, training streams to stdout.log and stderr.log, admission to admission.json and supervisor return to terminal.json. A missing terminal after a host crash requires reconciliation with the output lineage and processes. An existing runner or output is preserved. [C09][C10][N01]

```sh
/home/thsxw/cl464/venv310/bin/python -I -S -B /tmp3/thsxw_mtr_formal/nuplan_short_20261202_a/entry/entry_launcher.py --mode train --config /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261006/MTR_NUPLAN_S20261006_CANDIDATE.json --config-sha256 91b0e98c012f2f2fd334af7a51227cd1ac95b8175b9fb3fbe83859a840d25a06  # [C17]
```

This is the full root-verifying entry from 1618. The launcher uses the candidate's process environment including GPU UUID, PCI ordering, CUBLAS workspace, seed and MetaDrive/ScenarioNet import paths. The supervisor inherits the wrapper shell environment, relocates HOME, temp and caches into the runner directory, sets OMP/OpenBLAS/MKL to one thread and disables W&B. Under /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261006-a0001, RUN_LINEAGE.jsonl identifies the internal run and branch. The formal terminal is runs/<run_id>/run_end_record.json. Check completed epoch 40, settlement, lineage publications and matching receipts. For an authorized epoch-boundary stop, the registered controlled_stop.json in the seed control directory takes schema cl99-stop-request-v1, run_identity, run_id, branch_id and request_id from the identified run and stop request. No stop request was staged. [C01][C02][C09][N01]

## PC receiver and recovery

The nuPlan execution owner operates the seed-specific Windows scheduled task on LAPTOP-70AEVA30 under the existing signed-in SSH identity. The task runs the named Python 3.9 interpreter with -B and receipt_service.py. It survives a Codex chat or submitting shell exit. It uses an interactive logon token, an at-logon trigger, no execution-time cap, and ignores duplicate starts. This requires the PC awake, the account signed in, and the VPN/SSH route up. Logoff, sleep or reboot can interrupt a 1200 s receipt. At next sign-in the same task polls original remote requests and acks. Registration and operation are future release actions. Handoff to the next operator consists of task name/status, latest receipt_service.jsonl poll, the target runner/lineage, outstanding request and matching receiver record. A requires_attention event calls for operator reconciliation before restarting the same task. [C11][C12][C13][N01]

The polling command uses the CL471 wrapper and poll_06.sh to inspect the installed seed's requests and acks directories; it checks every five seconds during the live SSH call. For a pending ready marker the PC runs the following existing receiver from its bound interpreter. The receiver keeps its ordinary per-request working record under exec/records/pc_archive_one_<request_sha>. PC payload placement is exec/checkpoint_archive/nuplan/20261006. The acknowledgement returns to the seed control directory under acks/<checkpoint>.archive_ack.json. [C01][C11][C13][C14][N01]

```powershell
& $python -B cl829_mtr_formal_training_entry/exec/pc_archive_one.py $absolute142RequestPath $requestSha256
```

The single 1200 s source deadline includes discovery, SSH connection, request binding, transfer, PC full-file and per-tensor verification, durable archive write and return ack. The source polls for ack every five seconds. Across eleven actual short publications the measured target-clock ready-to-ack intervals were 63.40–122.53 s; created-to-ack intervals were 63.42–122.55 s. Concurrent formal WOMD traffic and PC interruptions were not measured by those short receipts. A fresh formal acknowledgement and its latency remain runtime evidence. [C08][C13][C14][C15][N01]

Preserve a partial binary, exclusive receiver record, checkpoint, ready marker, ack and lineage. The service stops for a previously attempted unacknowledged request or a receiver failure; an interrupted poll retries. Inspect the existing binary length and digest, per-tensor record, remote ack, trainer terminal and checkpoint_complete before any recovery. A late ack or saved original alone cannot establish a completed publication. Reconcile the existing verified bytes and publication state under the existing recovery terms. Recovery uses a completed admissible parent and a bound registered reason [C01]. The existing receiver cannot resume a partial transfer by replaying its exclusive directory creation. The service and trainer are independent of the WOMD receiver. [C01][C11][C14][N01]

Script digests are C09–C13; the exact wrapper stage packet is C16. Reviewed evidence includes 1618, live admission, the three-seed WOMD authorization and capacity basis, archive counts and 11 historical dual-host receipts. Formal first step, first formal ack and operating-system task activation remain unobserved. [C02][C03][C04][C05][C08][C15][N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/DISPATCH_CL829_NUPLAN_06_LAUNCH_REVIEW.md | b33e5f6dabcb6f005075ace6bd935af3863457eb54da9184ce8f78ac4d281b4c
C02 | sha | cl471_wayformer_training/remote/ssh142_log/1618_10.2.15.142/stdout.txt | ac1fc2803199a3ed555c0623b0d6ddc4c495def086cf28392b945a9515dd7088
C03 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/capacity.json | ebca48f6b7bbaedc587848c7869d9612466ea24f96a4acd0b9a3d43127cdeeb5
C04 | sha | cl858_handoff_wayformer_review_4/gate_cl829_formal_launch/RELEASE_CL829_WOMD_241_THREE_SEEDS.md | 568c2d55bc8c815b6d46ef301beeaef7e414dec451da2a85acbeb31dcdea562b
C05 | sha | cl471_wayformer_training/remote/ssh142_log/1619_10.2.15.142/stdout.txt | 7d021db3a036d2c862125ced3103a9d3ce90fd265bf66819933ab46db9af5528
C06 | sha | cl858_handoff_wayformer_review_4/gate_cl829_formal_launch/EVIDENCE_CL829_WOMD_241_20261202.md | c83dc445bc35dde075cf45cf9d7fd674c2c637c87d99a08b4093134da9834340
C07 | sha | cl829_mtr_formal_training_entry/exec/formal_preparation_241_20261202/PC_RECEIVER_PREPARATION.json | a7085829942af5f568206686870ea4ad0985d5279da344e64c0180d60e74d38b
C08 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_short_20261202_a/short_results.json | 10ef13b564680ccc749d14e3c53174f6f79f6e9017e0f9806bd8d92a02eaeb94
C09 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/launch_06.py | e34df1454b63a52161270e445bb37c2878b95de028cd0846276353af975442f0
C10 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/submit_after_release.sh | b04293f701aa8304e1855727f38c2ba9efde0979a3803774eb4decd5ed0bfe22
C11 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/receipt_service.py | 7f3b0c53864deac40188a10d08ccb4aa4cae888d52945d9c4fca67db281bbefe
C12 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/start_receiver_after_release.ps1 | 1b92c0ca1ddef4884707eae7e9f83cac54679df9453d16f9352859ba4831e2c9
C13 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/poll_06.sh | db57fd0fe341b7f6b2ba54fa25194f973024114c239d16d2585810db546ba309
C14 | sha | cl829_mtr_formal_training_entry/exec/pc_archive_one.py | 295d1f9befccf5aef1abf0d59523e62965407cdda4b0e4040b02c979b61026f2
C15 | sha | cl471_wayformer_training/remote/ssh142_log/1620_10.2.15.142/stdout.txt | f71012041709ea72b6dc2d997e551f3b3fd5155d6cf715804b90ae9eeb8bfa66
C16 | sha | cl829_mtr_formal_training_entry/exec/records/nuplan_142_formal06_launch_review/stage_observe.sh | 5b93eadd3be4b0d1793a166ef48ea94afc993a505c7bd43ff637e99ada90fa8d
C17 | sha | cl858_handoff_wayformer_review_4/nuplan_142_short/formal_06/MTR_NUPLAN_S20261006_CANDIDATE.json | 91b0e98c012f2f2fd334af7a51227cd1ac95b8175b9fb3fbe83859a840d25a06
N01 | nocode | Capacity inference, operating assumptions, release boundary and operator handoff.
```
