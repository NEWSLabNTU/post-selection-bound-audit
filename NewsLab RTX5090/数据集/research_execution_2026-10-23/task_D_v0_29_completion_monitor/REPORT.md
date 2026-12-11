# Task D v0.29 — continuation monitor interruption report

## Outcome

The read-only monitor observed `train-s02-batch-0003` reach `PASS` and the fixed
controller advance to `train-s02-batch-0004`. Observation then stopped because
a new BatchMode SSH connection timed out. The network/VPN observation failure
does **not** establish that the server task stopped.

No production process was restarted, signaled, retried, or resumed. No code,
plan, ledger, reservation, or server artifact was modified by this monitoring
work.

## Batch 0003 accepted result

- Status: `PASS`; controller advanced automatically to batch 0004.
- Conversion: 21 recordings, 3,826/3,826 scenarios.
- Conversion elapsed: `3,112.691796814 s` (`51m 52.692s`).
- Conversion rate: `1.229161 scenes/s`.
- AutoBot frozen stress sample: `673/673` targets.
- Missing/unexpected/duplicate/unmapped: `0/0/0/0`.
- Expected ego training targets: `19/19`.
- Scene-level SDC mappings: `21/21`.
- Gate elapsed: `411.393296407 s`; sample rate `1.635904 targets/s`.
- AutoBot H5 committed allocation: `462,450,688 B`.
- H5 SHA-256:
  `83a21125c66a6ecba471a7927d8536432899c81f4201209e9f9b83fc7778aafe`.
- Completion forecast free space: `8,118,026,695,867 B`, still above the 4 TB
  floor.
- Dispatcher stderr contains 88 identical route-correction log entries. They
  contain no anchor identity and are not interpreted as 88 unique anchors.
  Conversion exit was 0 and both identity closure and AutoBot gate passed.

The exact compact receipt is
`snapshots/BATCH_0003_ACCEPTED_SUMMARY.json`.

## Last confirmed live state

The last successful lightweight snapshot was local time
`2026-10-24T18:01:58.9843650+08:00`:

- accepted continuation batches: 2 (`0002`, `0003`);
- current batch: `train-s02-batch-0004`, phase `CONVERTING`;
- controller PID `1805121` remained alive, with main stderr size 0;
- free space: `8,353,160,642,560 B`;
- unsettled count: 2 — the unchanged exact legacy HELD plus the current
  recording ACTIVE reservation;
- no `FAILED.json` or `FINAL.json` existed.

A focused snapshot at server time `2026-10-24 17:59:38 +08` further showed two
batch-0004 recording reservations `COMMITTED` and recording `000002` `ACTIVE`.
An exact committed-anchor count was not available in the lightweight status or
ledger before dispatch completion, so it was not guessed and the artifact tree
was not scanned.

## Observation interruption

Two local read-only observer processes were unintentionally present. The first
background launch created valid snapshots but its local receipt construction
used `false` instead of PowerShell `$false`, initially writing a null receipt;
after a point-in-time PID check failed to identify it, a foreground observer was
started. The original observer had in fact remained alive. This produced paired
read-only probes about one minute apart, but no server write or process control.

Both observers stopped on their next connection attempt:

- `2026-10-24T18:11:14.379 +08`: BatchMode SSH exit 255, connection timed out.
- `2026-10-24T18:12:20.401 +08`: BatchMode SSH exit 255, connection timed out.

Neither observer retries after an observation failure. The definitive current
server execution state is therefore
`UNKNOWN_NOT_INFERRED_STOPPED`. When VPN/connectivity is restored, the next
permitted action is one new read-only snapshot of the existing controller,
run receipts, and ledger; it must not start, resume, or retry production.

## Scope still unchanged

The fixed approval remains batches 0002–0020, serial CPU conversion plus frozen
AutoBot stress-sample gates. Wayformer, full-H5 generation, training, deletion,
automatic recovery, and residual closeout remain outside scope.
