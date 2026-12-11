# CL308 wave 1 — forecast version 5 (after gate R for seed 20261006)

Written 2026-11-20 18:56 +08:00 (clock read 18:56:44 before writing).

**Governing documents.**
- PROMPT_CL308_WAVE1_RESUME5.md, SHA 0c03b910…
- Reviewer ruling 1833 (9a9e5477…). Lines are now 40 h per seed, 80 h for the first two seeds, and 40 h for the third. Active time is counted; time waiting for a card is not.
- Ruling 2353 still applies: ledger rows 2c and 6 are not counted.

## Measured rate

R for seed 20261006 ran on GPU 1 from 17:40:07 to 18:55:09. The card was shared with another user's job at 88–99 % utilization.
- 2,344,300 rows in 4,462.7 s of worker time: 525 rows/s overall. The first half ran at about 400 rows/s.
- 20,785 adapter calls.
- Peak GPU memory 2.10 GB allocated, 3.94 GB reserved.

For the positive partitions, the write part is taken from gate K: about 0.29 h per partition for fsync'd shards plus index.

## Forecast

| Item | Charge | Median h (525 rows/s) | Pessimistic h (400 rows/s) |
|---|---|---:|---:|
| Counted so far: rows 0–1, 2a, 2b, 3–5, 7–16, plus resume 4/5 setup and review (17:32:55–17:40:07, 18:55:09–19:05) | S | 8.85 | 8.85 |
| Pin and pin check | S | 0.10 | 0.10 |
| **Shared** | | **8.95** (4.48 per seed) | **8.95** (4.48 per seed) |
| R (seed 20261006 measured; 20261007 the same) | seed | 1.24 | 1.63 |
| V: 2,427,836 rows, plus 5,858 shards written, read back and deleted | seed | 1.60 | 2.00 |
| Positives: 8 × (2,344,300 rows + 0.29 h writes) + 2 × (2,427,836 rows + 0.30 h writes) | seed | 15.4 | 19.4 |
| Seal plus §6 acceptance | seed | 2.00 | 2.40 |
| **Per seed** | | **24.7** (line 40) | **29.9** (line 40) |
| **Pair** | | **49.3** (line 80) | **59.8** (line 80) |

Both cases are under the new lines.

## Speed-ups allowed by RESUME5 item 3

- **Two cards.** Seed 20261007's R and V run on GPU 0 while seed 20261006's V runs on GPU 1, as two independent chains. This uses no code change and does not touch any number or batch.
  - Each card is admitted by the unchanged admission check: at least 8,192 MiB free, no training process, no other CL308 process on the card.
  - Active time per seed is unchanged, because the stages are the same. Wall-clock time drops.
- **I/O.** Stays at `-c3` while any other own task runs. At 18:56 the CL417 pull from 243 (`/home/thsxw/cl417_exposure`) was running.

The median forecast is redone before every stage. I stop and report if a projection or the measured time crosses 40 h per seed or 80 h for the pair.
