# Task D v0.28 — production launch and batch 0002 gate

## Outcome

The fixed production plan was deployed, validated, and launched exactly once. The
controller is detached from SSH and remains active. `train-s02-batch-0002`
completed its 24-recording conversion and its frozen AutoBot stress-sample gate
with `PASS`; the approved controller then advanced automatically to batch 0003.

This is **not** an all-batches completion report. Batches 0003–0020 remain in
progress under the same fixed approval. Wayformer, full-H5 generation, training,
and any deletion remain outside this run.

## Frozen authorization and launch

- Machine plan SHA-256:
  `29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`.
- Pending approval SHA-256:
  `8b52bde6c9bd57c8335ea10521ce2f74146df1204a850d32bdfef6730b3a5fde`.
- Executed approval SHA-256:
  `09d2d5b4c2a66efcae85b49e186bf0309ef3f7e0969d8817625db194c7877ee2`.
- Machine comparison confirms that `approved: false` → `true` is the only
  pending-template field change.
- Deployment archive SHA-256:
  `016935ba4058935775b8b826c0ac71a881563ee245c1309825283c4df2bf372d`.
- Fresh server package:
  `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27`.
- Production run root:
  `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_continuation_v0_27`.
- Controller PID/start-ticks: `1805121 / 630697527`; SID `1805121`, no
  TTY, stdin `/dev/null`, stdout/stderr are server files. Its supervisor became
  a child of PID 1, so the run does not depend on the launch SSH session.
- Scheduler preflight passed with PID/start-ticks `893054 / 629264735` and that
  PID as the only opener of SQLite, WAL, SHM, and the Unix socket. No service
  restart or schema migration occurred.
- CPU-only execution is explicit: one conversion process, internal threads 1,
  load-data worker 1. The preflight `nvidia-smi` recorded other existing GPU
  use; Task D did not use or alter it.

## Batch 0002 conversion

- Result: `PASS`, exit code 0, no retry, no timeout.
- Recordings/scenarios: `24/24` recordings and `3,622/3,622` scenarios.
- Full frozen target population associated with this batch: 37,291 targets.
  The conversion gate here is the complete scenario identity closure; the H5
  gate below is the separately frozen stress sample.
- Exact elapsed time from the launch/exit receipts:
  `2,422.130215323 s` (`40m 22.130s`).
- Observed conversion rate: `1.495378 scenarios/s` (`0.668727 s/scenario`),
  or `35.6711 recordings/hour` for this batch's recording mix.
- Total scene/index committed allocation: `13,208,109,056 B`; the batch index
  component is `37,081,088 B`.
- Production index SHA-256:
  `6e62e3e8824defe73b413bfcded71ff6d1a49b12f351d244cc59d1a9476e5e42`.
- Scene manifest SHA-256:
  `934aee9a04e743e9b8cc71d27124c38bd28f00104df66c669783539281027f34`.
- Conversion receipt SHA-256:
  `43abb5f4ea7d78fcc80dace36c5daef2524faca16547f1502a314f372b070dee`.

The dispatcher stderr contains 142 identical ScenarioNet route-correction log
entries:

`ERROR:scenarionet.converter.nuplan.utils:Route correction failed: 'NoneType' object has no attribute 'id'`

There is no process failure or traceback: the dispatcher returned 0, all 3,622
scenario identities closed exactly, and the downstream frozen sample gate
passed. These 142 log lines do not contain anchor identities and must not be
reported as 142 unique anchors. This report does not expand the previously
completed route-semantics review.

## Batch 0002 AutoBot stress-sample gate

- Result: `PASS`, exit code 0, no retry, no timeout.
- One native `unitraj_cu128` invocation processed the frozen sample:
  `782/782` target triples.
- Identity differences: missing `0`, unexpected `0`, duplicate `0`, unmapped
  `0`.
- Expected ego training targets: `24/24` present.
- Scene-level SDC mappings: `24/24` passed.
- Exact gate elapsed time: `75.501703038 s`; observed sample rate
  `10.357382 targets/s`.
- This elapsed time covers the native sample writer plus the corrected identity
  checker. It is a stress-sample measurement and is **not** a full-H5 throughput
  estimate.
- H5 logical bytes: `535,088,366 B`; output logical bytes: `537,057,346 B`;
  output allocated/committed bytes: `537,100,288 B`.
- H5 SHA-256:
  `7fcf6f78083cec7ff7496b2ea4933dd29b822c145a1b8af4310e9714782e9f42`.
- Gate reservation was `887,226,368 B` and was committed normally; it did not
  leave a new unsettled reservation.
- Native writer stderr is empty. Checker stderr contains one NumPy deprecation
  warning from pickle loading; checker exit is 0 and all checks above passed.
- `ACCEPTED_BATCH.json` explicitly says Wayformer `DEFERRED` and
  `training_execution_authorized: false`.

## Budget and continuation state

The completion forecast after batch 0002 excludes the first stress batch from
ordinary means and remains inside every enabled cap:

- Scenes projected completion: `437,104,037,624 B` vs `900,000,000,000 B` cap.
- AutoBot projected completion: `25,486,753,792 B` vs
  `1,100,000,000,000 B` cap.
- Wayformer future bytes: `0`; Wayformer is deferred and unauthorized.
- Projected free space after the approved continuation:
  `8,114,516,996,360 B`, above the fixed 4 TB floor.

At the focused evidence snapshot (`2026-10-24 16:59:34 +08` from
`nvidia-smi`), live free space was `8,367,009,927,168 B`. Batch 0003 had begun
and therefore the live unsettled set contained (a) the unchanged legacy exact
HELD token `973eb53b534e4845af2ae608751484f2` and (b) one legitimate batch-0003
recording ACTIVE reservation. Batch 0002 itself left no new ACTIVE/HELD item.

## Scope limits and remaining work

- The batch-0002 gate validates only the 24 frozen high-load sample anchors and
  their 782 AutoBot targets. It does not validate all 37,291 batch targets,
  all non-target/map content, Wayformer, or model training.
- Batches 0003–0020 are running serially under the same immutable approval and
  fail-closed rules. No new human approval is inserted between successful
  batches.
- Any later failure/timeout/new HELD is a new decision point: the current job
  must not be retried or resumed automatically, and residual closeout requires
  separate authorization.
- A final all-batch reconciliation is still pending and must distinguish
  completed conversion from gate acceptance and from ledger closeout.

## Evidence

The exact downloaded receipts and logs are under `evidence/server/`. The compact
machine snapshot is `evidence/server/BATCH2_FOCUSED_EVIDENCE.json` (SHA-256
`5be4f2f39a9746b39e2e9e771893d17cb826593ec553492d00387540fd972526`).
All files in this package are enumerated in `VERSION_MANIFEST.json`.
