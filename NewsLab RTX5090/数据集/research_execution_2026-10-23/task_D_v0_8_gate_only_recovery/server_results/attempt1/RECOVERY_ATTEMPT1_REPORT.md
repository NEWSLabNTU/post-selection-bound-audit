# Gate-only recovery attempt 1

## Outcome

The bounded recovery stopped fail-closed at its first production operation.
No model gate ran and no new reservation or H5 output was created.

The detached controller started at 2026-10-24 10:52:07 +08:00 as PID
370963 and recorded exit code 1. Its exact error was:

```text
ledger_client.LedgerClientError: STATE_REJECTED: residual root is missing or a symlink: /mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-sample-gate
```

## What passed before the attempt

- C v1.3 bundle SHA-256 matched
  `1fbcc8ff39d2ec97aa95f1588f64e3ddd6faf05e6115b650f85083452710ddde`.
- All bound C and D source hashes matched the plan.
- The shared function returned 1,073,807,360 B for a 1 GiB logical
  limit and 2,147,549,184 B for a 2 GiB logical limit.
- The frozen sample, batch index and production manifest hashes matched.
- The active ledger scheduler remained v1.2 PID 117890 and was the sole
  opener of SQLite/WAL/SHM/socket.
- The old H5 output root, both recovery output roots and the recovery
  runtime directory were absent before launch.

## Why close-held cannot complete

The original AutoBot attempt called ledger authorization before
`a.output.mkdir`, so its registered output root was never created. Its ledger
reservation is nevertheless HELD with `actual_written_bytes=0`.

The v1.2/v1.3 ledger server implementation calls `_tree_state(output)` from
`close_held`; `_tree_state` rejects a missing root at
`cross_stage_ledger.py:84-87`. This is a server-side RPC behavior, not the new
reservation-sizing function. The live v1.2 scheduler cannot hot-load a code
change.

Creating an empty directory would manufacture a residual tree and change the
evidence being reconciled. Direct database edits or bypassing the RPC would
also violate the approved recovery path. Neither workaround was attempted.

## State after failure

- Token `973eb53b534e4845af2ae608751484f2` remains HELD.
- Ledger actual remains 0 B and reserved remains 1,073,741,824 B.
- No recovery AutoBot or Wayformer reservation exists.
- Old and recovery H5 output roots remain absent.
- AutoBot and Wayformer preprocessing/identity gates remain NOT RUN.
- No scene reconversion, batch 0002, full H5 generation or training ran.
- Scheduler PID 117890 remains the unique production writer.

## Blocker and required decision

Task C needs a versioned, isolated test for this exact state:

`HELD + ledger actual 0 + registered output root never created`.

The server RPC must be able to close that state without inventing filesystem
evidence, while still rejecting a missing root whenever nonzero residue is
claimed or observed. Because the active scheduler cannot hot-load the change,
deploying it requires a separately approved scheduler replacement/restart.
Attempt 1 must not be rerun unchanged.

