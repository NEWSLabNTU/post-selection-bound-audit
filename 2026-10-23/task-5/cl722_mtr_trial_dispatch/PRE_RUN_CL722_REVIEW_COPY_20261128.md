# CL722 Phase A review copy during the verified-chunk relay

Tier 2 - the eventual run will share host 142 with a formal Wayformer seed. A separately authorized B-stage release and the runtime GPU and input guards protect the reviewed interval.
Action: none
This review copy contains the script and acceptance material available while the Phase A relay is active. The completed input binding and optional smoke remain pending. [C01][C02][C03]

## 1. Preflight and environment

The already gated stop record supplies the individual S1–S8 readbacks. Its read-only receipts locate `formal-s20261008-v1` on GPU 1 at PID 1040823, the dedicated per-step timing file, and the empty GPU 0 MIG instance with 40,443 MiB. It also records the operator preparation result. Both prepared CUDA extensions imported on CPU; the source manifest still matched all 187 files after the build. Later receiver receipt 0052 observed that same GPU 1 PID during recovery. [C01][C04]

The revised 243 read-only shape scan visited all 15,772 HDF5 groups and finished within the raised 1,200-second cap. It read field shapes and types, with no dataset-value reads. Its largest numeric collate payload per sample was 1,957,464 bytes at 768 polylines and 753,240 bytes at 256 polylines. [C05]

| Segment | Batch | Collated bytes per batch | Shared tensor queue bound | Host tensor bound |
|---|---:|---:|---:|---:|
| R1 | 256 | 501,110,784 | 8,017,772,544 | 17,037,766,656 |
| R2 | 128 | 250,555,392 | 4,008,886,272 | 8,518,883,328 |
| R3 | 256 | 192,829,440 | 3,085,271,040 | 9,022,451,712 |

The queue calculation uses eight workers with two prefetched batches each. The host calculation also includes the worker raw-record and collator buffers and two main-process buffers. It models numeric tensor buffers. The reference readback showed 267,241,525,248 bytes free in `/dev/shm` and 498,774,380,544 bytes of available RAM. The script rereads resources before a worker segment. [C06][C07]

## 2. Transfer and recovery evidence

The host-key ruling was applied without editing any trust store. The first relay revision using the existing ED25519 pin reached its own 150-second stream cap while receiving chunk zero. At that stop, 142 recorded 76,546,048 bytes in the owned destination inode and zero certified chunks. Relay r3 preserved the owner token and the three-attempt bound. It raised the endpoint cap to 1,200 seconds and enabled SSH compression. All six repeated acceptance checks passed. [C02][C04][C08][C09]

At the local progress snapshot, six 256 MiB chunks had matching source, in-memory relay and persisted 142 digests. The ledger certified 1,610,612,736 of the 31,027,076,844 planned bytes. The median certified chunk rate was about 2.09 MiB/s. The final whole-file hashes were pending at this snapshot. The full live ledger retains progress and both earlier stops. One independent 142 SSH progress probe timed out with rc 255. Relay monitoring continued through the local ledger. [C03][C10]

## 3. Candidate launch and checks

The frozen local binding lists the acceptance plan, the candidate drivers and the checker. Each script is available in this task directory and its exact SHA-256 is recorded in that binding. The local Python syntax and synthetic acceptance run passed. The GPU allocator, synchronized GPU events and native call observer remain live-run checks. The small optional smoke was not run. [C07][C11][C12]

The guarded launcher is `trial_segment.sh`. Per-segment arguments, training step observations, the R4/R5 throughput boundaries, R6 occupancy and R7 pairing are specified in the acceptance plan. A receiver-side input plan is constructed after the transfer ledger contains both whole-file receipts and is then bound to the reviewed launch. The separate B-stage release remains required for R1–R5. [C07][C12]

## 4. Premises and command scope

The execution window starts with the host-key ruling receipt. The earlier stop report binds established readbacks and the existing receiver path. Current premises are the accepted ruling (scope), returned metadata and resource output (memory counts), task-local script and acceptance hashes (review), and the relay ledger and 142 receipts (observed state). The command scan uses the Codex tool record and names the remote scopes as 243's two training files, 142's own task directory, and the previously authorized formal Wayformer status reads. The current relay has no remote delete, move, explicit process signal, trust-store mutation or additional host. No GPU trial, checkpoint read, validation data or protected split was used. [C01][C02][C03][C07][C08]

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_RELAY_243_HOST_KEY_20261128.md | def1a319cbf015e108d7bc7b7f59863f0a6d7104085a4c554ee3080132d0f73a
C02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_RELAY_HOST_KEY.md | bdcd11193caf28f45f78554a641d745281951c292fe0833f43e02111383ef364
C03 | output | T5\cl722_mtr_trial_dispatch\relay_progress_first_review_20261128.json | regex "certified_chunks": 6 | exactly 1
C04 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0052_10.2.15.142\stdout.txt | regex bytes=76546048 inode=67174762 links=2 | exactly 2
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3103_10.4.42.243\stdout.txt | regex MAX_TENSOR_BYTES_PER_RECORD \{"256": 753240, "768": 1957464\} | exactly 1
C06 | output | T5\cl722_mtr_trial_dispatch\memory_envelope_20261128.json | regex "ram_tensor_bound_bytes": 17037766656 | exactly 1
C07 | sha | T5\cl722_mtr_trial_dispatch\trial_script_binding_20261128.json | f7bb4663c8410042b0cce704a30a0cc5d895bcb19c8097b715df6d278cb2d6e6
C08 | sha | T5\cl722_mtr_trial_dispatch\relay_binding_r3_20261128.json | 0d7d94fc008a45c04a5840c72896c89a22c87cad60948dc166d8a148a67b6664
C09 | output | T5\cl722_mtr_trial_dispatch\relay_acceptance_r3_20261128.txt | regex (?m)^RELAY_ACCEPTANCE_PASS$ | exactly 1
C10 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0053_10.2.15.142\meta.json | regex "rc": 255 | exactly 1
C11 | output | T5\cl722_mtr_trial_dispatch\trial_phase_a_synthetic_output.txt | regex (?m)^TRIAL_PHASE_A_SYNTHETIC_PASS | exactly 1
C12 | output | T5\cl722_mtr_trial_dispatch\ACCEPTANCE_PLAN_CL722_PHASE_A_20261128.md | regex The separate release must identify the script digest | exactly 1
```
