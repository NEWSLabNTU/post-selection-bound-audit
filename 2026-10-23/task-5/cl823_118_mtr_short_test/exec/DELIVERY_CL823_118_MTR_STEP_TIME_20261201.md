# CL823 delivery · Native MTR step timing on 118

Tier 1
Action: none

The bounded run completed 24 steps on RTX 4090 GPU 1. The last 20 steps averaged **368.116 ms compute** and **17.106 ms loader wait**. Peak PyTorch allocation was **18.835 GiB**, with **19.725 GiB reserved**. Post-exit GPU, process and temporary IPC checks passed. [C10][C11][C14][C21][C22]

## 1. Step timing

The test used the unchanged CL722 native training step and ExistingTrainingCache, 768 map polylines, microbatch 64, eight data workers, prefetch 2 and a cyclic 1,024-row lab drive training subset. The retained timing rows use the original zero-based indices 4–23, after four warm-up steps. The time divisions below preserve the reference. [C09][C10][C11][C12][C19] [Original result](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/short_test_118_ssh.txt:59)

| Statistic | Loader wait (ms/step) | Compute (ms/step) |
| --- | --- | --- |
| mean | 17.105851 | 368.116006 |
| p50 | 16.985664 | 368.132042 |
| p90 | 20.908124 | 375.327241 |
| p95 | 21.161582 | 375.452078 |

Mean compute divided by the 64-sample batch is **5.752 ms/sample**. Compute begins after Lightning's device transfer. Loader wait measures the time the training loop spent waiting for the prefetching iterator. The identity read before training and the cycle through the small subset can warm file pages. These are consumer stalls for this run on the lab drive, with physical NAS throughput outside the measurement scope. [C09][C10][C11][C12]

| Raw step index | Loader wait (ms) | Compute (ms) |
| --- | --- | --- |
| 4 | 15.432700 | 376.724021 |
| 5 | 16.734822 | 367.636400 |
| 6 | 13.960011 | 365.886284 |
| 7 | 15.073679 | 369.158514 |
| 8 | 20.906456 | 370.032390 |
| 9 | 17.657472 | 368.081201 |
| 10 | 25.692146 | 373.016166 |
| 11 | 14.519134 | 368.182884 |
| 12 | 14.493655 | 362.078097 |
| 13 | 13.779098 | 371.438358 |
| 14 | 13.973131 | 375.320808 |
| 15 | 17.405682 | 375.385134 |
| 16 | 17.236507 | 363.929737 |
| 17 | 20.454536 | 368.289124 |
| 18 | 20.923131 | 364.659996 |
| 19 | 15.080890 | 363.913221 |
| 20 | 14.170138 | 363.061037 |
| 21 | 17.985986 | 361.999478 |
| 22 | 18.385539 | 362.101913 |
| 23 | 18.252317 | 371.425359 |

[Unrounded step times in seconds](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/steps.tsv) [C20]

## 2. Peak memory and teardown

The allocator's counters span the fit, including warm-up. CUDA reported 25,336,807,424 B (23.597 GiB) of device memory. Nvidia-smi reported 24,564 MiB (23.988 GiB) on the selected card. The percentages below name their denominators. [C10][C11] [PyTorch allocation counter](https://docs.pytorch.org/docs/main/generated/torch.cuda.memory.max_memory_allocated.html) · [PyTorch reservation counter](https://docs.pytorch.org/docs/stable/generated/torch.cuda.memory.max_memory_reserved.html)

| PyTorch peak | Bytes | GiB | % of CUDA total | % of nvidia-smi total |
| --- | --- | --- | --- | --- |
| Allocated to tensors | 20,223,869,440 | 18.835 | 79.82% | 78.52% |
| Reserved by allocator | 21,179,138,048 | 19.725 | 83.59% | 82.23% |

The launch on GPU 1 occurred at 2026-12-01T02:03:08.396911+08:00 (Taipei) with zero computing applications on the target. The supervisor observed CL823 on the selected UUID, took the final GPU readings after the foreground process exited, and checked 9 task PIDs. The final GPU process list, surviving task PID list and task-matched /dev/shm list were each empty. [C05][C06][C10][C14] [Final occupancy and IPC record](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/short_test_118_ssh.txt:53)

## 3. Operator build and 118 entry

The 142 connection read 17 explicitly scoped files for the operators, configuration and fixed model anchor. The build on 118 verified the transferred bytes and reused 81 individually bound Python source files from the local CL820 copy. The saved read settings came from the bound CL722 staging recipe and matched the original reference SHA-256. [C04][C07][C08][C19]

The private environment used the CL820 PyTorch 2.11.0+cu128 and h5py 3.16.0 runtime with Lightning 2.6.6. It reused the installed CUDA 12.8 compiler read-only (Cuda compilation tools, release 12.8, V12.8.93) and built in the CL823 source directory with CUDA hidden. The build completed, both compiled extensions and the native MTR stack imported, and cuobjdump reported the target cubins. The compiler's CUDA visibility warning occurred during the CPU-only build. [C07][C23]

| Operator | sm_89 ELF images | Build log |
| --- | --- | --- |
| knn | 1 | [line 1533](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/build_118_ssh.txt:1533) [C07][C23] |
| attention | 4 | [line 1537](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/build_118_ssh.txt:1537) [C07][C23] |

The generated 118 port changes the task root, lab drive input directory and GPU identity and occupancy guard. The timing, config binding and training call AST matched the 241 reference after normalizing those host-specific parts and their log labels. [C09][C14][C19] [241 to 118 diff](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/supp04_train_241_to_118.diff) · [Per-file copy digests](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/cuda_and_config_source_sha256.tsv)

## 4. Acceptance

The plan and launch manifest were frozen at 2026-12-01T02:02:54.892473+08:00 (Taipei) before the run. Each property's positive case and single-field rejection case passed the fixture checks. [C12][C13][C14] [Fixture output](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/acceptance_fixtures.txt) · [Actual acceptance output](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/acceptance_actual.txt)

| Property | Result | Observed evidence |
| --- | --- | --- |
| P1 | PASS | Equivalent reference training AST, exact helper/config digests and mode 768 / 64 / 8 / 24 / 4 recorded at launch and in the native result. [C09][C10][C14] |
| P2 | PASS | Free RTX 4090 immediately before the run, matching CUDA activity during, and zero task process or IPC names after exit. [C10][C14] |
| P3 | PASS | Persisted and native stdout results agree. Original step indices, time summaries, and peak-memory values validate and can be reproduced from the preserved output. [C10][C11][C14][C20] |
| P4 | PASS | Command-scope inventory matched the two task directories and the approved temporary IPC exception. [C04][C14][C15][C16] |

## 5. First failures and engineering choices

The first read-only preflight call stopped in the Windows adapter because its reused helper looked up the CL820 script with the same name. The separately saved r2 adapter submitted the already bound CL823 bytes through the same SSH transport. [C06][C18] [Raw path and digest diagnosis](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/local_adapter_diagnosis.json) · [Adapter diff](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/remote_io_r1_r2.diff)

The first 142 acquisition attempt was blocked by automatic review, which applied the earlier CL820 source scope. After the owner explicitly authorized the new CL823 file scope, the same read-only command succeeded. The source acquisition record and build verification bind the actual transfer. [C04][C07][C08][C18] [Original local and auto-review outputs](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/local_first_failures.txt) · [142 SSH receipt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/read_build_142_ssh.txt)

## 6. Premises and destructive-command scan

| Class | Source | Dependent statement |
| --- | --- | --- |
| Premise | [DISPATCH_CL823_118_MTR_STEP_TIME_r2.md](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/DISPATCH_CL823_118_MTR_STEP_TIME_r2.md) | Scope, workload, output [C01] |
| Premise | [RULINGS_2026-12-01_0139_118_mtr_short_test.md](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/RULINGS_2026-12-01_0139_118_mtr_short_test.md) | Owner's decision and review responsibilities [C02] |
| Premise | [step0_dispatch.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/step0_dispatch.txt) | Dispatch receipt and source claims [C03] |
| Premise | [OWNER_CLARIFICATIONS.md](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/OWNER_CLARIFICATIONS.md) | 142 read and IPC authorization [C04] |
| Premise | [step1_nvidia_smi.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/step1_nvidia_smi.txt) | First host command and GPU occupancy [C05] |
| Premise | [preflight_118.json](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/preflight_118.json) | GPU identities, mount, absent task root [C06] |
| Premise | [build_118_ssh.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/build_118_ssh.txt) | PyTorch/CUDA identity, operators, CPU import and build boundary [C07] |
| Premise | [cuda_and_config_source_sha256.tsv](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/cuda_and_config_source_sha256.tsv) | 142 acquisition and 118 readback identity [C08] |
| Premise | [supp04_train_241_to_118.diff](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/supp04_train_241_to_118.diff) | Allowed entry differences [C09] |
| Premise | [short_test_118_ssh.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/short_test_118_ssh.txt) | Launch, measures, GPU and IPC closeout [C10] |
| Premise | [checked_result.json](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/checked_result.json) | Exact raw values and recomputation [C11] |
| Premise | [ACCEPTANCE_PLAN.md](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/ACCEPTANCE_PLAN.md) | Pre-run tests and evidence limits [C12] |
| Premise | [frozen_run.json](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/frozen_run.json) | Time and digest of launch inputs before execution [C13] |
| Premise | [acceptance_actual.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/acceptance_actual.txt) | Observed P1–P4 results [C14] |
| Background | [GATE_CL820_LABDRIVE_LOADER.md](/D:/Codex/2026-10-23/task-5/cl820_labdrive_loader/GATE_CL820_LABDRIVE_LOADER.md) | Prior supply estimate [C03] |
| Tool | [codex_session_scan.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/codex_session_scan.txt) | Session inputs, SSH record ranges and quantified scope [C15] |
| Tool | [scope_inventory.json](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/scope_inventory.json) | Explicit write targets consumed by P4 [C16] |
| Tool | [script_sha256.tsv](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/script_sha256.tsv) | Paths and actual script digests [C17] |
| Background | [local_first_failures.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/local_first_failures.txt) | Original local adapter and review outputs [C18] |
| Premise | [prepare_inputs.txt](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/prepare_inputs.txt) | Original configuration, helper and subset bindings [C19] |

The preflight confirmed that the CL823 directory was absent before its exclusive creation. The scan covers the user's dispatch marker through the recorded Codex snapshot, with separate 118 and 142 SSH line ranges and recorded times. The command and declared-effect scan produced an empty unexpected-effects list. The runtime scope review also checked the dependency-cache paths and the supervisor's signal handling for the session it started. Dependency-install system calls are outside the scan coverage. [C06][C15][C16] [Raw scan](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/codex_session_scan.txt)

## 7. Exact script identities

The local script ledger includes the produced 118 entry, original 241 entry, original CL722 timing and loader helpers, all CL823 wrappers and verification scripts, and the reviewer gate. The owner assigned determinism acceptance to the Wayformer review session and the cross-hardware seed decision and disclosure to the MTR review session. [C02][C17] [Script paths and SHA-256](/D:/Codex/2026-10-23/task-5/cl823_118_mtr_short_test/exec/records/script_sha256.tsv)

```claims
C01 | sha | cl823_118_mtr_short_test\DISPATCH_CL823_118_MTR_STEP_TIME_r2.md | e1ea3d59307518fc900de4c4c9b137e1cb3ace37ec2a7be0e77ffe20059a88cd
C02 | sha | cl823_118_mtr_short_test\RULINGS_2026-12-01_0139_118_mtr_short_test.md | 399f381e3185e86469d23abd736e14641a0d7d64acdeb9f608d97684a1bd3194
C03 | sha | cl823_118_mtr_short_test\exec\records\step0_dispatch.txt | 5b5fd53f746c9329ef5c1a6a32cb611ce7291f999b27cd60ae3f977c41507e78
C04 | sha | cl823_118_mtr_short_test\exec\OWNER_CLARIFICATIONS.md | 795381521e8e6cd3dbb6d27347d3e8ea135ac52158d8abf960e123771108646e
C05 | sha | cl823_118_mtr_short_test\exec\records\step1_nvidia_smi.txt | ba553cda49432b5779ffea1398955e85f4e84c1fba00522cfa3042b030181b7f
C06 | sha | cl823_118_mtr_short_test\exec\records\preflight_118.json | 343c1b4ab263084dd2ffb8bf3e8020f3ee97ca658e9c4eeccc680dea33c7942b
C07 | sha | cl823_118_mtr_short_test\exec\records\build_118_ssh.txt | 4bc5bb10602197627dbec4b70e1ed8d8e9a116117460e959733ac0abc1b9c33e
C08 | sha | cl823_118_mtr_short_test\exec\records\cuda_and_config_source_sha256.tsv | eb466e3243de33524646aaab20f1a8427372d9090b009932c264d4afb8c99a12
C09 | sha | cl823_118_mtr_short_test\exec\records\supp04_train_241_to_118.diff | 93e0f1cf3b91ccf2b99eb008f448f840646c79046720e11b577b84a041e4c8a7
C10 | sha | cl823_118_mtr_short_test\exec\records\short_test_118_ssh.txt | d20705322d2d395b938b8febcb8d5e6d1753ce59124a91dabde9b665af83b6ed
C11 | sha | cl823_118_mtr_short_test\exec\records\checked_result.json | 086b0f1f4053eafdef5e4bb574b538ff12d368737696d8289f696a154a6fbde0
C12 | sha | cl823_118_mtr_short_test\exec\ACCEPTANCE_PLAN.md | c882b192fa182aebdcae18d22e730d164c598c7b134719994c9fb8ca8864ee7d
C13 | sha | cl823_118_mtr_short_test\exec\records\frozen_run.json | f6cba7276fe7e36d1ac878a9b25415caebc53a65606f1366bf878f68d43bc4fc
C14 | sha | cl823_118_mtr_short_test\exec\records\acceptance_actual.txt | b625b1704dc7b17d2dd5a7ddf12272f1bd87d43ca672e63ec58425dafe9a786e
C15 | sha | cl823_118_mtr_short_test\exec\records\codex_session_scan.txt | 6e2b5982f30c70dbe15d04103eacaa5ddeb58b9b6fdf952681fd7734779fb28c
C16 | sha | cl823_118_mtr_short_test\exec\records\scope_inventory.json | b60d7f7f491fd73d5ba017522ebe1cabb3ef4ba41e405dc6a54db9186a62deb5
C17 | sha | cl823_118_mtr_short_test\exec\records\script_sha256.tsv | 4ca4a774c18096496e2ecb1bd1b67a896d9ac0bebff23b685918827e61644e95
C18 | sha | cl823_118_mtr_short_test\exec\records\local_first_failures.txt | 450a6a46ad3f42898121d10569b98ac4bb814e520473c9541118c683f8774bd8
C19 | sha | cl823_118_mtr_short_test\exec\records\prepare_inputs.txt | cf5f44667ca2f5e7f0f23b6ce4d1bcb2b2b719d0174102030387e9f62ce95911
C20 | sha | cl823_118_mtr_short_test\exec\records\steps.tsv | 67822628316235a34af57906f76dc7407cc5c2e294ec1655a155acf0e75de159
C21 | output | cl823_118_mtr_short_test\exec\records\acceptance_actual.txt | regex ^RESULT: PASS \(actual\)$ | exactly 1
C22 | output | cl823_118_mtr_short_test\exec\records\short_test_118_ssh.txt | regex ^SSH_EXIT=0$ | exactly 1
C23 | output | cl823_118_mtr_short_test\exec\records\build_118_ssh.txt | regex "event": "cuda_images" | exactly 2
```
