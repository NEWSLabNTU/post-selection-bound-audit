# D v0.12 held-preserving gate recovery

## Current result

The authorized cold-backup boundary tests passed. After a separately verified
original user message supplied materially new authorization evidence, the same
machine-approval creation action was retried once and succeeded. The exact v1.2
code/config hashes and stopped-ledger baseline then passed.

The one authorized production scheduler restart attempt nevertheless failed
before serving because the old `scheduler.sock` path still existed. D stopped
without deleting the socket or retrying.

Production scheduler remains stopped. Production ledger and the old HELD token
are unchanged.

## Completed evidence

- Exact cold-copy match: PASS.
- Additional unsettled reservation: correctly rejected.
- Each of the ten bound reservation fields changed independently: all
  correctly rejected.
- Baseline canonical business SHA:
  `35919e93832929e68b3456cd7500ba3e723ed8b03596c30d6cd8205905032455`.
- Exact-match counts: 8 reservations, 11 artifacts, 8,815 events, 3 budgets,
  2 metadata rows.
- Original cold backup was not modified; the test used independent SQLite work
  copies under the new isolation test directory.

## Not performed

- One production scheduler restart was attempted; its detached process exited
  before serving and before any business-record change.
- No new production reservation.
- No write, close, release, or mutation of the old HELD token.
- No AutoBot or Wayformer gate run.
- No batch 0002, full H5 generation, or training.

## Blocker

The old socket is present with its original 01:25 mtime and has no live opener.
Deleting it and making another scheduler start attempt were not authorized
after the failure-stop condition triggered. See
`server_results/production_restart_attempt1/REPORT.md`.

