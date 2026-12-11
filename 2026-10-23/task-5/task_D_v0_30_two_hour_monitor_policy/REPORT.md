# Task D v0.30 — monitoring cadence change

## Decision

Continuous/10-minute read-only probes are stopped. Future monitoring will use a
fresh BatchMode SSH connection approximately once every two hours, and only when
the laboratory VPN is available. No SSH connection will be kept open while
waiting.

If VPN/SSH is unavailable, the observation gap is recorded once; there is no
reconnect loop. A network observation failure is not evidence that production
stopped.

## Latest successful evidence

- Local evidence time: `2026-10-24T18:33:40.8326057+08:00`.
- Server `date`: `2026-10-24T18:29:49.119554774+08:00`.
- Server clock was approximately 3 minutes 52 seconds behind the local evidence
  clock; no clock setting was changed.
- Current batch: `train-s02-batch-0004`, `CONVERTING`.
- Recording reservations: 18 `COMMITTED`, one `ACTIVE` (`rec-000018`).
- Active actual-written value at that snapshot: `575,991,808 B`.
- Controller PID/start-ticks: `1805121 / 630697527`, alive, no TTY.
- `FAILED.json`: absent. `FINAL.json`: absent.
- Exact committed-anchor count was not available from lightweight status/ledger
  before dispatch completion, so it was not guessed and no artifact-tree scan
  was added.

The next scheduled observer attempt at local time
`2026-10-24T18:53:01.6855852+08:00` failed with BatchMode SSH exit 255:
`connect to host 10.4.42.243 port 22: Connection timed out`. Therefore the
current server execution state after the latest successful snapshot is
`UNKNOWN_NOT_INFERRED_STOPPED`.

## Safety state

No production process was started, restarted, signaled, terminated, retried, or
resumed as part of this policy change. No ledger, reservation, code, plan, or
server artifact was modified. The next read-only snapshot must inspect the
existing controller and receipts only.

Any genuine production failure/stop remains a new decision point: collect the
existing state and stop; do not retry, resume, kill a process, or close a
reservation without new authorization.
