# CL308 wave 1 — positive partitions: status record (RESUME7: one row per finished partition; time does not stop the run)

Basis for each forecast: records/PARTITION_FORECASTS_w1r5.md (2.45 h for N1/N1b, 2.54 h for N2), unless a row says otherwise.

Card occupancy on GPU 0 is that seen in the wait reads during the partition. The CL308 card is GPU-0b2c709a….

**Report lines** (RESUME6/7): 40 h per seed and 80 h for the pair. A crossing is recorded here and does not stop the run.

| # | Partition | Start | End | Stage h | Worker s | Forecast h | Rows | Shards + zero | Bytes | h5py (calls / refused) | GPU 0 co-occupancy | I/O and nice | New per-seed total forecast |
|---:|---|---|---|---:|---:|---:|---:|---|---:|---|---|---|---|
| 1 | 20261006 N1 a0 | 2026-11-20 22:16:06 | 2026-11-21 01:50:47 | 3.58 | 12,813.1 | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | waynecheng191 fast_grid (2 jobs, 86–100 % SM); aeon scensim (part of the time); CL417 smoke briefly at 23:12 (STOP_cl417card, archived 23:39) | idle until 23:38:21, then best-effort 4 (`ionice -p`); nice 19 throughout | see note 1 |

| 2 | 20261006 N1 a1 | 2026-11-21 01:50:48 | 2026-11-21 04:28:36 | 2.63 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |
| 3 | 20261006 N1 a2 | 2026-11-21 04:28:36 | 2026-11-21 05:52:12 | 1.39 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |
| 4 | 20261006 N1 a3 | 2026-11-21 05:52:13 | 2026-11-21 06:47:14 | 0.92 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |
| 5 | 20261006 N1b a0 | 2026-11-21 06:47:15 | 2026-11-21 07:59:33 | 1.21 | 4273.2 | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |
| 6 | 20261006 N1b a1 | 2026-11-21 07:59:33 | 2026-11-21 09:19:53 | 1.34 | 4772.4 | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |
| 7 | 20261006 N1b a2 | 2026-11-21 09:19:53 | 2026-11-21 10:33:00 | 1.22 | 4315.0 | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | see note 2 | best-effort 4, nice 0 (stage.sh after RESUME7) | see note 2 |

| 8 | 20261006 N1b a3 | 2026-11-21 10:33:01 | 2026-11-21 12:20:36 | 1.79 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | CL308 alone on GPU 0 | best-effort 4, nice 0 | unchanged (note 2) |
| 9 | 20261006 N2 a0 | 2026-11-21 12:20:38 | 2026-11-21 13:53 (worker end 13:52:53) | 1.53 | 5,518.3 | 2.54 | 2,427,836 | 5,858 + 0 | 3,584,157,592 | 0 / 0 | CL308 alone on GPU 0 | best-effort 4, nice 0 | unchanged (note 2) |
| 10 | 20261006 N2 a1 | 2026-11-21 13:53:56 | 2026-11-21 15:39:49 (worker end 15:39:01) | 1.76 | 6,298.4 | 2.54 | 2,427,836 | 5,858 + 0 | 3,584,157,592 | 0 / 0 | CL308 alone on GPU 0 | best-effort 4, nice 0 | seed 20261006 positives measured: 17.47 h stage time; the seal started at 15:39:54 |
| 11 | 20261007 N1 a0 | 2026-11-21 18:43:34 | 2026-11-21 20:03:47 | 1.34 | 4,793.1 | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | CL308 alone on GPU 0 | best-effort 4, nice 0 | unchanged (about 11-22 11:00) |
| 12 | 20261007 N1 a1 | 2026-11-21 20:03:47 | 2026-11-21 22:12:24 | 2.14 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | from about 21:00: waynecheng191 prec_grid and fast_grid, aeon aib.runner; load average about 40, iowait 10–18 % (21:34 read); slowed to about 2.4 s per window; no action (RESUME7) | best-effort 4, nice 0 | seed 20261007 forecast about 23–25 h; still under 40 h |
| 13 | 20261007 N1 a2 | 2026-11-21 22:12:25 | 2026-11-22 00:06:29 | 1.90 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | other users on GPU 0 (see row 12) | best-effort 4, nice 0 | unchanged |
| 14 | 20261007 N1 a3 | 2026-11-22 00:06:30 | 2026-11-22 01:49:33 | 1.72 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | waynecheng191 fast_grid, aeon scensim on GPU 0 (01:02 read) | best-effort 4, nice 0 | unchanged |
| 15 | 20261007 N1b a0 | 2026-11-22 01:49:34 | 2026-11-22 03:16:37 | 1.45 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | as row 14 | best-effort 4, nice 0 | unchanged |
| 16 | 20261007 N1b a1 | 2026-11-22 03:16:37 | 2026-11-22 04:22:39 | 1.10 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | as row 14 | best-effort 4, nice 0 | unchanged |
| 17 | 20261007 N1b a2 | 2026-11-22 04:22:39 | 2026-11-22 05:49:42 | 1.45 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | as row 14 | best-effort 4, nice 0 | unchanged |
| 18 | 20261007 N1b a3 | 2026-11-22 05:49:42 | 2026-11-22 07:36:45 | 1.78 | (log) | 2.45 | 2,344,300 | 4,972 + 886 | 3,440,144,648 | 0 / 0 | as row 14 | best-effort 4, nice 0 | unchanged |
| 19 | 20261007 N2 a0 | 2026-11-22 07:36:46 | 2026-11-22 09:02:47 | 1.43 | (log) | 2.54 | 2,427,836 | 5,858 + 0 | 3,584,157,592 | 0 / 0 | as row 14 | best-effort 4, nice 0 | unchanged |
| 20 | 20261007 N2 a1 | 2026-11-22 09:02:48 | 2026-11-22 09:46:49 | 0.73 | (log) | 2.54 | 2,427,836 | 5,858 + 0 | 3,584,157,592 | 0 / 0 | as row 14 | best-effort 4, nice 0 | seed 20261007 positives: 15.05 h stage time (18:43:34 to 09:46:49) |
**Note 1** (after partition 1, written 2026-11-21 01:55).

Window rates during partition 1:
- 22:16–23:38, idle I/O class on a sdb about 88 % busy: about 6.7 s per window;
- 23:39–23:59, best-effort: 3.1 s;
- 00:24–01:09: 1.1 s.

Positives forecast: if the remaining 19 partitions take 2.5–3.6 h each, the positives total 2.5–3.6 h × 10 per seed = 25–36 h per seed.

Per-seed total forecast (4.48 shared + R + V + positives + seal and accept 2.0):

| Seed | Forecast | Report line |
|---|---|---|
| 20261006 | 34.5–45.5 h | 40 h |
| 20261007 | 34.7–45.7 h | 40 h |

Pair: 69–91 h, against the 80 h report line.

The upper end crosses both report lines. That is recorded here, and the run continues per RESUME7.

**Note 2** (written 2026-11-21 10:49, after partitions 2–7; SSH from this machine was down from about 02:28 to 10:46, and the chain on 241 ran on unattended).

**Measured times.** Partitions 2–7 took 2.63, 1.39, 0.92, 1.21, 1.34 and 1.22 h. Every one after partition 2 was under its 2.45 h forecast.

**GPU 0 occupancy.**
- Overnight the other users' jobs ended one by one.
- At the 10:48 read, the CL308 worker was the only process on GPU 0.
- CL417's M_X training stays on GPU 1.
- No `STOP_cl417card` has been written since 23:39.

**Rows, shards and bytes.** For N1 a1–a3 they are taken from the per-partition log lines at report time. The table shows the expected values, which the seal will verify.

**Remaining work.**
- Seed 20261006: N1b a3 (running since 10:33:01; 1,483 of 5,858 windows at 10:48), N2 a0 and a1, then seal and accept.
- Seed 20261007: all 10 partitions, then seal and accept.

**Forecast.** At the latest rate, about 1.2–1.4 h per partition and about 2 h per seal plus accept, everything should finish about 20 h from now, around 2026-11-22 07:00.

| Seed | Shared | R | V | Positives | Seal and accept | Total |
|---|---:|---:|---:|---:|---:|---:|
| 20261006 | 4.48 | 1.24 | 1.73 | 16.1 (12.29 measured + about 3.8 still to run) | 2.0 | about 25.6 h |
| 20261007 | 4.48 | 0.68 | 2.54 | about 13 | 2.0 | about 22.7 h |

Pair: about 48 h. This is now under both report lines (40 h per seed, 80 h for the pair). The upper-end crossing recorded in note 1 no longer applies.

**Seed 20261006 seal and acceptance** (written 2026-11-21 19:16).

- **Seal:** 15:39:51 → 17:59:23 (2.33 h).
  - All 10 partitions had 0 failures.
  - 51,532 files.
  - SEED_MANIFEST_20261006 SHA-256 48dff7403e9a3895604281c71503143367da27a8372b10679c1b86653a67e7d8.
  - h5py 0 / 0.
- **§6 acceptance:** 17:59:24 → 18:42:48 (0.72 h). passed: true. h5py 0 / 0.
- **Seed 20261007:** its positives started at 18:43:34. N1 a0 had 3,027 of 5,858 windows at 19:15.

**Forecast.** All seed 20261007 stages should finish about 2026-11-22 11:00. That is 10 partitions at about 1.1–1.5 h each, then a seal of about 2.3 h and acceptance of about 0.7 h.

| Seed | Total | Breakdown |
|---|---:|---|
| 20261006 (measured) | about 27.2 h | shared 4.48 + R 1.24 + V 1.73 + positives 17.47 + seal 2.33 + acceptance 0.72 (stage times; the ledger rows give the exact active time) |
| 20261007 (forecast) | about 22 h | |

Both seeds are under the 40 h per-seed report line.

**Seed 20261007 seal** (written 2026-11-22 10:16).

- 09:46:49 → 10:06:4x (about 0.33 h). All 10 partitions had 0 failures. 51,532 files.
- SEED_MANIFEST_20261007 SHA-256 9069d6b8e87954bf30d196c0dbaaaa1eeb16612516d8c140426451ca37d90037.
- SEED_SEAL_20261007.json 88735d965f8792a72d9c8828cf850a0814ea7988cb6ef42c5c00ded51345a423.
- h5py 0 / 0.
- Much faster than seed 20261006's 2.33 h: the partitions had just been written and were still in the page cache. This is an inference, not measured.
- §6 acceptance started 10:06:49.
