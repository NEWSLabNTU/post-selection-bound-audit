# CL722 Phase A step 1 SSH permission denial

Tier 2 - an unverified preflight cannot support a shared-host trial. The two preflights can be run again once the SSH permission issue is resolved and the retry is cleared.
Action: none
Scope: the authorized Phase A resumption under the native-metrics ruling r2 and the two recorded initial SSH attempts. [C01][C02]

## 1. Step 0 and current ruling

1. The ruling r2 matches the received SHA-256, and its adjacent CLAIMS receipt binds that digest and ends in `RESULT: PASS`. The ruling resolves the previous metrics stop and directs the executor to Phase A step 1. [C01][C03][C04][C05]
2. The operative requirement is the deployed native training-step computation on training records, including its internal metrics. R4 and R5 require the full evaluation forward as the primary measurement and a prediction-only figure with a named boundary. Phase B still requires a separate release. [C01][C05]

## 2. Step 1 and stop condition

3. At 16:47:30–16:47:31 UTC+08:00, each established SSH wrapper attempted its host independently. Both SSH subprocesses returned 255 at connection to port 22. Both stdout files are empty. The saved request hashes in the receipts match the pre-send script hashes. The wrapper's `request.txt` is a text serialization, whose raw Windows file hash differs from the submitted script's hash. The `request_sha256` in `meta.json` binds the original request text. [C06][C07][C08][C09][C10][C11][C12][C13][C14][C16][C17]

| Host | Wrapper call | Initial stderr |
|---|---|---|
| 142 | `0043_10.2.15.142` | `ssh: connect to host 10.2.15.142 port 22: Permission denied` [C06][C07] |
| 243 | `3099_10.4.42.243` | `ssh: connect to host 10.4.42.243 port 22: Permission denied` [C08][C09] |

4. **Stopped under v4 A6.** The failure is at connection setup, before any server command or host authentication result. The stderr does not identify which network permission rejected the attempt. No second attempt, route substitution, or elevated invocation was made. [C06][C08][C15]

## 3. Acceptance plan and remaining work

S1–S8 are open. The transfer, environment preparation, acceptance plan for R1–R7 and the native-step property, Phase B scripts, memory estimates, and optional smoke remain pending. No preflight command, input read, transfer, compile, GPU work, or remote write was observed. No Phase B measurement ran. [C10][C11]

To resume, clear the SSH permission issue and authorize the original read-only preflights to be retried through the established wrappers. The original SHA-bound preflight scripts and the first failed receipts are saved. [C06][C08][C12][C13][C14]

## 4. Premises and command scan

Source: Codex tool-call record from receipt of the ruling r2 through this stop, with the two wrappers' raw request, metadata, stdout and stderr records. The submitted shell scripts were statically inspected. Each starts its remote body with `nvidia-smi` and requests read-only checks. Network activity consisted of the two wrapper invocations. The local writes were new task files and normal wrapper receipts. No deletion, rename, process signal or external message was issued. [C06][C08][C12][C13]

| Role | Bound files or evidence |
|---|---|
| Premise for 1–2 | Ruling r2, its adjacent CLAIMS receipt, the dispatch and the v4 discipline. |
| Premise for 3–4 | Pre-send receipt and both complete SSH wrapper receipts, including each recorded request and blank stdout. |
| Tool | The two wrapper programs, the local scripts `preflight_142.sh` and `preflight_243.sh`, and the claims gate. |
| Absent | Current GPU and training state, deployed code digests, resource and transfer checks, artifact digests and remote acceptance evidence. The absent server stdout is documented by the two saved empty files. [C10][C11] |

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP0_NATIVE_METRICS_r2.md | 0fddbafcc11a2f8ca3c8ea3f54fa2102dcb8175096f63152c486080f1b8d00fc
C02 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
C03 | output | T5\cl722_mtr_trial_dispatch\CLAIMS_RULING_CL722_STEP0_NATIVE_METRICS_r2.txt | regex (?m)^RESULT: PASS$ | exactly 1
C04 | output | T5\cl722_mtr_trial_dispatch\CLAIMS_RULING_CL722_STEP0_NATIVE_METRICS_r2.txt | regex (?m)^draft sha256 after fill: 0fddbafcc11a2f8ca3c8ea3f54fa2102dcb8175096f63152c486080f1b8d00fc$ | exactly 1
C05 | output | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP0_NATIVE_METRICS_r2.md | regex Resume Phase A at step 1 of dispatch section 2\. Phase B still waits for a separate release file\. | exactly 1
C06 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0043_10.2.15.142\stderr.txt | 4b29e53fe437b492d0217cffe15fde867a2fcedae45119975c81a6090f828708
C07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0043_10.2.15.142\meta.json | regex "rc": 255 | exactly 1
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3099_10.4.42.243\stderr.txt | ccf63b34ad17d2bf800ea92ca91c44268b38279e4cee78d965f37f5a55073086
C09 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3099_10.4.42.243\meta.json | regex "rc": 255 | exactly 1
C10 | sha | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0043_10.2.15.142\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\3099_10.4.42.243\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C12 | sha | T5\cl722_mtr_trial_dispatch\preflight_142.sh | f41cfae7a0b6b888af9d28335e256a31ab04401bb4a53b819ccf63b20b5d38d8
C13 | sha | T5\cl722_mtr_trial_dispatch\preflight_243.sh | bf30950515923480e0d0fb679b6b0ce40f7ce92a86d01d13bf0db924badffb0f
C14 | line | T5\cl722_mtr_trial_dispatch\preflight_scripts_before_send_20261128.txt | 1 | contains "2026-11-28T16:47:23.4195365+08:00"
C15 | output | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | regex 任何工具、守卫或检查拒绝执行 | exactly 1
C16 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0043_10.2.15.142\meta.json | regex "request_sha256": "f41cfae7a0b6b888af9d28335e256a31ab04401bb4a53b819ccf63b20b5d38d8" | exactly 1
C17 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3099_10.4.42.243\meta.json | regex "request_sha256": "bf30950515923480e0d0fb679b6b0ce40f7ce92a86d01d13bf0db924badffb0f" | exactly 1
```
