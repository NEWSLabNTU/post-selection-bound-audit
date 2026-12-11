# CL722 Phase A relay host-key refusal

Tier 2 - the relay writes the shared training host. A hard-stop ledger and receiver-owned empty file preserve the disposition so the transfer can be resumed safely with the correct trust binding.
Action: none
Scope: the two successful preflight retries, operator preparation on 142, and the single failed live relay attempt under transfer ruling r2. [C01][C02][C03][C04][C05]

## 1. Disposition

The owner explicitly authorized the exact two source files and 142 task destination in chat. An earlier auto-review declined process creation before that confirmation. The renewed approval granted process creation, and the relay ran once. Its sender stopped during strict host-key verification at 243 on chunk zero. The ledger records `Host key verification failed`, `retryable: false`, and a hard stop. No chunk was certified. [C05][C06]

142 receipt 0050 independently confirms that `0.h5` and its ownership anchor each report zero bytes and share inode 67174762. The receiver created the transfer-owned inode before its first read and received no payload from the sender. `file_list.pkl` and its ownership anchor are absent. The relay process exited, both SSH subprocesses were joined, and the task has no GPU occupation at the check. The 142 GPU process in the readback is Wayformer PID 1040823 on GPU 1. [C05][C07]

## 2. Host-key diagnosis and recovery requested

The relay inherited the original wrapper's explicit per-wrapper `UserKnownHostsFile` for 243. That file is absent in this checkout. Local `ssh -G` gave the same host, explicit key-file path, and strict-verification setting for both the wrapper form and relay form. It did not establish why the earlier wrapper connection succeeded. [C08]

The workstation's standard user SSH trust store exists and already contains three pins for the exact 243 IP. The ED25519 fingerprint is `SHA256:byleXj0cb66aHD3OHjb/lQ181pSSKDxVNyxCYEQv2gc`. This was obtained offline from the pre-existing entry with `ssh-keygen -F` and `ssh-keygen -l`. Neither the missing file nor any trust store was changed. [C09]

Request disposition under v4 A6 to bind a new relay script revision to that pre-existing pinned ED25519 key, with strict verification and both approved hosts and paths retained. The recovery should keep the existing ownership token and append the authorization and new script digest to its ledger. No chunk needs to be rewritten because the first receiver file is empty. No further sender connection or trust change was attempted. [C05][C07][C09][C10]

## 3. Completed Phase A checks

| Dispatch item | Observed and record |
|---|---|
| S1 | On 142 at 16:56, `formal-s20261008-v1` remained `running` on GPU 1, PID 1040823. Its most recent status line was the epoch 10 record. The distinct per-step timing path for R7 and the launch-bound config were identified. [C11] |
| S2 | GPU 0's MIG UUID is `MIG-1f985427-c4d5-5325-8248-9d6294931ce8`, observed idle and showing 40,443 MiB total. [C03] |
| S3 | The live daemon was PID 365346 and its deployed source digest matched the local copy. Both tested persistent probe locations were absent. The local watcher source explains that it sends the exact locally hashed probe over SSH stdin. The previous probe result's short digest matches the local probe's digest prefix. [C03][C12][C13][C14] |
| S4 | At the first 142 read, `/tmp3` free was 3,512,316,170,240 B, `/dev/shm` free was 267,241,525,248 B, root free was 45,003,374,592 B, and `MemAvailable` was 487,084,356 kB. [C03] |
| S5 | All 14 captured source digests matched the historical deployed references or LF-normalized local source, as applicable. [C15] |
| S6 | KNN and attention were absent from the deployed package location. A new task-local copy was built with CUDA 12.8 and PyTorch 2.11.0+cu128, with GPU visibility disabled. Both extensions imported. The job exited 0 at 17:03:42 with 187 copied source inputs matching the source manifest after compilation. [C03][C04] |
| S7 | On 243, both input lengths and both SHA-256 digests match the build receipt. [C16] |
| S8 | The 243/142 IP route lookups succeeded. The 243 account had no direct peer trust file, client agent or readable configured identity file in the targeted probe. The ruling approved a relay through the PC. End-to-end relay remains blocked by the local 243 trust binding. [C01][C03][C05][C17] |

## 4. Acceptance, pending work and scan scope

Relay P1–P6 were bound before the first stand-in run. The first run stopped during the hard-link positive fixture because Windows returned permission denied. The fresh fixture run was formally approved for the hard-link operation and used copies of all three scripts with identical SHA-256 values. It passed all six rows. The first run, retry reason, and passing output are retained. The live failure is separately recorded by the relay ledger. [C05][C18][C19]

The independent 243 HDF5 shape/dtype scan was already in progress when the relay stopped. It reached its own 240-second wall cap in receipt 3102 with remote return code 124 and issued no shape or tensor-byte result. It was not retried. The shared-memory and RAM estimates, full 142 input hashes, R1–R7 pre-run package and native-step acceptance, and optional smoke remain pending. No Phase B measure was started. Draft timing, training-cache and training-observer code is present locally and has not been run. [C20][C21]

The command scan covers the Codex tool record from delivery of the SSH-permission ruling to the relay stop, with the two wrapper log domains and the task-local transfer ledger. It includes formal permission for the two retries, 142 status/config follow-up, 243 peer-trust lookup, 142 operator preparation and readbacks, the local hard-link stand-in, the approved relay after the owner confirmed the exact payload, an independent read-only 243 metadata scan, and the final 142 residual-file readback. No delete, move, explicit process signal, host-key edit or alternative network connection was issued. The compilation had a bounded wall time and is terminal. The relay's 142 writes were confined to its task root. [C04][C05][C07]

Premises are the dispatch and rulings (scope), fresh receipts 0044–0050 and 3100–3102 (checks and observed state), the prepared source comparison output, relay code/binding and acceptance results (provisional transfer readiness), the relay ledger (live failure), and the two offline SSH diagnostics (trust cause and available pin). Wrapper programs and local checker files are tools. The two initial failed preflight receipts remain historical. The full received product pair, its verification receipt, Phase B measurements and protected sets are absent or unread.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_TRANSFER_ROUTE_r2.md | f9a49995e74705c32053619940af43f149c55fb43f27f2b8f999295d3096cc13
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_STEP1_SSH_PERMISSION.md | d8fd4f77fbc100894cd84c3b4d80a48862d1383d04372e5485e86d04d86090ec
C03 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0044_10.2.15.142\stdout.txt | regex 1MiB / 40443MiB | exactly 1
C04 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0049_10.2.15.142\stdout.txt | regex (?m)^OPS_PREPARED$ | exactly 1
C05 | sha | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | cddd7c6c396ec17c87e707db0118cd27d625fcbe1a57690100febaa5c4d2ca7b
C06 | output | T5\cl722_mtr_trial_dispatch\relay_ledger_20261128.jsonl | regex Host key verification failed | exactly 2
C07 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0050_10.2.15.142\stdout.txt | regex bytes=0 inode=67174762 links=2 | exactly 2
C08 | sha | T5\cl722_mtr_trial_dispatch\relay_host_config_output_20261128.txt | 4a9123bfbe093d7a4b10cbc5ef1f9dc9621421d45b457917b2f1c0a02377b902
C09 | sha | T5\cl722_mtr_trial_dispatch\check_243_known_host_pins_output.txt | ea6f5fd796d69fdab10b13a79cc92519147456abe906685c57219a2eacb91310
C10 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0045_10.2.15.142\stdout.txt | regex ACTIVE formal-s20261008-v1 1040823 running gpu1 | exactly 1
C12 | output | T5\cl471_wayformer_training\remote\watch_v5_4.py | regex f\.write\(probe\) | exactly 1
C13 | sha | T5\cl471_wayformer_training\remote\watch_probe_v5_3.py | ad0662e95a45e71bbbbd074c0678a114c5c91ce29d82bb7f3ad5a8b785a212d8
C14 | output | T5\cl471_wayformer_training\records\codex_status_once_20261128_01.log | regex ad0662e95a45e71b | exactly 1
C15 | output | T5\cl722_mtr_trial_dispatch\check_142_source_output.txt | regex matches expected=14 observed=14 | exactly 1
C16 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3100_10.4.42.243\stdout.txt | regex (?m)^[0-9a-f]{64}  /mnt/disk1/thsxw/cl680_mtr_pilot/a/out/ | exactly 2
C17 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3101_10.4.42.243\stdout.txt | regex CLIENT_AGENT absent | exactly 1
C18 | output | T5\cl722_mtr_trial_dispatch\relay_acceptance_20261128.txt | regex WinError 5 | exactly 1
C19 | output | T5\cl722_mtr_trial_dispatch\relay_local_selfcheck_e1\selfcheck_output.txt | regex (?m)^RELAY_ACCEPTANCE_PASS$ | exactly 1
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3102_10.4.42.243\meta.json | regex "rc": 124 | exactly 1
C21 | sha | T5\cl722_mtr_trial_dispatch\metadata_243_training.sh | 0ad8041aa584120db2ecac22f877dafaff35878923ab0166ca0ceb6c5ce6a85e
```
