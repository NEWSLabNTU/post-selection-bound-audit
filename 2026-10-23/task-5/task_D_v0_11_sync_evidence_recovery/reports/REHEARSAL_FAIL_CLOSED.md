# C v1.5 cold-copy rehearsal: fail-closed result

## Outcome

The real production-ledger cold-copy rehearsal did **not** close the held
reservation. C v1.5 rejected the request because its same-EUID process scan
was incomplete and also found one command-line reference. Production takeover,
production close, and the two-model gate-only recovery were therefore not run.

The production scheduler remains intentionally stopped. The production ledger
is unchanged and has no open writer.

## Preflight and version binding

- `nvidia-smi` ran before this server work; D did not use the GPU.
- C v1.5 bundle SHA-256:
  `52203141fa15ec6f9b4c148cecdef31fffa33579b2074406fe921e5c61f97b28`.
- Evidence manifest SHA-256:
  `f7452bf63d650ae986e70b09cdb2f2cffde635b4ae1beed3c17d28fa31fa5eed`.
- Actual old runtime hashes verified before rehearsal:
  - `run_first_batch.py`: `e19b4b3c23453191797b2e751f1314d35ed1a1b491cc9ddb28d972faa100ad32`
  - `run_sample_h5_gate.py`: `ab0133e1d1dc487a39a464842b7b87f5006c11b80c069c2331049d9e403f2ccf`
  - `ledger_client.py`: `b048aabe884bdafe7c627fd6a7977b5b8f7bd74296b0bc255b14cc11296b2805`
  - `native_h5_ledger_adapter.py`: `0498b6ed63dfb80bb3317f3769d9ed7bd8c636a50cf78c8d6d2b07663e675ffd`
- Cold work-copy `PRAGMA integrity_check`: `ok`.
- Pre/post failed-rehearsal canonical business-record SHA-256:
  `35919e93832929e68b3456cd7500ba3e723ed8b03596c30d6cd8205905032455`.
- Both the work copy and stopped production ledger still contain 8
  reservations, 11 artifacts, 8,815 events, 3 budgets, and 2 metadata rows.

## Attempts

### Attempt 1

The isolated scheduler failed before opening the work-copy ledger because the
configured UNIX socket path exceeded the AF_UNIX path limit. No work-copy
WAL/SHM/socket was created. Exact exception: `OSError: AF_UNIX path too long`.

### Attempt 2

The endpoint was moved to the unique short path
`/mnt/disk1/thsxw/unitraj_av2_v1/.task_d_v15_rehearsal_a2.sock`.
The isolated scheduler then started detached as PID 683802, PPID 1, SID 683802,
no TTY, and was the sole opener of the work-copy DB/WAL/SHM/socket. The
production DB/WAL/SHM/socket had no opener.

C v1.5 rejected `close-held-uncreated-sync-evidence` with:

```text
STATE_REJECTED: same-user process scan could not inspect every process:
complete=False; scanned_process_count=14;
ignored_pids=[683802,688669];
references=[pid 688668, start_ticks 629029374, reason cmdline];
unreadable=[pid 688652 cwd PermissionError,
            pid 688652 fd_directory PermissionError,
            pid 1722555 cwd PermissionError,
            pid 1722555 fd_directory PermissionError,
            pid 1722791 cwd PermissionError,
            pid 1722791 fd_directory PermissionError]
```

A one-time check after the rejection found PID 1722555 still present as
`(sd-pam)` for UID 1000090 and PID 1722791 present as `fusermount3`; the
transient 688652/688668/688669 processes had exited. This does not cure the
recorded incomplete scan and is not substituted for the required two complete
scans.

The isolated scheduler was normally stopped after the rejection. There are no
remaining openers of its DB/WAL/SHM/socket.

## State preserved

- Token `973eb53b534e4845af2ae608751484f2` remains `HELD` in both the work copy
  and production ledger, with `actual_written_bytes=0` and
  `reserved_bytes=1073741824`.
- The target output root remains absent; no recovery H5 was written.
- No new reservation, artifact, commit, or close event was created.
- The immutable cold backup was not modified.
- Production C v1.5 was not started and no production business record changed.
- No batch 0002, full H5 generation, or model training was started.

## Blocker and required decision

The approved v1.5 safety interface requires two complete same-EUID scans with
no references. The real host did not satisfy that condition. Continuing would
require a separately reviewed change to the server-side scan semantics (for
example, an explicit treatment of uninspectable login/session infrastructure
and elimination of the transient self-reference) plus a new isolated
regression/rehearsal. D will not weaken the check, fabricate process evidence,
or close the production HELD without that reviewed change.

