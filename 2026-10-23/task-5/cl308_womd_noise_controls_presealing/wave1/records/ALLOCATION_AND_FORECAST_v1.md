# CL308 wave 1 — allocation of shared work and forecast, version 1 (before any work on 241)

Written 2026-11-19 11:50 +08:00 (local clock reading 11:49:49 just before writing). No command has been sent to 241 for CL308 yet.

## Allocation rule (ruling 1, RULINGS_BY_REVIEWER_2026-11-19_round23.md §4 item 1; dispatch item 1)

- **Shared work** is charged half to 20261006 and half to 20261007, and once to the pair total. It covers: local reading, code writing and packaging; deployment; confinement setup and the denial test; gates P, T, U, K; the pseudo-truth array kernel with its hand fixtures; stub rehearsals; the code pin. Host admission checks and resource probes made for both seeds are also shared.
- **Seed-specific work** is charged to its own seed only. It covers: gate R and gate V for that seed (including any R investigation); the ten positive partitions; per-seed verification, the seed seal and the §6 acceptance check.
- **Excluded:** time waiting for an eligible card. Any single uninterrupted wait over 12 h is reported once.
- **Limits:** 18 active hours per seed and 36 for the pair. Both are checked at admission and again before each stage.
- **Ledger:** a monotonic active-time ledger (`ACTIVE_TIME_LEDGER.md`) records every stage. Active time starts at 2026-11-19T11:47:13+08:00, the first clock reading in this session. The reading and hash checks before that took a few minutes. They are covered by a fixed 0.25 h charged to shared work, which is an upper allowance, not a measurement.

## CL250 rate calculation (spec §5)

- CL250 phase B forward rates: 2,505,514 rows in 3,041.750 s (seed 20261006) and in 2,710.961 s (20261007), i.e. 824–924 rows/s. These timings include ledger I/O and checks.
- Spec §5 scaling for a shared R pass: 28,382,208 × (2,710.961 … 3,041.750) / 2,505,514 / 3,600 = **8.53–9.57 h of forward-path work per seed.**
- The forward cost is driven by batch calls more than by rows (batches never mix windows). The batch counts A = Σ ceil(kL/128) and C = Σ ceil((1+k+kL)/128) will be computed from the authenticated roster. The forecast will then be redone with 9A + 3C calls per seed (merged R) and the measured seconds per call.

## Stage forecast v1 (conservative; refined after the roster and first timings)

| Stage | Charged to | Forecast (h) |
|---|---|---:|
| Pre-start reading allowance | shared | 0.25 |
| Local reading, code, packaging, local tests | shared | 4.0 |
| First connection, admission, confinement and denial test | shared | 0.5 |
| Roster authentication and identity map (single thread) | shared | 0.5 |
| P, T, U (single thread, vectorized reference) | shared | 2.0 |
| K (echo stub through the production writer and reader, 20 partitions) | shared | 3.0 |
| Pseudo-truth array kernel (2 seeds × 2,427,836 actions) and hand fixtures | shared | 2.0 |
| Stub rehearsal of the real-mode-only lines; code pin | shared | 0.75 |
| **Shared subtotal** | half to each seed | **13.0** (6.5 per seed) |
| R (one merged pass) + V, per seed | seed | 2.0 |
| Positive partitions N1 ×4, N1b ×4, N2 ×2, per seed (8A + 2C at CL250 rates, upper bound) | seed | 8.2 |
| Verification, seal, §6 acceptance, per seed | seed | 0.7 |
| **Per-seed total** (6.5 shared + 10.9 own) | | **17.4** |
| **Pair total** (13.0 + 2 × 10.9) | | **34.8** |

The v1 forecast passes both limits (17.4 ≤ 18 per seed, 34.8 ≤ 36 for the pair), but the margin is under one hour per seed. The main uncertainty is the GPU seconds per call under current host load. The forecast is redone after the first connection (roster counts, admission) and again after gate R measures the actual rate. If the rate projects over a limit, I stop before the positive forwards and report. I do not drop gates or amplitudes to fit.
