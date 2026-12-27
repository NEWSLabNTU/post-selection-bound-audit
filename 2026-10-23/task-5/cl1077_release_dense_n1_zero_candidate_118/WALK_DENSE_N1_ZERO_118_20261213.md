# WALK: DenseTNT zero-amplitude N1 (gate R arm) on 118, entry r4, by window shards

Written by 科研（8）from the code of `n0_ledger_r4.py` (b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461), read in full. The job script that calls it does not exist yet; its rows are requirements, not readings. No truth is read anywhere on this path. Nothing here is spent that is not returned except card time on 118.

| Step | Inputs | State left for the next step | Can fail here | If it fails | Exercised by |
|---|---|---|---|---|---|
| 1 Job start, per shard (job script, tmux on 118) | card table, `/` free space, shard window list | shard output dir name not yet existing | card busy; space under the floor | nothing written; wait or report | 12-11 job `x118_job.sh` did the card check; the space floor is new: not exercised |
| 2 Entry start: window table digest, r4:389 | `windows.jsonl` on /mnt/renegade | none | digest differs | stop; nothing written | 12-11 on 118 with r1, same table |
| 3 Output dir created, r4:391 | shard dir name | empty dir | dir exists | stop; engineering (new name) | precheck CL1076 step 4 with r4 |
| 4 Weight read and identity, r4:395 and r4:167 | `last.pt` of the seed | model on the card | identity assert; out of memory | stop; nothing but an empty dir | 06 on 118 with r1 (12-11); 07 and 08 only in the CL1076 dry run on CPU |
| 5 Arm database and metadata, r4:417 | entry digest, action code digest | `N1_0.sqlite` with metadata | disk | stop | r4 on PC stand-in only; on 118 by the positive control (step 9) |
| 6 Per window: payload read and digest, r4:449-450 | scene files | scene in memory | missing or changed payload | stop this shard | 12-13 11:16 payload check (5,858 ok) |
| 7 Per draw: plan r4:459, input r4:477, forward r4:485, finite check r4:491, insert r4:494 | roster, zero displacement on the 0.1 m stream | rows of this window | assert on non-finite output; card error | this shard is void; redo the shard | 12-11 on 118 with r1, 53,723 draws, 95 windows; r4 on 118: not exercised before step 9 |
| 8 Per window: commit r4:504, input digest unchanged r4:509, timing line r4:510 | | committed rows; timing.jsonl | digest assert | this shard is void | as step 7 |
| 9 Positive control (first thing run): r4 `N1:0` on the 95 first-hour windows of seed 06 against the 12-11 r1 rows on 118 | `/home/thsxw/dense_x118_20261211/run/N1_0.sqlite` | none | rows not bitwise equal | stop before any shard; report | this step is the exercise of r4's N1:0 path on 118 |
| 10 Shard end: row counts r4:517, receipt r4:523 | | `receipt.json` with file digests | count assert | shard void | 12-11 (r1) |
| 11 Shard check (executor's script, CPU): keys; each N1:0 row against the 118 S0 row of its window (bitwise expected) and against the 133 main-ledger S0 row (gate R reading) | S0 rows from CL1076 steps 4 and 5 | check json per shard | keys wrong; not bitwise equal to 118 S0 | stop that seed, keep everything | 12-11 `compare_first_hour.py` did the 133 side on 95 windows; the 118 side by `check_zero_arms.py` |
| 12 Next shard, same card | | | | | |

Waits: step 1 waits for a card with no compute process; nothing has been spent when the wait begins. No other wait.

Checks after a spend: none; a shard is the unit and can be redone.

Shared resources: `/` on 118 is shared with other lines (115.15 GB free at 11:16 by the executor's readiness report). Not managed by a margin on a rate: the job reads the free space before each shard and does not start one under the floor given in the release; it never deletes.

Fixture differences: the PC stand-in used a small model and synthetic scenes; real weights, real scenes and the card are first met in CL1076 (S0) and in step 9 (N1:0).

Rows marked "not exercised" all lie before any irreversible step; step 9 exercises the r4 N1:0 path before the first shard.
