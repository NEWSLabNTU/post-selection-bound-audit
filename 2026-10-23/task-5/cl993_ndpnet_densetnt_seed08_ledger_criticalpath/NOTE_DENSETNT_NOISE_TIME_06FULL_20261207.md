# DenseTNT WOMD ledger and noise times recomputed from the finished 06 ledger

Written 2026-12-07 19:2x by the NDPNet/DenseTNT coordination session at the request of the coordinator「科研（6）」. Replaces the DenseTNT duration cells of `CRITICAL_PATH_NDPNET_DENSETNT_20261206.md` (rows L1, L4, L7, N1, N2), which used the unstable start rate of 14.76 forwards/s. That file is not changed. Every number below is printed by a saved script; the outputs are named.

## Measured rate of the 06 ledger

`dense07_concurrency/tools/rate_segments06.py` → `dense07_concurrency/records/rate_segments06_01.txt`:

| Segment | Rows | Rows/s |
|---|---|---|
| 12-06 14:58:52 → 12-07 00:17:27 | 668,074 | 19.93 |
| 00:17:27 → 01:16:09 (two readings) | 70,938 | 18.61–20.35 |
| 01:16:09 → 11:24:17 (finished, exit 0) | 2,560,242 | 70.17 |
| Whole run, 20.42 h | 3,299,254 | 44.87 |

- The rate rose about 3.5 times after 01:16. When it rose is unknown: there is no reading between 01:16 and 19:04.
- Window size does not explain it. Windows 1–1,209 average 611.3 actions; windows 1,210–5,858 average 550.7 (`tools/window_mix06.py` → `records/window_mix06_01.txt`).
- What did change on the host: until 01:16 another user's process held the card at 72–92 % and the load average reached 39. At 19:04 the card had no compute process and the load average was 3.12 (`records/server_06_solo.txt`). That this change caused the speed-up is an inference: no reading covers the moment it happened.

## Recomputed times (forwards per seed from `cl991…/outputs/K31_COUNTS.txt`; tool `tools/ledger_total_r2.py`)

| Per seed | At 19.93/s (card shared) | At 44.87/s (whole-run mean) | At 70.17/s (after 01:16) | Old, at 14.76/s |
|---|---|---|---|---|
| Main ledger, 3,299,254 | 46.0 h | 20.4 h | 13.1 h | 62.1 h |
| Noise reading subset, 12,591,428 | 175.5 h | 78.0 h | 49.8 h | 237.0 h |
| Remaining noise amplitudes, 17,978,760 | 250.6 h | 111.3 h | 71.2 h | 338.4 h |

Three seeds of DenseTNT, main ledger plus noise reading subset, on one card: 664.4 h, 295.1 h or 188.7 h respectively (27.7 d, 12.3 d, 7.9 d). The figures are in `outputs/LEDGER_TOTAL_DENSETNT_06FULL_SHARED.txt`, `_MEAN.txt` and `_LATE.txt`.

## Can the noise subset be converted from the main-ledger rate in proportion?

Only as a range, for three reasons:

1. **No noise entry exists yet** (row N0 of the critical path table). The proportional conversion assumes a noise forward does the same work as a main-ledger forward. For the main ledger that work is: one window's preprocessing, one action applied through the shared action code, one model call, and one database row of about 8.8 kB. The main ledger is CPU-bound: the writer used one core (`records/server_02_solo.txt`). So if the noise entry writes a smaller row, or batches several perturbations per model call, its rate can differ from the main rate in either direction. Its first hour on the target card is the only direct basis.
2. **The host state moved the main rate by 3.5×** with the same code and a similar window mix. A single rate therefore stands for a host state, not for the model. The 44.87/s mean mixes the two states.
3. **The amount of work is exact.** The forward counts per seed come from the K31 counts, not from an estimate. Only the rate is uncertain.

What I would use until a measurement exists: 78.0 h per seed for the noise subset (the whole-run mean), with the range 49.8–175.5 h.

Two measurements narrow it:
- The 07 ledger now starts alone on the idle 133 card, after its 118 receipt passes (expected after 20:14). Its first hour gives an uncontended main rate tonight.
- The first hour of the noise entry, once N0 exists.
