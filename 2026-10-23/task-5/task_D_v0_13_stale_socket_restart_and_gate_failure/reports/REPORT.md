# Task D v0.13 — stale socket recovery and first-batch gate result

## Outcome

The authorized stale-socket recovery and the single v1.2 restart retry succeeded. The fixed first-batch gate then ran once and failed closed during AutoBot identity acceptance. It was not retried. Wayformer was never reserved or started, and no scene conversion, batch 0002, full H5 build, or training was started.

## Stale socket and scheduler restart

All three user-required preconditions were met before the rename:

- No same-EUID `production_entry ... serve` process used the production configuration.
- `ss -xlH` had no listener at the exact production socket path.
- The only executed `connect_ex` returned `111 / ECONNREFUSED`.

An earlier Python probe had a quoting-induced `SyntaxError` before reaching `connect_ex`; therefore it performed no socket connection. The one real connection probe was the `ECONNREFUSED` call above.

The old socket was not deleted. It was renamed in place to:

`/mnt/disk1/thsxw/unitraj_av2_v1/runtime/cross_stage_scheduler_v1/scheduler.sock.stale_20261024T121342_plus0800`

Its inode `474367850`, mtime `2026-10-24 01:25:20.964657264 +0800`, size `0`, and socket type were unchanged after the rename. The source name became absent and the destination had not existed before the move.

The one permitted v1.2 restart retry succeeded. Scheduler PID `893054` has `PPID=1`, SID `893054`, no TTY, and is the only opener of the production SQLite, WAL, SHM, and new socket. Scheduler stdout and stderr were both empty. Startup did not alter business state: canonical SHA remained `35919e93832929e68b3456cd7500ba3e723ed8b03596c30d6cd8205905032455`, with counts `8 reservations / 11 artifacts / 8,815 events / 3 budgets / 2 metadata`.

## Gate execution

The one-shot controller started detached as PID `896652` (`PPID=1`, no TTY, stdin `/dev/null`) and reached `AUTOBOT_RUNNING`. It used CPU only, worker 1, the shared reservation sizing, the already committed 1,416 scenes, and the frozen eight-anchor sample. The old HELD token remained untouched and fully charged.

AutoBot produced all 292 expected target identities:

- expected: 292
- actual: 292
- missing: 0
- unexpected: 0
- duplicate triples: 0

The separate ego-to-`metadata.sdc_id` check passed for seven anchors and failed for one:

- recording: `2021.08.18.06.42.12_veh-51`
- anchor: `1629269771999923`
- scenario: `dad2abb4a5945939`
- `metadata.sdc_id`: `ego`
- actual exact count: `0`

The frozen sample itself records 30 eligible IDs for this anchor and does not contain the literal `ego`. Thus its 292 expected triples omit this ego triple, while the gate independently requires one exact ego record for every one of the eight anchors. This is a frozen-input versus gate-contract mismatch, not a missing requested target: the requested 292 triples matched exactly.

The writer correctly called `hold` and exited 1 with `RuntimeError: sample identity gate failed`; the controller then exited 1 with `FAILED_NO_CONTINUATION`. No retry was attempted.

The AutoBot output is preserved on the server:

- `0.h5`: 199,906,824 logical bytes; SHA-256 `9c7f32f9d11fb28e2911414d308fc75b2bca640a39723d9f318cd7624cb41c80`
- `file_list.pkl`: 331,696 bytes
- `gate_report.json`: 4,028 bytes
- allocated output tree / ledger actual: 200,314,880 bytes

The new AutoBot reservation `c7544df5afc64bd6982c8eba301bb34e` is now `HELD`, reserved `1,073,807,360` bytes with actual `200,314,880` bytes. The old token `973eb53b534e4845af2ae608751484f2` remains `HELD`, reserved 1 GiB with actual 0. Wayformer was not reserved.

Post-failure business state is `9 reservations / 11 artifacts / 8,819 events / 3 budgets / 2 metadata`, SHA `e5be5708c0829a888629669d20b2c4eb40175c5bd1e13854109cb0270211c6c4`. The scheduler remains running as the unique writer.

## Blocking decision

Further action requires new explicit direction because changing either the frozen sample or the eight-of-eight ego assertion changes the approved gate semantics. The new AutoBot HELD reservation is not covered by the exception for the old zero-write token. No cleanup, close, retry, Wayformer run, second batch, full H5 generation, or training was performed.

## Evidence

- `server_results/launch_v1_2_held_recovery_retry1_20261024_121342/`
- `server_results/server_launch/`
- `server_results/task_D_train_s02_batch_0001_gate_recovery_v0_12_attempt1/`
- `server_results/autobot_gate_report.json`
- `reports/RESULT.json`

