# CL820 delivery · Native MTR loader read speed on 118

Tier 1
Action: read-only

Two cold-start rounds completed across six configurations. The second round began 600.022 seconds after the first round ended. The measurement window ran from 2026-12-01T01:15:59.516951+08:00 to 2026-12-01T01:27:42.026097+08:00 (Taipei). The acceptance check passed. [C08][C10][C22][C23][C24]

## 1. Prerequisites, environment and copies

The dispatch digest and adjacent PASS receipt matched. The Step 0 verifier checked the 13 dispatch assertions and derived the two subset bindings from the CL722 recorded decode arguments and relay readback. The first 118 command was nvidia-smi. The 118 preflight confirmed its hostname and the owner's SSHFS mount. [C01][C02][C04][C21]

The 118 task environment has Python 3.10.12, PyTorch 2.11.0+cu128, h5py 3.16.0 and HDF5 2.0.0. PyTorch and h5py match the recorded 142 deployment versions. The CPU import check reported zero visible CUDA devices and available LZF support. The setup footprint was 7.473 GiB (8,024,248,320 B). The largest sampled install footprint was 10.119 GiB (10,864,967,680 B). The final 118 local task root, with the data copy, used 7.871 GiB (8,451,477,504 B) against the 15 GiB cap. MetaDrive resolved to 0.4.3. ScenarioNet 0.0.1 used the published source revision named by the setup script. The 142 receipt binds distribution versions. [C05][C06][C08] [142 package versions](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/packages_142.tsv)

The extra 142 read retrieved version metadata plus 81 Python source files. The 118 setup recomputed the digest of each file and matched its 142 receipt. The comparison lists both SHA-256 values and the setup log line for each file. [C03][C05][C06][C14] [Per-file source SHA-256 comparison](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/source_hashes_142_118.tsv)

142 streamed the 426,300,738 B HDF5 file and 706,866 B manifest once each to a temporary Windows spool. 118 persisted the copies under /home/thsxw/cl820/sample1024 and /home/thsxw/labdrive_home/cl820_sample1024. Sizes and SHA-256 values matched the CL722 bindings at the Windows relay and for the independent readback of each 118 destination. [C02][C07][C13] [142 streaming receipt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/transfer_142_stderr.txt) · [118 input locations and digests](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/transfer_118_stdout.jsonl)

## 2. Two cold-start rounds

Each loader used eight native workers, 768 polylines, batch size 64, prefetch factor 2 and the deployed collate function. Each consumed 1,024 rows. The dual modes ran concurrent loaders against the same task file. Aggregate rate uses elapsed time between the earliest loader start and the last loader finish. The ms/sample figure is computed at that same aggregate scope. eno1 records the host-wide receive-byte delta over the phase. [C08][C09][C10]

| Round | Target | Order | Loaders | Rows | Wall s | Samples/s | ms/sample | eno1 RX bytes | Raw record |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | local | sequential | 1 | 1024 | 1.960 | 522.57 | 1.914 | 892 | [line 14](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:14) [C08] |
| 1 | local | shuffle | 1 | 1024 | 1.885 | 543.27 | 1.841 | 3,492 | [line 19](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:19) [C08] |
| 1 | lab | sequential | 1 | 1024 | 6.887 | 148.69 | 6.725 | 447,807,635 | [line 24](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:24) [C08] |
| 1 | lab | shuffle | 1 | 1024 | 6.917 | 148.03 | 6.755 | 448,027,181 | [line 31](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:31) [C08] |
| 1 | lab | sequential | 2 | 2048 | 4.357 | 470.03 | 2.128 | 448,498,760 | [line 38](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:38) [C08] |
| 1 | lab | shuffle | 2 | 2048 | 4.406 | 464.82 | 2.151 | 461,680,783 | [line 45](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:45) [C08] |
| 2 | local | sequential | 1 | 1024 | 1.180 | 867.78 | 1.152 | 294 | [line 52](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:52) [C08] |
| 2 | local | shuffle | 1 | 1024 | 1.203 | 851.01 | 1.175 | 262 | [line 57](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:57) [C08] |
| 2 | lab | sequential | 1 | 1024 | 6.335 | 161.65 | 6.186 | 447,909,914 | [line 62](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:62) [C08] |
| 2 | lab | shuffle | 1 | 1024 | 9.007 | 113.68 | 8.796 | 448,034,851 | [line 67](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:67) [C08] |
| 2 | lab | sequential | 2 | 2048 | 4.541 | 450.97 | 2.217 | 447,837,632 | [line 74](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:74) [C08] |
| 2 | lab | shuffle | 2 | 2048 | 4.379 | 467.65 | 2.138 | 448,182,775 | [line 81](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:81) [C08] |

### Per-loader rates in the concurrent modes

Each slot shows samples/s and ms/sample, respectively. The independent start and stop times and worker CPU values are in the phase logs. [C08][C17] [CPU seconds for each worker in every measured phase](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/worker_cpu_seconds.tsv)

| Round | Lab order | Slot 0 | Slot 1 | Start skew ms | Evidence |
| --- | --- | --- | --- | --- | --- |
| 1 | sequential | 235.08 / 4.254 | 235.02 / 4.255 | 0.000 | [C08] |
| 1 | shuffle | 234.70 / 4.261 | 232.41 / 4.303 | 0.026 | [C08] |
| 2 | sequential | 225.49 / 4.435 | 225.51 / 4.434 | 0.000 | [C08] |
| 2 | shuffle | 234.52 / 4.264 | 233.83 / 4.277 | 0.000 | [C08] |

## 3. Client page-cache verification

For each official phase the coordinator advised the kernel to evict the two task files with posix_fadvise DONTNEED, then sampled both files with mincore before releasing the loaders. The HDF5 and manifest each showed zero resident pages in the 118 client cache at the start of every official phase. Timing covered iterator creation through exhaustion. Manifest binding and initialization preceded timing. Native page caching and readahead could develop during timing. [C08][C09][C10][C18] [Per-file mincore readings for every start](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/mincore_before_start.tsv) · [Linux posix_fadvise](https://man7.org/linux/man-pages/man2/posix_fadvise.2.html) · [Linux mincore](https://man7.org/linux/man-pages/man2/mincore.2.html)

The round-1 lab sequential warm replay reused the loader and skipped eviction. The HDF5 file started with 104,078 of 104,078 pages resident. The cold run measured 148.69 samples/s (6.725 ms/sample) and 447,807,635 eno1 RX bytes. The replay measured 884.27 samples/s (1.131 ms/sample) and 535 eno1 RX bytes. The warm replay serves as the cache control. [C08][C18]

The 1,024-row nuPlan training subset is far smaller than the full dataset. Shuffled reads can benefit from readahead, making those rates optimistic. The concurrent loaders opened the same file and could share pages during each phase. Client cache verification covers 118. Storage-side cache residency remains outside the measurement scope. [C03][C08][C09]

## 4. Acceptance

The r4 plan was frozen at 2026-12-01T01:15:43.6714804+08:00 before the first SSH benchmark start. The local fixture receipt records the positive cases and the one-field rejections. The actual check was bound to the frozen input manifest. [C09][C10][C20] [Fixture results](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/acceptance_preflight_r4.txt)

| Property | Result | Observed check |
| --- | --- | --- |
| P1 | PASS | Both files had zero resident pages at all 12 official starts. The warm control demonstrated resident HDF5 pages. [C08][C10][C18] |
| P2 | PASS | The 16 loader readiness records confirmed native DataLoader, class and collate identities, 768 / 64 / 2 / 8, and CPU execution. [C08][C10] |
| P3 | PASS | Each loader completed 1,024 rows in 16 batches. Each shuffled sampler matched its full fixed-seed permutation and differed from sequential order. [C08][C10] |
| P4 | PASS | The four separate destination file readbacks matched their two original CL722 bindings. [C02][C10][C13] |
| P5 | PASS | The recorded command destinations matched the authorized roots and the native temporary IPC exception. The final PID-scoped IPC check observed an empty residual set. [C08][C10][C11][C16] |

After the loaders shut down, the final /dev/shm sweep matched 0 names for 144 task parent and worker PIDs, using the task semaphore prefix and native Torch PID prefixes. Each phase also recorded its own check. [C03][C08][C10] [Final IPC check](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt:84)

## 5. Local preflight corrections

The initial Windows fixture misclassified its positive P5 example because the local checker passed WindowsPath strings into a POSIX comparison. The revised checker serializes the declared remote paths in POSIX form. The validation fields and test cases carry forward. [C12][C19] [First fixture stdout](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/acceptance_preflight.txt) · [Path and source-digest diagnosis](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/local_preflight_diagnosis.jsonl) · [Checker diff](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/acceptance_checker_r1_r2.diff)

The first two relay invocations supplied one short digest apiece and stopped in the local check before SSH. After the owner approved continuing, the verified launcher checked the four bound local files and passed their digests directly into the original relay. The initial benchmark freeze likewise caught a short script digest citation. The r4 plan embeds digests calculated from the saved scripts. [C03][C07][C12][C19][C20] [First raw rejection outputs](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/local_preflight_failures.txt) · [Four-file relay preflight](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/relay_verified_preflight.jsonl) · [Benchmark-plan digest diagnosis](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_plan_binding_diagnosis.jsonl) · [Plan diff](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/acceptance_plan_r3_r4.diff) · [Launcher diff](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_launch_r1_r2.diff)

## 6. Premises and destructive-command scan

| Class | File or observation | Dependent delivery statement |
| --- | --- | --- |
| Premise | [DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md) | §§1–4 scope and metrics [C01] |
| Premise | [step0_dispatch.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/step0_dispatch.txt) | §1 dispatch, receipt, CL722 original bindings [C02] |
| Premise | [OWNER_CLARIFICATIONS.md](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/OWNER_CLARIFICATIONS.md) | §§1, 3, 4 source scope, cold-start and IPC [C03] |
| Premise | [preflight_118.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/preflight_118.txt) | §1 live host, owned mount, free space and target absence [C04] |
| Premise | [source_142_wire.json](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/source_142_wire.json) | §1 original 142 package and Python source identities [C05] |
| Premise | [setup_118_ssh.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/setup_118_ssh.txt) | §1 install, source verification, versions and footprint [C06] |
| Premise | [transfer_142_to_118.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/transfer_142_to_118.txt) | §1 single relay, destination digest evidence [C07] |
| Premise | [benchmark_118_ssh.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_118_ssh.txt) | §§2–4 measured modes, wake gap and IPC [C08] |
| Premise | [ACCEPTANCE_PLAN_r4.md](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/ACCEPTANCE_PLAN_r4.md) | §4 frozen expectations and fixture definitions [C09] |
| Premise | [acceptance_actual.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/acceptance_actual.txt) | §4 observed P1–P5 acceptance [C10] |
| Premise | [transfer_118_stdout.jsonl](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/transfer_118_stdout.jsonl) | §1 independent destination readbacks [C13] |
| Premise | [source_hashes_142_118.tsv](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/source_hashes_142_118.tsv) | §1 per-file two-host SHA comparison [C14] |
| Background | [DELIVERY_CL815_LABDRIVE_SPEED_20261201.md](/D:/Codex/2026-10-23/task-5/cl815_labdrive_speed/exec/DELIVERY_CL815_LABDRIVE_SPEED_20261201.md) | Prior synthetic read framing and CL820 dispatch rationale [C02] |
| Background | [LOCAL_PREFLIGHT_CORRECTIONS.md](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/LOCAL_PREFLIGHT_CORRECTIONS.md) | §5 local revision context [C12] |
| Tool | [codex_session_scan.txt](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/codex_session_scan.txt) | §6 Codex call inventory and original SSH record ranges [C11] |
| Tool | [scope_inventory.json](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/scope_inventory.json) | §4 classified paths supplied to P5 check [C16] |
| Tool | [script_sha256.tsv](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/script_sha256.tsv) | §7 script paths and frozen digests [C15] |

The 118 local root and lab copy target were absent at preflight. The preflight script captured each target's lstat result and the live SSHFS user and source. The session scan indexes the SSH records with their observed times and command line ranges. Its scan range starts at the user's CL820 dispatch marker and ends at the recorded local audit snapshot. [C04][C11]

The raw Codex scan expands the SSH command records and checks destructive tokens in local shell calls. Manual source review covers the Python file destinations, setup cache and temporary directories, the transient Windows spool, and native loader cleanup. On a loader failure the supervisor's cleanup branch is limited to the child session it created. Audit coverage is at the command and declared-effect level. Dependency-install system calls are outside that coverage. [C06][C08][C11][C16] [Raw destructive-command and scope scan](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/codex_session_scan.txt)

## 7. Script identities

The SHA-256 ledger lists the local execution and checking scripts, the unchanged CL722 reader and import helpers, and the delivery gate. The source comparison lists the copied deployment's individual Python files. The frozen launch manifest binds the official benchmark to the r4 plan and fixture receipt. [C14][C15][C20] [Script paths and SHA-256](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/script_sha256.tsv) · [Frozen benchmark input manifest](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/exec/records/benchmark_inputs.json)

```claims
C01 | sha | cl820_labdrive_loader\DISPATCH_CL820_LABDRIVE_REAL_LOADER_118_r2.md | eb7c31dd7e533472d9e62abae115a3797125945f1962f348bf2a2a0e0e4eef04
C02 | sha | cl820_labdrive_loader\exec\records\step0_dispatch.txt | 7ef0a4d7123e1bcc4ca9094a752e7ef0d6edbf8efbc5342b5356cd1638d24f84
C03 | sha | cl820_labdrive_loader\exec\OWNER_CLARIFICATIONS.md | 9d0575771913c05f2c129a6ec949737a6b7e01072406d0de1833d694416c3c33
C04 | sha | cl820_labdrive_loader\exec\records\preflight_118.txt | 7af9b6a09804c15d46629d03f78572413d2144ab1189faef88c220b0f839d3df
C05 | sha | cl820_labdrive_loader\exec\records\source_142_wire.json | 83344ed04b5d7ffb4aeed8938126188df7a72d3f8c120ce89c7f79c14388d103
C06 | sha | cl820_labdrive_loader\exec\records\setup_118_ssh.txt | 612132290d5e656cbd58c1785c10d60ea3166304099f7d0a92ba9f72e503ce01
C07 | sha | cl820_labdrive_loader\exec\records\transfer_142_to_118.txt | 954c167539a3193430f64e86ff11798a0e3e6fdb882302790af831c14a56e807
C08 | sha | cl820_labdrive_loader\exec\records\benchmark_118_ssh.txt | 69765d07bf0922a807411da309226a151753c1695bb43d28df4dfd54d500e99c
C09 | sha | cl820_labdrive_loader\exec\ACCEPTANCE_PLAN_r4.md | d8b9305dd3f4851e48faecbae482ba3731320e4f3c254e3bbc1927b7fc1b7984
C10 | sha | cl820_labdrive_loader\exec\records\acceptance_actual.txt | dcdaacdf521850e90eab94dd307a78b57720528426f01b0a1ee148faac861374
C11 | sha | cl820_labdrive_loader\exec\records\codex_session_scan.txt | aceba828a11e0b4a025d87641383ccb5feb4a0b77b8a7ca6b1a44207f99eede9
C12 | sha | cl820_labdrive_loader\exec\LOCAL_PREFLIGHT_CORRECTIONS.md | 30ac48320243752bcdc428530ee192de7985ed81fb56c5355a8cabb942e99b3c
C13 | sha | cl820_labdrive_loader\exec\records\transfer_118_stdout.jsonl | c9c0b2f6a1df2d1b3df3a6cec39346d8ce6fd987cfe65ecda45869797a0b4ec4
C14 | sha | cl820_labdrive_loader\exec\records\source_hashes_142_118.tsv | 5f82a259d79625ce93562c951ac9577513599d380b1ee301d9898bb03f5375f9
C15 | sha | cl820_labdrive_loader\exec\records\script_sha256.tsv | 267a03a5a503896860f720037ff7ae9f303c107ea770c14efcc9a5d180a8097d
C16 | sha | cl820_labdrive_loader\exec\records\scope_inventory.json | 3045bf374cdfb2087f812bab6f341b488095e24f884cedf8aef51047e4d08750
C17 | sha | cl820_labdrive_loader\exec\records\worker_cpu_seconds.tsv | dc428bedd17bac695a3dca7dff400e020ac9b5eb0afe11f624c1d1141ad44869
C18 | sha | cl820_labdrive_loader\exec\records\mincore_before_start.tsv | be7c0a9cc5bc4f4b0e0c433de34fddcc9008743599db914faaba3f5b5592b335
C19 | sha | cl820_labdrive_loader\exec\records\local_preflight_failures.txt | 8ce52e57c2458a9f291541c878fda88bae6a17734cdab8ec78b56b9a40fb236c
C20 | sha | cl820_labdrive_loader\exec\records\benchmark_inputs.json | 2869f2dec9423dd23584f75cc06dc62be53dbf97156583a068c9e7e55ca0b160
C21 | sha | cl820_labdrive_loader\exec\records\step1_nvidia_smi.txt | 3c491e733f9e707805e3457a86da08334b43118df2b2fcfa1c5d5f7c9114d96b
C22 | output | cl820_labdrive_loader\exec\records\acceptance_actual.txt | regex ^RESULT: PASS \(actual\)$ | exactly 1
C23 | output | cl820_labdrive_loader\exec\records\benchmark_118_ssh.txt | regex "event": "phase_result".*"official": true | exactly 12
C24 | output | cl820_labdrive_loader\exec\records\benchmark_118_ssh.txt | regex ^SSH_EXIT=0$ | exactly 1
```
