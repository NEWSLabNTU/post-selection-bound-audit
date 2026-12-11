# Pilot timestamp coverage V4: structural loss decomposition and stop-safety facts

Scope: fixed 15-recording pilot; timestamp-level necessary conditions only. This is not a Gate C verdict. It does not test target/object/map validity and does not attribute losses causally to upstream filters.

## Mutually exclusive structural counts

`T` is the source-timestamp-complete reference set. Within `T`, the rows below partition into: covered; no scenario interval that spans the full diagnostic window; a spanning interval exists but the exact 20 Hz source anchor is not a 10 Hz scenario frame; exact frame exists but that scenario cannot supply the full window; unresolved.

| split / stride | window | T | covered C | no complete scenario interval | interval complete, exact frame absent | exact frame present, window incomplete | unresolved | source raw-window rejects (outside T) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| train / 2 s | [-2,+3] | 9,841 | 3,378 | 5,242 | 673 | 548 | 0 | 166 |
| train / 2 s | [-2,+6] | 9,723 | 2,790 | 5,254 | 543 | 1,136 | 0 | 284 |
| dev / 15 s | [-2,+3] | 941 | 236 | 616 | 49 | 40 | 0 | 17 |
| dev / 15 s | [-2,+6] | 930 | 196 | 614 | 40 | 80 | 0 | 28 |

Therefore, the former `exact_anchor_absent` bucket mixed two different situations. Most of it is not merely odd/even 20 Hz-to-10 Hz phase mismatch: no published scenario interval spans the requested window. Only the `interval complete, exact frame absent` column isolates the structural phase mismatch conditional on an adequate interval. The table still cannot say why an interval is absent (first/last-scene exclusion, invalid goal, same-type spacing, selection/filtering, or another stage) without stage-specific counterfactual evidence.

## Running full conversion: signal and recovery facts

- The deployed launcher has no signal handler and no recording-boundary stop sentinel.
- It is single-process for conversion. The only subprocess created by the launcher is a short, already-completed `ionice -c3 -p <self>` configuration call; the bounded ScenarioNet writer explicitly forbids multiprocessing.
- `SIGINT` normally becomes `KeyboardInterrupt`, which is caught by the launcher's `except BaseException`; it writes a `run_failed` event and re-raises. The outer shell then writes `final_exit_code`. Timing can be delayed while native code is executing, and it is not a recording-boundary mechanism.
- `SIGTERM` has the Python default termination behavior. It does not reliably execute the Python `except BaseException` block, so `run_failed` is not guaranteed. If the wrapper remains alive, it should record the non-zero exit status; signaling the wrapper too would lose that assurance.
- A transaction reservation is created before staging writes and is removed only after the staging directory is atomically renamed into `published` during commit. There is no automatic abort/cleanup path. Interruption before commit intentionally retains both staging content and its reservation; the next run fails closed pending explicit review.
- Interruption after publish rename but before the updated budget state is durably written is a narrow uncertain-state risk. Startup consistency checks prevent silent continuation, but recovery requires inspection rather than automatic resume.

No signal, stop flag, permission change, debugger, restart, or running-code modification was performed in this review.

## Evidence

- Exact V4 data: `PILOT_REAL_TIMEPOINT_COVERAGE_V4_CAUSE_DECOMPOSITION_2026-10-23.json`.
- Deployed launcher source SHA256: `8597fb241aa706fd4f2b10027818ee03818f1861dad492b3600e630808ff7949`.
- Actual converter source: `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/convert_nuplan/src/ScenarioNet/scenarionet/converter/nuplan/utils.py`, SHA256 `70a31a49dca460b87e514d072f545e37924fb84319dad19d43026009d9ffe11e`.

