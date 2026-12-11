# CL308 wave 1 — forecast version 4 (before resume w1r2)

Written 2026-11-20 10:46 +08:00, by the clock at the time of writing.

## Governing documents

- PROMPT_CL308_WAVE1_RESUME2.md, SHA 0a09d25a…
- Ruling 2353 (af256c88…): the two voided K runs stay recorded but are not counted against the time lines. These are ledger row 2c (1.73 h) and row 6 (7.40 h).
- Ruling 0025 (34d265b1…): the line is judged on the median-case forecast, and the pessimistic case is also given.
- Lines: 24 h per seed, 48 h for the first two seeds.

## Conditions measured at 10:45–10:46 (#654–#656)

**Training.** Training of seed 20261008 ended normally:
- PID 588710 is gone;
- terminal.json has `state: completed_finished`;
- the `epoch=100` checkpoint landed at 10:43:52;
- RUN_LINEAGE.jsonl has 100 `checkpoint_complete` records.

The training protection line no longer applies.

**GPUs.** Both cards are idle, with 20–22 MiB used and about 32 GiB free each.

**Load average:** 31.1, from other users.

**Our other processes:** only `formal_scheduler.py` (PID 2877717). It is idle, at 0.0 % CPU and up 404,070 s. It launched the three training runs. Because it is still alive, the CL308 worker stays at `ionice -c3`, which is the conservative reading of ruling 0025 item 4.

**Not running:** CL307, CL286, and the formal forward for seed 3. CL286's last file is a preflight report written at 04:02.

## Gate K rate

Measured on run w1r1 while training was running:
- 19 complete partitions took 386.2 min, a mean of 20.3 min each.
- The median is 17.5 min and the range is 12.1–56.1 min.

| Case | Basis | K total |
|---|---|---:|
| Median case | Median of the 19 partitions, 17.5 min | 20 × 17.5 = 5.83 h |
| Pessimistic case | w1r1's mean including the partial 20th partition (7.40 h / 19.87 = 22.3 min); 1.17 × the v3 central rate also applied to the other sdb-bound parts | 7.45 h |

## Hours counted toward the line

| Item | h |
|---|---:|
| Ledger rows 0, 1, 2a, 2b, 3 | 1.50 |
| Ledger rows 4, 5, 7 | 0.19 |
| Resume-2 reading and setup, 00:31:38–00:36:54 | 0.09 |
| Resume-2 active time from 10:29:53 to launch (about 10:50) | 0.34 |
| **Counted so far** | **2.12** |

Not counted:
- Rows 2c and 6, per ruling 2353.
- The wait for the end of training (00:36:54–10:29:53). It was blocked by ruling 4 of 14:49 and is treated like the 14:46–16:12 gap.

## Forecast

| Item | Charge | Median h | Pessimistic h |
|---|---|---:|---:|
| Counted so far | S | 2.12 | 2.12 |
| K from scratch, 20 partitions | S | 5.83 | 7.45 |
| Pseudo-truth on 241 | S | 1.50 | 1.50 |
| Stub rehearsal, R review, pin, pin check | S | 0.40 | 0.40 |
| **Shared** | | **9.85** (4.93 per seed) | **11.47** (5.74 per seed) |
| R | seed | 0.70 | 0.70 |
| V | seed | 1.00 | 1.07 |
| Positives | seed | 8.77 | 9.26 |
| Seal plus §6 acceptance | seed | 2.00 | 2.34 |
| **Seed-specific** | | **12.47** | **13.37** |
| **Per seed** | | **17.4** (line 24) | **19.1** (line 24) |
| **Pair** | | **34.8** (line 48) | **38.2** (line 48) |

Both cases are under both lines, so the resume goes ahead.

The median forecast is redone after every K partition and before every later stage. I stop and report if the median case crosses 24 h for a seed or 48 h for the pair.
