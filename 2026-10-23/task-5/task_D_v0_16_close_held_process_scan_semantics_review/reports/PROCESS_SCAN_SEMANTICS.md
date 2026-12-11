# v1.2 close-held process-scan semantics — local read-only correction

## Corrected conclusion

The existing v1.2 `close-held` API is mechanically capable of closing an existing residual root, but its process-reference evidence is not a complete no-reference proof. The implementation silently skips unreadable process data.

Therefore the earlier broad statement that the new AutoBot HELD could proceed directly after a normal live preflight is withdrawn. A successful v1.2 call would prove only that no reference was found among the process fields it could read. It would not meet a stricter standard requiring all relevant same-UID processes to be readable or to cause fail-closed rejection when unreadable.

No server connection or production action was performed.

## Call path and no-PID mode

`production_entry.py` lines 163–173 accepts `--worker-pid` and `--worker-start-ticks` as an optional pair. If neither is supplied, neither field is sent to `LedgerClient.close_held`. `ledger_client.py` lines 59–60 forwards the RPC unchanged.

In `cross_stage_ledger.py`:

- lines 506–507 reject supplying only one member of the pair;
- lines 509–520 use `PID_START_IDENTITY_EXITED` when both are present;
- lines 521–522 set the exact proof mode `LEGACY_UNBOUND_PATH_QUIESCENCE` when neither is supplied.

The new AutoBot evidence includes PID `896691` and field-22 start ticks `629270064`; an eventual call should not choose the legacy no-PID mode. However, supplying the PID pair does not repair the general scan blind spots described below.

## Two scans and two tree snapshots

The code always performs:

1. a process-reference scan (`refs_before`);
2. a full tree snapshot (`first`);
3. `sleep(2.0)`;
4. a second process-reference scan (`refs_after`);
5. a second full tree snapshot (`second`).

This is `cross_stage_ledger.py` lines 526–536. Any visible matching process or any tree-state difference rejects the close. The success event records `process_reference_checks=2` and `quiescence_seconds=2.0` at lines 563–564.

## Which processes are scanned

`_processes_referencing` at lines 131–176 iterates every numeric entry under `/proc`. It does not read UID fields and has no same-UID predicate.

Thus the iteration scope is system-wide process IDs, not explicitly “same UID.” In practice, evidence is visibility-limited: only fields readable by the scheduler process contribute. The source comment at lines 134–136 mentions same-user processes, but the executable code does not implement that scope.

The scanner ignores:

- the scheduler's own PID (`os.getpid()`); and
- the requester PID when the Unix socket `SO_PEERCRED` lookup succeeds (`_RPCHandler`, lines 607–612).

It checks each non-ignored process for:

- the resolved output-root text in `cmdline` (lines 150–155);
- `cwd` equal to or below the root (lines 156–160);
- an open fd resolving equal to or below the root (lines 161–173).

A visible match is returned with PID, start ticks, and reason, then `close_held` rejects at lines 526–533.

## PermissionError and unreadable process behavior

The exact behavior is silent skip, not rejection:

- unreadable/disappeared `cmdline`: `PermissionError` and related exceptions are caught and `pass`ed (lines 150–155);
- unreadable/disappeared `cwd`: caught and `pass`ed (lines 156–160);
- unreadable individual fds: caught and `continue`d (lines 163–171);
- unreadable fd directory: caught and `pass`ed (lines 161–173).

There is no `complete` flag and no returned list of unreadable processes. The function-level comment explicitly says “any unreadable live process is harmless” at line 132. That is a policy assumption, not evidence that the process has no reference.

The direct worker check has the same limitation. `_proc_start_ticks` returns `None` for `PermissionError` and other read failures (lines 122–128). The close rejects only when the observed value equals the expected ticks (lines 512–514). Therefore an unreadable original PID is treated the same as an exited or reused PID for this check.

## What existing local evidence establishes

Existing D reports establish historically that:

- token `c7544df5afc64bd6982c8eba301bb34e` was HELD;
- task ID and output root were recorded exactly;
- reserved bytes were `1,073,807,360`;
- ledger actual and output-tree allocation were both `200,314,880` at the observed time;
- the output root existed and contained the H5, file list, and gate report;
- writer PID/start ticks were `896691 / 629270064`;
- the corrected read-only target/scene checks passed.

The stored evidence does not prove the root and every descendant are currently non-symlink. That is a live `_tree_state` condition. It also does not prove current allocation or token state; both require a fresh read-only preflight.

## Success semantics remain unchanged

If the API succeeds, it:

- preserves the H5 and all files without delete, truncate, rename, or rewrite;
- inserts an artifact with provenance `HELD_RESIDUAL_COMMIT`;
- sets the reservation state to `CLOSED_RESIDUAL`;
- charges the stable remeasured allocation and releases only reserved minus actual.

It does not create a normal `PRODUCTION_COMMIT`, does not set state `COMMITTED`, and does not approve the H5 for training. Normal commit requires an ACTIVE token; v1.2 has no HELD resume path.

## Decision impact

Two facts must be separated:

1. **API executability:** the existing residual-root branch can run and may return success; the old missing-root failure does not predict failure here.
2. **Evidence sufficiency:** a v1.2 success cannot be described as “complete process scan found no references,” because inaccessible process fields are silently ignored.

Under the conservative standard that unreadable relevant same-UID processes must not be silently ignored, the existing v1.2 function is insufficient for an approved close. Before any actual close, the user must separately decide either to accept the documented v1.2 visibility-limited evidence or to require a tested fail-closed scan policy. No such decision or production authorization exists in this task.

Wayformer remains out of scope until the new HELD is resolved under an approved evidence standard. The old 1 GiB exact exception remains unchanged and must not be expanded.

## Exact source references

- CLI construction: `task_C_v1_2/code/production_entry.py:163`.
- client forwarding: `task_C_v1_2/code/ledger_client.py:59`.
- PID/start read behavior: `task_C_v1_2/code/cross_stage_ledger.py:122`.
- process scan: `task_C_v1_2/code/cross_stage_ledger.py:131`.
- close-held proof modes and double scan: `task_C_v1_2/code/cross_stage_ledger.py:489`.
- peer requester PID injection: `task_C_v1_2/code/cross_stage_ledger.py:607`.

