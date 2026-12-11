# CL308 wave 1 — per-partition forecasts for the positives on GPU 0 (stop basis per RESUME6)

Written 2026-11-20 22:22 +08:00. Dispatch: PROMPT_CL308_WAVE1_RESUME6.md, SHA 672919bf….

**Rule.** The 40 h per-seed and 80 h pair lines are report lines. A crossing is written into the next status record and does not stop the run. The run stops for time in only two cases:
- one positive partition's measured time exceeds 2 × its forecast below;
- the forecast for the first two seeds together exceeds 120 h.

**Basis.** Each forecast was set when the partition started: GPU 0, single chain, shared with another user's job.
- The rate comes from gate V for seed 20261007 on GPU 0: 2,427,836 actions, plus shard write, read-back and delete, in 2.54 h (19:39:32 → 22:12:45). That is 266 actions/s.
- A positive partition does the same forward work and writes its shards, but does no read-back comparison.

| Partition | Rows | Forecast h | Stop threshold h (2 ×) |
|---|---:|---:|---:|
| N1 a0–a3, N1b a0–a3 (each seed) | 2,344,300 | 2.45 | 4.90 |
| N2 a0–a1 (each seed) | 2,427,836 | 2.54 | 5.08 |
| Seal (each seed; CPU, two passes over about 35 GB) | — | 2.0 (seal and accept together) | — |

**Totals.** Positives come to about 24.7 h per seed. Per seed:

| Seed | Shared | R | V | Positives | Seal and accept | Total |
|---|---:|---:|---:|---:|---:|---:|
| 20261006 | 4.48 | 1.24 | 1.73 | 24.7 | 2.0 | about 34.2 h |
| 20261007 | 4.48 | 0.68 | 2.54 | 24.7 | 2.0 | about 34.4 h |

Pair forecast: about 68.6 h, under the 120 h stop line.
