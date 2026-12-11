# v0b05 batch-extract failure report

- Recorded at: `2026-11-04T00:17:42.1266007+08:00`
- Contract: `SF-OBS-BOUNDARY-20261026-v1`
- Batch: `v0b05`, role `V0`
- Outcome: `STOPPED_PARENT_FAILURE`; this is not a batch PASS.

## Completed steps

- `control-upload` ran once and passed engineering acceptance: all `156/156` FINAL files matched the pinned manifest, mode was `400`, link count was `1`, and stderr was empty. Its PASS was recorded before extraction opened.
- `batch-extract` ran once. It stopped at the first planned parent, `2021.07.23.00.10.00_veh-47`, with worker exit code `1`.
- The failed parent is `FAILED_PRESERVED`; the other 51 planned parents remain `NOT_STARTED`.
- No retry, cleanup, automatic reconnect, batch result registration, or hold release was performed.

## Root cause

The preserved worker stderr ends with:

```text
AttributeError: module 'formal_parent_receipt_pinned' has no attribute 'run'
```

The failing call is `formal_scaleout_remote_worker_v11.py:611`, which invokes `receipt_tool.run(...)`. The uploaded `formal_parent_receipt_v5.py` defines `main(...)` but does not export `run(...)`, although receipt v4 does. This is a tool API/wiring defect in the new receipt wrapper, not evidence of a data defect or a resource-gate rejection.

The failure occurs after the worker has started its real path; this report does not claim that no data were read.

## Evidence and locking

- Batch summary SHA-256: `b456857bb2ed22be78d5aaad31ad2f9125359af36a358c278b32526002d56ddf`
- Worker stderr SHA-256: `ed388543d2a298ee5a1bdef70e6591edc17715769a7389d1268412138027d192`
- Worker stdout SHA-256: `ef38daa7ea6216a5131c94223ddb531d91a8ff37e4a7d4959f7b2fd07815e2c6`
- Handshake timing SHA-256: `df9101d5ada0b8d7f8456c464e6b62fa7e7d1f3ca7812dcd3b23a4fe6e4d2383`
- Final V0 ledger: revision `136`, SHA-256 `bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0`
- Worker SSH launch / GO / return (local, UTC+8): `2026-11-04 00:10:46.737648` / `00:12:52.468114` / `00:15:50.310157`
- Corresponding UTC times: `2026-11-03 16:10:46.737648` / `16:12:52.468114` / `16:15:50.310157`
- Final real policy SHA-256: `b2ce742a3610d1818d1d91e3f26836dd94a08da987a782f60ebf38aac23b655d`; all execution switches are closed.
- `v0b05-hold` remains in force pending the user's decision.

