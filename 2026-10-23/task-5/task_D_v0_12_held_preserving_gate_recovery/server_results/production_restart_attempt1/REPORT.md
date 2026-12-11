# Production restart attempt 1

The three exception-boundary tests passed and all v1.2 code/config hashes
matched the version previously used by PID 117890. Source review established
that restarting an existing schema writes no new business record; therefore
the allowed startup business-record delta was empty.

The single authorized restart attempt launched PID 883281 detached, but the
process exited before serving. C v1.2 rejected the pre-existing socket path:

```text
cross_stage_ledger.StateRejected: socket path already exists; inspect the previous scheduler:
/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock
```

The socket has the old 01:25 mtime and no live opener. It was not removed or
modified. Per the user's "any failure stops; no retry" rule, D did not retry
the scheduler, start the gate controller, create a reservation, or modify the
HELD token.

After the failed start, the canonical business-record SHA remained
`35919e93832929e68b3456cd7500ba3e723ed8b03596c30d6cd8205905032455`
with the same 8/11/8815/3/2 record counts. Production remains stopped.

