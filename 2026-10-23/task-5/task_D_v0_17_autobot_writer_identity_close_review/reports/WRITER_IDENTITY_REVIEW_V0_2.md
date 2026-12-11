# New AutoBot HELD writer identity and close-readiness review (v0.2)

## Scope and outcome

This was a local, read-only review. No server connection, ledger/API call, HELD close, H5 write, code change, or Wayformer run occurred.

The new AutoBot writer has a genuine, independently recorded process identity:

- writer PID `896691`;
- `/proc/<pid>/stat` field 22 `629270064`;
- controller PID `896652`, field 22 `629269915` (not substituted for the writer).

The v1.2 `close-held` interface can accept the exact writer pair and select `PID_START_IDENTITY_EXITED`. That strong identity mode still runs the same two visibility-limited path-reference scans as the legacy mode. A future live precheck must therefore treat an unreadable writer stat as a stop condition; the stable tree and readable-reference scans are auxiliary evidence, not a complete process census.

Existing records prove the exact direct writer exited after producing and checking the H5. They do not fully prove that no descendant process survived, because the complete executed `process_data_chunk` source and a post-exit process-tree capture are not present in the local delivery. This missing proof is a future on-server preflight item, not permission to connect now.

## Exact writer identity and exit

Two independent files agree:

1. `autobot.writer_parent_identity.json` records PID `896691`, field 22 `629270064`, and argv bound to model `autobot`, token `c7544df5afc64bd6982c8eba301bb34e`, and the exact output root.
2. `autobot.writer_self_identity.json` records the same PID and field 22 from inside the writer, plus writer-script SHA-256 `35b75b8c872b6f252b981a0462761043e3ccfbcc34b4a7d5445bd0ffebe24909`.

`run_gate_only_recovery.py` lines 92-107 start that child with `subprocess.Popen`, immediately record the child PID/field-22, and return only after `process.wait()`. Lines 221-227 then write `autobot.exit.json`; it contains exit code `1`. The controller identity is separately recorded, so the parent was not mistaken for the writer.

This proves the directly launched writer process exited. It does not make assumptions about PID reuse. A future close preflight should decide the recorded identity as follows:

- `/proc/896691/stat` absent: the recorded process exited;
- field 22 readable and different: the recorded identity exited and the PID was reused;
- field 22 readable and equal: stop because the exact writer is still alive;
- field 22 unreadable: stop; do not treat v1.2 `_proc_start_ticks(...)=None` as exit proof.

## This failure was after H5 production

The morning `before_chunk` failure is not relevant to this run. Here, the writer passed `before_chunk`, created its output, executed preprocessing, wrote H5, reopened H5, counted all identities, wrote `gate_report.json` and `file_list.pkl`, checkpointed actual allocation, then put the reservation into HELD because the original unconditional 8/8 ego-target assertion failed.

Preserved evidence shows:

- H5 SHA-256 `9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80`;
- 292 actual targets and 292 A-frozen expected targets;
- zero missing, unexpected, or duplicate identities;
- HELD actual allocation `200314880` bytes (historical readback; must be remeasured before any future close).

## Patched BaseDataset path and worker semantics

The actual gate report binds the imported `unitraj/datasets/base_dataset.py` to SHA-256:

`c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`

The wrapper sets `load_data_workers=1`, but it does **not** call `BaseDataset.load_data`. Its actual sequence is:

1. construct the model dataset with `__new__`;
2. attach the configuration and cache fields;
3. write the single chunk descriptor;
4. call `ds.process_data_chunk(0)` directly;
5. only after that call returns, reopen and inspect `0.h5` and apply the identity checks.

The E patch changes process-count selection inside `BaseDataset.load_data`; therefore the existence of `Pool(1)` logic in that method is not evidence that this gate run created a pool. On the executed wrapper path, `load_data_workers=1` is a recorded configuration value, but the wrapper bypasses the `load_data` pool construction and calls one chunk directly in the writer process.

The only explicit subprocess in `run_sample_h5_gate.py` is `subprocess.run([git, -C, ..., rev-parse, HEAD], check=True, capture_output=True, text=True)`. It is synchronous and read-only. The later gate report records commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`, which demonstrates that call completed successfully before preprocessing.

No full `base_dataset.py` was retained in the local D/E delivery; only its bound runtime hash and E's worker-selection patch are present. Consequently, the local evidence cannot independently exclude an unrecorded child created inside `process_data_chunk`. The wrapper itself launches no H5 background subprocess, and the direct writer waited until `process_data_chunk` returned and then successfully inspected the complete H5. That is strong synchronous-path evidence, but not an absolute descendant-process census.

## v1.2 close-held behavior

The reviewed v1.2 `cross_stage_ledger.py` SHA-256 is:

`81af76204a029a9087e50259e3514367269a92a02352af6714000d22322e0d8f`

This matches the recorded v1.2 binding used for the production restart. Lines 509-520 select `PID_START_IDENTITY_EXITED` when both writer fields are provided and reject if the current field 22 equals the recorded value.

Strong identity does not bypass scanning. Lines 523-536 always perform two process-reference scans and two allocation snapshots separated by two seconds. As established in v0.16, scans traverse numeric `/proc` entries and inspect readable cmdline/cwd/fd fields, but silently skip unreadable or disappearing entries and expose no completeness flag. Therefore:

- exact writer exit can be the primary evidence;
- the actual synchronous path, two-second stable allocation, and no references in readable fields can be auxiliary evidence;
- unreadable unrelated processes do not become proof of a reference, but the scan cannot be described as complete;
- two-second stability does not prove future stability.

No new token exception is proposed. The old exact 1 GiB HELD exception remains unchanged and does not cover this token.

## Correct Wayformer gate binding

If separately authorized after the new AutoBot token is successfully closed, Wayformer must use the corrected v0.14 checker as the actual gate decision, not merely append a later report. It must bind and verify:

- A 2-second frozen list SHA-256 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`;
- frozen sample SHA-256 `82844a6c52cd994c16edaa3af07e03bc579ed40af1346dde97a16d14e907dbfb`;
- corrected checker SHA-256 `13e2d3d13901505aae986d9041a0bf57f55410b5bb067f239f4a9a81e301a700`;
- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476`;
- runtime BaseDataset SHA-256 `c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3`;
- the newly produced Wayformer H5 hash.

The decision must require:

- exactly 292/292 A-frozen target triples;
- missing, unexpected, and duplicate counts all zero;
- all 7 A-expected ego training targets present exactly once;
- all 8 scene-level `metadata.sdc_id` values mapped to the corresponding canonical ego trajectories.

It must not reinstate the incorrect condition that all eight ego tracks are training targets, and it must state that scene-level sdc mapping is not the independent ego-evaluation entry.

## Exact pending operation scope (not authorized or executed here)

A minimal future approval would cover only:

1. Open a new SSH, run `nvidia-smi`, and read the live v1.2 code/config, ledger, process identity, output tree, and disk state.
2. Require the exact new token/task/component/output binding, state HELD, current actual allocation, root present/non-symlink, and no unexpected unsettled reservations beyond the separately frozen old 1 GiB HELD.
3. Apply the four-way `/proc/896691/stat` decision above. Use the recorded synchronous writer exit as primary historical evidence; require stable two-second tree snapshots and no visible references as auxiliary evidence, without claiming the scan is complete.
4. Invoke `close-held` once for token `c7544df5afc64bd6982c8eba301bb34e` only. On any mismatch or error, stop without retry.
5. Verify `CLOSED_RESIDUAL`, the measured retained/released bytes, event and artifact provenance, and that the existing AutoBot H5 remains unchanged. This is residual accounting, not a training-data commit.
6. Only after that succeeds, run one CPU/worker-1 Wayformer fixed-sample gate with a new task/token/output and the corrected checker bound into the decision path. Stop after its result; no AutoBot rewrite, batch 0002, full H5, training, continuation, or retry.

Any new Wayformer HELD cleanup would require another authorization. This review neither grants nor consumes that authorization.

## Evidence paths

- `task_D_v0_13_stale_socket_restart_and_gate_failure/.../autobot.writer_parent_identity.json`
- `task_D_v0_13_stale_socket_restart_and_gate_failure/.../autobot.writer_self_identity.json`
- `task_D_v0_13_stale_socket_restart_and_gate_failure/.../autobot.exit.json`
- `task_D_v0_12_held_preserving_gate_recovery/code/run_gate_only_recovery.py:92`
- `task_D_v0_12_held_preserving_gate_recovery/code/run_sample_h5_gate.py:72`
- `task_D_v0_12_held_preserving_gate_recovery/code/run_sample_h5_gate.py:76`
- `task_D_v0_12_held_preserving_gate_recovery/code/run_sample_h5_gate.py:82`
- `task_C_v1_2/code/cross_stage_ledger.py:509`
- `task_E/v0_10/patches/base_dataset_explicit_workers.patch`
- `task_D_v0_14_ego_gate_readonly_diagnosis/evidence/READONLY_REASSESSMENT_RESULT.json`
