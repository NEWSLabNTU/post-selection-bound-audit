# CL308 wave 1 — forecast version 2 (during gate K)

Written 2026-11-19 13:52 +08:00. The allocation rule is unchanged from v1: shared work is split half to each seed and counted once in the pair total.

## What changed since v1

- **Roster:** 110 s.
- **P/T/U:** 1,983 s (0.55 h). Faster than the 2 h in v1, because CPU is available to the single worker.
- **K is disk-bound under `ionice -c3`.**
  - The first two partitions took 20.6 min (with the restart test) and 17.5 min.
  - The worker spends most of its time in uninterruptible disk wait (`D` state, `folio_wait_bit_common`). It used 185 s of CPU in 3,390 s. The writes are fsync'd shard writes on `/home` (sdb), while other processes read about 48 MB/s from that disk.
  - The I/O class is fixed by ruling 3, and the fsync'd atomic commit is the production writer that K exists to test. Neither is changed to save time.
- **Training protection:** the first two complete epochs after T0 were epoch 54 (32.13 min) and epoch 55 (35.74 min). Their mean, 33.94 min, is under the 41.92 min line, so the first-two criterion passed. It is rechecked at every stage entry.

## Re-forecast (measured rates where available)

| Item | Charge | Hours |
|---|---|---:|
| Elapsed so far (11:47:13 → 13:52, plus the 0.25 h allowance) | S | 2.33 |
| K: 18 remaining partitions × ≈18 min (3.4–3.6 GB fsync'd writes each under idle I/O) | S | 5.4 |
| Pseudo-truth (2 × 2,427,836 actions, CPU, nvme reads) | S | 1.5 |
| Stub rehearsal, review, pin, pin check | S | 0.4 |
| **Shared total** | | **9.6** (4.8 per seed) |
| R: 20,773 calls, no writes | seed | 0.7 |
| V: 22,165 calls plus 5,858 temporary shards (≈3.6 GB) written, read back and deleted | seed | 1.0 |
| Positives: 8 × (A calls ≈ 35 min + writes ≈ 17 min) + 2 × (C calls ≈ 37 min + writes ≈ 18 min) | seed | 8.8 |
| Seal plus §6 consumer acceptance (two full reads of ≈35 GB on sdb, idle I/O class) | seed | 2.0 |
| **Per seed** (4.8 + 12.5) | | **17.3** |
| **Pair** (9.6 + 2 × 12.5) | | **34.6** |

Both limits still hold, but the per-seed margin is about 0.7 h. Seconds per GPU call are not yet measured on this card under current load. The forecast is redone with measured values after gate R for seed 20261006, and again before each partition. I stop and report if any projection crosses 18 h for a seed or 36 h for the pair.
