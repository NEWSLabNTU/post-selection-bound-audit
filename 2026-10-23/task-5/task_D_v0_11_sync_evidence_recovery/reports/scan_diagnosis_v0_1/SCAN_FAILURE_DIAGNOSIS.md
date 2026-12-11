# C v1.5 same-UID scan failure diagnosis

## Result

The rejection combined two independent effects:

1. the close command's own transient SSH shell was reported as a reference,
   because its command line contained the registered output-root argument; and
2. the scanner could not read `cwd` and `fd` for three processes that passed
   its UID filter.

The second effect alone makes `complete=false`. The close path rejects on an
incomplete scan before it reaches the separate non-empty-reference check. No
second scan or two-second missing-root observation ran.

## The one reported reference

- PID: `688668` (already exited when checked later).
- Recorded reason: `cmdline`, specifically the registered output-root string;
  it was not a `watched_cmdline:<source>` match.
- UID: the exact four-value historical `Uid:` line was not retained and cannot
  be recovered after process exit. The v1.5 scanner included it only because at
  least one of real/effective/saved/filesystem UID equaled scheduler EUID
  `1000090`.
- Purpose: evidence strongly identifies it as the transient remote `sh -c`
  wrapper for D's SSH close command, immediately adjacent to requester client
  PID `688669`. The command necessarily carried `--expected-output-root`, so
  that ancestor's command line contained the watched root. This is a bounded
  inference, not a recovered historical `/proc` record.
- An analogous read-only SSH invocation reproduced the structure: requester
  Python had a `sh` parent, and both command lines contained the arguments
  supplied to the SSH command. Thus the close/check command can flag its own
  non-ignored shell ancestor. C only ignores scheduler `os.getpid()` and the
  Unix-socket `SO_PEERCRED` requester PID; it does not ignore the requester's
  verified ancestors.

No credential, unrelated command body, or private argument was collected.

## Six PermissionError records

The historical error object records exception class but not numeric errno.
The path categories are exact; numeric errno is recoverable only for the two
still-live PIDs by a later read-only check.

| PID | Historical UID evidence | Purpose | Historical surfaces | Current state / errno |
|---|---|---|---|---|
| 688652 | At least one of the four `Uid:` values was 1000090; exact tuple was not retained | Transient SSH-session infrastructure is the likely role, but the exited PID cannot now prove its exact command | `cwd`, `fd_directory` | Exited. Historical numeric errno unavailable; v1.5 retained only `PermissionError`. An analogous current same-EUID `sshd` process returned `EACCES(13)` on both surfaces. |
| 1722555 | real/effective/saved/filesystem = 1000090 | `(sd-pam)` user-session process | `cwd`, `fd_directory` | Still live; both surfaces return `EACCES(13)` (`Permission denied`). |
| 1722791 | real = 1000090; effective/saved/filesystem = 0 | `fusermount3` portal helper | `cwd`, `fd_directory` | Still live; both surfaces return `EACCES(13)` (`Permission denied`). |

This shows one concrete classification error: the function advertises scope
`all_visible_same_euid_processes`, but its predicate is
`expected_uid in [real,effective,saved,filesystem]`. Consequently PID 1722791
was treated as same-EUID even though its effective UID was 0.

PID 1722555 is genuinely same-EUID and genuinely uninspectable through the
current process's `/proc/<pid>/cwd` and `/proc/<pid>/fd`. It must not simply be
discarded as another-UID noise.

## Completeness semantics and process races

`_strict_same_user_process_scan`:

- iterates every visible numeric `/proc` entry;
- skips only scheduler PID and requester client PID;
- reads `/proc/<pid>/status`, then accepts the process when scheduler EUID is
  present in any of the four UID slots;
- inspects `cmdline`, `cwd`, and every `fd` for the output root, and inspects
  `cmdline` for the controller/gate source paths;
- defines `complete` as `not unreadable`.

Normal process disappearance is handled separately: `FileNotFoundError` or
`ProcessLookupError` causes the process to be skipped. It is not converted into
a PermissionError. The reported failures were therefore access failures, not
normal-disappearance records.

The current requester's Python PID was ignored through `SO_PEERCRED`, but its
SSH/shell ancestors were not. Other-UID processes are normally skipped, but a
set-UID process whose real UID equals 1000090 is included because of the
four-slot membership test.

## What the synchronous evidence proves

The existing evidence binds the reviewed controller and gate source hashes,
the controller failure record and stderr, and the gate traceback. Together
with the code's synchronous `subprocess.run(..., check=True)` path, it supports
that the direct gate child exited before the controller wrote
`FAILED_NO_CONTINUATION` and exited. The ledger additionally shows:

- `actual_written_bytes=0`;
- exactly `reservation_created` then `reservation_held` for the token;
- no `write_authorized` event;
- no artifact record; and
- the registered output root remained absent in the observations already made.

It does not prove that every unrelated same-user process is unable to create
or write the root later. C v1.5 itself correctly states
`external_write_absence_proven=false`. The strict live scan was intended to add
an engineering quiescence check, but its real-host definition currently cannot
complete under this login/session environment.

## Minimal repair recommendation

The repair belongs in C and requires isolated regression tests before another
close attempt:

1. Make the UID predicate match its declared scope: compare effective UID to
   scheduler EUID, rather than membership across all four UID slots. This
   removes the effective-root `fusermount3` misclassification without ignoring
   genuine same-EUID processes.
2. Prevent the close invocation from flagging itself. Prefer a reviewed request
   wrapper whose target/evidence values are read from a protected file or
   standard input, so the SSH shell command line contains neither output root
   nor watched source paths. If C instead ignores ancestors, it must obtain and
   validate the requester ancestry and narrowly ignore only that verified
   chain; a broad parent-process exemption is unsafe.
3. Define and test an explicit policy for genuinely same-EUID but
   kernel-uninspectable session infrastructure such as `(sd-pam)` and the
   per-user `sshd`. Do not silently mark it complete. A safe revision should
   preserve the unreadable surfaces as evidence, require readable status and
   cmdline with no target/watched match, narrowly bind any exemption to
   reviewed process identities, and continue reporting the residual blind spot.

Until all three behaviors are specified and tested against a fresh cold-copy
rehearsal, production takeover and close remain blocked.

## Diagnostic side effect disclosure

Although this round was intended as read-only server diagnosis, D uploaded one
new helper file inside its existing isolation package before running it:
`.../task_D_sync_evidence_recovery_v0_11_package/code/diagnose_scan_pids.py`,
SHA-256 `8a63d0f34c2f53a390e82d120ed2a2b4f3afcf6087aa289c78e258cce076b7b8`.
It only read the four named PIDs and its own ancestry and did not open or modify
the ledger, configuration, HELD record, or production state. It has been left
in place because deletion was not authorized. No close was retried.

