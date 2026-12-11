# Cold backup and v1.4 rehearsal status

## Result first

The production scheduler was stopped normally and the ledger was cold-backed
without deleting or overwriting any production file. A separate working copy
passed SQLite `integrity_check` and present-record consistency checks. The
v1.4 close operation was **not run**, because the immutable identity of the
original failed writer was never registered.

The production scheduler remains stopped. The production ledger still has the
target reservation in `HELD`; no v1.4 production process has started and no
gate recovery has run.

## Pre-stop production evidence

- Scheduler: PID 117890, `/proc` start ticks 625361797, PPID 1, no TTY.
- Command: v1.2 `production_entry.py ... serve` using the existing production
  configuration.
- SQLite, WAL, SHM and socket had PID 117890 as their sole opener.
- Original controller PID 124614 and later recovery PID 370963 were absent.
- Canonical business-record SHA-256:
  `35919e93832929e68b3456cd7500ba3e723ed8b03596c30d6cd8205905032455`.
- Counts: 8 reservations, 11 artifacts, 8,815 events, 3 budgets and 2
  metadata rows.
- The only unsettled reservation was token
  `973eb53b534e4845af2ae608751484f2`, state `HELD`, actual 0 B.
- Its present event chain was exactly `reservation_created` sequence 8814,
  followed by `reservation_held` sequence 8815; no `write_authorized` event
  was present. This proves present reservation/event consistency, not that an
  independent mechanism can exclude historical deletion.

The first snapshot command used the wrong basename `cross_stage.sqlite3` and
created an empty evidence file only. The production database was not opened or
modified. It was preserved; all conclusions use the separately named
`pre_stop_ledger_snapshot_corrected.json` captured from the correct
`cross_stage_ledger.sqlite3` path.

## Actual writer source binding

The actual server file used by the original first-batch controller was:

```text
/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_D_train_s02_batch_0001_v0_7_attempt2/package/code/run_sample_h5_gate.py
```

Its full server SHA-256 was
`ab0133e1d1dc487a39a464842b7b87f5006c11b80c069c2331049d9e403f2ccf`,
an exact character-for-character match to the user-provided value. The saved
traceback also names that exact path and shows failure at `before_chunk` before
`a.output.mkdir`.

## Cold backup

After every precondition matched, PID 117890 received SIGTERM. It exited, and
all four production objects had no opener before copying.

The immutable backup is server-resident at:

```text
/mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_D_missing_root_close_recovery_v0_9/cold_backup_pre_v1_4
```

Hashes:

- SQLite: `4a9bc933a71a51edf7567c3fde6f00ab70a872bbcc2f6ac6589c914f59bdceb8`
- WAL: `8ed03468f692c04bd721d768feb334593ae902753845320fbf2680678eb9e09f`
- SHM: `d2debde789dada45b78c32dcee3f5f1fdecf36c8a84d85e10407fd67305c4825`
- production config: `1fea061fd6537ea27f01a47fafac49291ede93b0faae82860f2a567474e7d7a3`

No side file was missing. No production file was deleted.

## Working-copy rehearsal precheck

A separate work copy was created at
`.../rehearsal_v1_4_attempt1`; the immutable backup hashes were identical
before and after.

- SQLite `PRAGMA integrity_check`: `ok`.
- Canonical business-record hash matched the pre-stop value.
- Record counts matched.
- Target row was still HELD with actual 0 B.
- Present event chain remained create then held, with zero write-authorized
  events.
- v1.4 close call: **NOT RUN**.

SQLite structural integrity and present event consistency are separate checks;
neither is reported as absolute proof against historical event deletion.

## Exact evidence gap

`FIRST_BATCH_LAUNCH.json` records only the parent controller:

- controller PID 124614;
- start wall-clock `2026-10-24T01:38:52+08:00`;
- PPID 1, SID 124613, no TTY.

`run_first_batch.py` then invokes `run_sample_h5_gate.py` through
`subprocess.run`, creating a distinct child writer process. That child PID and
its `/proc/<pid>/stat` field 22 were not recorded by the controller, writer,
ledger row, ledger events, or stderr. The parent PID and wall-clock timestamp
cannot substitute for the required child identity. PID 370963 belongs to the
later recovery attempt and is unrelated.

C v1.4 correctly fails closed without the exact original writer PID and start
ticks. Therefore neither the cold-copy close rehearsal nor production close is
permitted with the currently available evidence.

## Pending decision

A new, reviewed proof interface or the original registered writer PID/start
ticks pair is required. Until then:

- do not run `close-held-uncreated`;
- do not start the v1.4 production scheduler;
- do not retry gate recovery;
- do not restore or overwrite the production database;
- do not start batch 0002, full H5 generation or training.

