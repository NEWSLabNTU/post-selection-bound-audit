# Task D v0.18 — AutoBot HELD close and continuation rehearsal

## Outcome

The one authorized close of the second AutoBot HELD reservation completed successfully. The output H5 was preserved byte-for-byte, the residual allocation was charged, and the unused reservation was released. The isolated continuation integration rehearsal also passed. No Wayformer work, production batch 0002, full H5 generation, or training was started.

Production continuation remains **not authorized**.

## 1. Authorized close result

- Token: `c7544df5afc64bd6982c8eba301bb34e`
- Call count: exactly one; no retry.
- Final state: `CLOSED_RESIDUAL`
- Reserved before close: `1,073,807,360 B`
- Residual charged: `200,314,880 B`
- Released: `873,492,480 B`
- Artifact: `10d63081cf9a4e118d51ec793bedb5a0`
- Artifact source: `HELD_RESIDUAL_COMMIT`
- H5 SHA-256 before/after: `9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80`
- Tree-state SHA-256: `9362fc53fe787418ada797cbf97a2de0e57ad29629f0b7030aaae7732879376e`
- Files modified or deleted by close: `false`
- Worker proof: PID `896691`, start ticks `629270064`, observed PID absent (`PID_START_IDENTITY_EXITED`).

Before closing, the live SQLite database was copied through `sqlite3.Connection.backup` from a read-only connection. Its integrity check passed and its SHA-256 was `7a9733fd892cdae138174103bc5ddf8a5824af10c3e87a46ea99df80bfaa7fbf`. This was not a raw copy of an active main database file.

Preflight also confirmed the v1.2 service file hashes, the H5 hash, two stable two-second tree observations at `200,314,880 B`, no qualifying same-EUID post-writer process candidate, and exactly the two expected unsettled reservations before the close.

After the close, the only unsettled reservation was the original token `973eb53b534e4845af2ae608751484f2`. It remains `HELD`, `actual=0`, `reserved=1,073,741,824 B`, and is still charged in full. It was not changed or broadened.

## 2. Corrected AutoBot gate evidence

The existing AutoBot H5 was reassessed read-only; it was not rebuilt or rewritten.

- Frozen sample: 8 anchors.
- Training target identities: `292/292` against A's frozen list.
- Missing / unexpected / duplicate / unmapped: `0 / 0 / 0 / 0`.
- Expected ego training targets: `7/7` present.
- Scene-level SDC identity mapping: `8/8`.
- A list SHA-256: `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`.
- Corrected checker SHA-256: `13e2d3d13901505aae986d9041a0bf57f55410b5bb067f239f4a9a81e301a700`.

This is evidence only for the frozen eight-anchor AutoBot sample. It does not verify every map or non-target field in shared scenes, does not validate Wayformer preprocessing, and is not the independent ego-evaluation entry. A later common defect, if found, still applies retroactively to existing artifacts.

## 3. Integrated continuation rehearsal

The test used independent SQLite databases, endpoints, output directories, and work directories. It used the unchanged C v1.6 candidate and the shared reservation-sizing function; no C-owned file was modified.

Attempt 1 failed before opening the RPC endpoint because the Unix socket path exceeded the AF_UNIX limit. It performed no production dispatch. The evidence was preserved.

Attempt 2 used a fresh short isolated endpoint and passed both required cases:

1. Pre-close live-backup copy: `PASS_REJECTED_BEFORE_DISPATCH`. The second unresolved HELD caused rejection before any dispatcher call.
2. Post-close live-backup copy: `PASS_DISPATCH_BOUNDARY_REACHED_HARD_STOPPED`. Admission reached a mock dispatch boundary only. The mock explicitly recorded `production_submit=false`.

The post-close boundary calculation bound:

- next batch: `train-s02-batch-0002`;
- 24 recordings, 3,622 anchors, 37,291 targets;
- logical estimate: `12,736,654,848 B`;
- reservation from the shared function: `12,736,720,896 B`;
- requested/effective workers: `1/1`;
- old HELD charged in the disk gate: `1,073,741,824 B`.

These values are planning and boundary evidence only. Production batch 0002 was not submitted or started.

## 4. Revised gate threshold

- The proven statement is limited to the frozen AutoBot sample: 292/292 target identities, 7 expected ego training targets, and 8 scene-level SDC mappings.
- Wayformer-specific validation moves to immediately before Wayformer H5 creation, and requires separate authorization.
- “Shared scene data fully verified” is not an accepted conclusion.
- Discovery of a later common defect still triggers review of existing artifacts.

## 5. Authorization state

All of the following remain `false`: continuation, production dispatch, batches 0002–0020, Wayformer, full H5 generation, and model training.

## Evidence map

- Close preflight: `server_capture/preflight_result.json`
- Close receipt: `server_capture/close_result.json`
- Post-close verification: `server_capture/POSTCLOSE_VERIFY.json`
- Corrected gate evidence: `server_capture/evidence/CORRECTED_GATE_EVIDENCE.json`
- Integrated rehearsal summary: `server_capture/INTEGRATED_REHEARSAL_RESULT_ATTEMPT2.json`
- Pre/post case receipts: `server_capture/rehearsal_attempt2_preclose/output/RESULT.json` and `server_capture/rehearsal_attempt2_postclose/output/RESULT.json`
- Attempt-1 failure: `server_capture/rehearsal_preclose/server.stderr`
- Machine-readable plan: `outputs/MACHINE_PLAN_V0_18.json`

## Next decision

A new, separate approval is required before either production batch 0002 dispatch or Wayformer gate/H5 work. This delivery does not itself authorize either action.
