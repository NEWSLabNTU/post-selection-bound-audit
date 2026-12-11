# CL308 wave 1 — active-time ledger (monotonic, cumulative across restarts)

Times are clock readings taken when each entry was written: local +08:00. 241 runs about 0.54 s ahead of local, ±1.15 s.
Charge codes: S = shared (half to each seed, counted once in the pair total); 06 / 07 = seed-specific.
No time was spent waiting for an eligible card, so none is excluded.

| # | Stage | Start | End | Hours | Charge | Evidence |
|---:|---|---|---|---:|---|---|
| 0 | Pre-start reading and hash checks (allowance, not measured) | — | 11:47:13 | 0.25 | S | ALLOCATION_AND_FORECAST_v1.md |
| 1 | Reading, allocation, first connection (#555), sandbox and denial test (#556), inspection (#557), local code and synthetic tests, deploy (#558) | 11:47:13 | 12:15:59.6 | 0.48 | S | ssh_calls.jsonl |
| 2a | Roster on 241 (PASS; worker 110.2 s) | 12:15:59.6 | 12:17:59.7 | 0.03 | S | GATE_ROSTER 284c31d2… |
| 2b | P/T/U on 241 (PASS; worker 1,983.2 s) | 12:17:59.7 | 12:52:01.0 | 0.57 | S | GATE_P/T/U |
| 2c | K on 241: 3 of 20 partitions PASS, yield at the boundary of 20261006 / N1 / a3, window 2,125 | 12:52:01.0 | 14:36:03.3 | 1.73 | S | k.log, stages.log, YIELD |
| 3 | Stop evidence, receipt fetch (#579, #580), report | 14:36:03 | 14:46 | 0.17 | S | REPORT_CL308_WAVE1.md |
| | **Total** | | | **3.23** | S | 1.62 h charged to each seed; 3.23 h counted once in the pair total |

My local session dropped between about 14:07 and 14:34 (ssh_log #570 and #574 returned rc 255). Gate K kept running on 241 during that gap, and the time is counted in row 2c.

## Resume run w1r1 (PROMPT_CL308_WAVE1_RESUME 7cf478b7…, RULINGS 1449 5634f7cf…; new lines 24 h per seed, 48 h for the pair)

The time between 14:46 and the resume dispatch (waiting for the ruling) is not active time and is not counted.

| # | Stage | Start | End | Hours | Charge | Evidence |
|---:|---|---|---|---:|---|---|
| 4 | Reading resume dispatch and rulings, hash checks (allowance, not measured) | — | 16:12:07.98 | 0.05 | S | — |
| 5 | Read-only precheck (#621–#623), forecast v3, resume script; #624 = code check, K inventory/delete, YIELD retired, chain A2 launched | 16:12:07.98 | 16:16:55.4 | 0.08 | S | ssh_calls.jsonl, RESUME_w1r1.json f336fdfa… |
| 6 | K run w1r1 from scratch: 19 of 20 partitions finished, 0 failures; the 20th (20261007 / N2 / a1) yielded at window 5,070 of 5,858. Operator-side waits ran alongside it (#625, #629–#644; #625, #629–#631, #634, #637 had SSH resets) | 16:16:55.4 | 23:41:09.8 | 7.40 | S | k.log, stages.log, k.start/k.end |
| 7 | Second yield (training epochs 76, 77 average 48.48 min), stop evidence (#645), fetch (#646), report | 23:41:09.8 | 23:44:42 | 0.06 | S | REPORT_CL308_WAVE1_RESUME.md |

## Resume run w1r2 (PROMPT_CL308_WAVE1_RESUME2 0a09d25a…; rulings 2353 af256c88…, 0025 34d265b1…)

Per ruling 2353, rows 2c (1.73 h) and 6 (7.40 h) stay recorded but are **not counted** against the 24 h / 48 h lines. Every other row counts.

The wait for the end of training, 00:36:54–10:29:53, is not active time. During it CL308 was blocked by ruling 4 of 14:49, and the only activity was a local poll (WAIT_TRAINING_END_w1r2.jsonl). It is treated like the 14:46–16:12 gap. The local loop also hung during this window: it made no polls between 00:33 and 10:30.

| # | Stage | Start | End | Hours | Charge | Evidence |
|---:|---|---|---|---:|---|---|
| 8 | Reading the dispatch and bound files, starting the local wait (#647–#649, including the CR-parse fix) | 00:31:38 | 00:36:54 | 0.09 | S | WAIT_TRAINING_END_w1r2.jsonl |
| 9 | Local wait restarted, poll (#650–#654, end (a) at 10:45:36); section 1 (#655, #656); forecast v4; cleanup and launch (#657) | 10:29:53 | 10:46:56.7 | 0.28 | S | ssh_calls.jsonl, RESUME_w1r2.json 59d7153e… |
| 10 | K w1r2, from scratch: 20/20 partitions, PASS (GATE_K e72a4b20…, worker 20,968.1 s) | 10:46:56.7 | 16:37:08.9 | 5.84 | S | k.log, stages.log |
| 11 | Pseudo-truth on 241: PASS (GATE_PSEUDOTRUTH b8aec954…, worker 1,020.8 s) | 16:37:08.9 | 16:55:09.4 | 0.30 | S | pseudo.log |
| 12 | Chains B, B2 and B3: stub rehearsals (reh_r rc 2 and reh_v rc 4 by construction; the three reh_pos runs rc 0); real r_20261006 rc 3 (ImportError: the tensorflow block in find_spec) | 16:55:09.4 | 17:02:35.9 | 0.12 | S | stages.log, r_20261006.log |
| 13 | Stop evidence (#680, #682), fetch (#681), report | 17:02:35.9 | 17:06:44 | 0.07 | S | REPORT_CL308_WAVE1_RESUME2.md |

## Resume 3 (PROMPT_CL308_WAVE1_RESUME3 13ae51e7…)

| # | Stage | Start | End | Hours | Charge | Evidence |
|---:|---|---|---|---:|---|---|
| 14 | Reading the dispatch and gate record; local code change; per-function digests; local pre-checks and harness; smoke and deploy scripts; #683 connect abort; VPN redial once | 17:16:59 | 17:23:14 | 0.10 | S | resume3/, ssh_calls.jsonl |
| 15 | On 241: #684 (code and log checks, deploy, R stop archived, guard check PASS, smoke FAIL at getpass.getuser); #685 (diagnostic: h5py import in UniTraj, STOP_smoke); #686 fetch; #687 read-only h5py and cache probe | 17:23:14 | 17:27:26 | 0.07 | S | fetched/stop4 |
| 16 | Report | 17:27:26 | 17:29:06 | 0.03 | S | REPORT_CL308_WAVE1_RESUME3.md |

## Resumes 4–7 (RESUME4 babba771…, RESUME5 0c03b910…, RESUME6 672919bf…, RESUME7 ad747895…)

Lines: from RESUME5 and ruling 1833, 40 h per seed and 80 h for the pair. From RESUME6 and RESUME7, those are report lines only; time does not stop the run.
Rows 21–22 overlap rows 20 in wall-clock time: two chains ran on two cards. Each row is charged to its own seed.

| # | Stage | Start | End | Hours | Charge |
|---:|---|---|---|---:|---|
| 17 | Resume 4: dispatch, h5py use-guard and sandbox env, local tests, deploy, smoke a1 PASS (#690), GUARD_CHANGE_RECORD, chain B4 launch (#691) | 2026-11-20 17:32:55 | 2026-11-20 17:40:07 | 0.12 | S |
| 18 | R 20261006 (GPU 1; PASS, GATE_R ef62b506…; STOP_forecast written 18:27, R ran to its end) | 2026-11-20 17:40:07 | 2026-11-20 18:55:09 | 1.25 | 06 |
| 19 | Resume 5: R review, STOP_forecast archived, forecast v5, two chains launched (#721, #723) | 2026-11-20 18:55:09 | 2026-11-20 18:57:11 | 0.03 | S |
| 20 | V 20261006 (GPU 1; PASS, e7e710f0…) | 2026-11-20 18:57:11 | 2026-11-20 20:41:22 | 1.74 | 06 |
| 21 | R 20261007 (GPU 0; PASS, 9128af79…) | 2026-11-20 18:57:31 | 2026-11-20 19:39:32 | 0.70 | 07 |
| 22 | V 20261007 (GPU 0; PASS, 118c61a3…) | 2026-11-20 19:39:32 | 2026-11-20 22:12:45 | 2.55 | 07 |
| 23 | pin + pincheck (CODE_PIN 4da65dcd…) | 2026-11-20 22:13:30 | 2026-11-20 22:15:30 | 0.03 | S |
| 24 | CL417 retraining on GPU 1: STOP_cl417card, the per-seed chains blocked, single GPU-0 chain launched | 2026-11-20 22:15:30 | 2026-11-20 22:16:06 | 0.01 | S |
| 25 | Positives 20261006 (10 partitions; STATUS_POSITIVES_w1r7.md rows 1–10) | 2026-11-20 22:16:06 | 2026-11-21 15:39:49 | 17.40 | 06 |
| 26 | Seal 20261006 (PASS; manifest 48dff740…) | 2026-11-21 15:39:51 | 2026-11-21 17:59:23 | 2.33 | 06 |
| 27 | §6 acceptance 20261006 (PASS) | 2026-11-21 17:59:23 | 2026-11-21 18:43:34 | 0.74 | 06 |
| 28 | Positives 20261007 (10 partitions; rows 11–20) | 2026-11-21 18:43:34 | 2026-11-22 09:46:49 | 15.05 | 07 |
| 29 | Seal 20261007 (PASS; manifest 9069d6b8…) | 2026-11-22 09:46:49 | 2026-11-22 10:06:49 | 0.33 | 07 |
| 30 | §6 acceptance 20261007 (PASS) | 2026-11-22 10:06:49 | 2026-11-22 10:31:50 | 0.42 | 07 |

**Totals.**

| Item | Hours |
|---|---:|
| Shared counted before resume 4 (rows 0–1, 2a, 2b, 3–5, 7–16; rows 2c and 6 excluded per ruling 2353) | 8.59 |
| Shared, resumes 4–7 | 0.20 |
| **Shared total** | **8.79** (4.39 per seed) |
| Seed 20261006 own stages | 23.44 |
| Seed 20261007 own stages | 19.06 |
| **Seed 20261006 total** | **27.84** |
| **Seed 20261007 total** | **23.45** |
| **Pair total** | **51.29** |

**Line check.** Both seeds are under the 40 h report line (27.84 h and 23.45 h), and the pair is under 80 h (51.29 h).

**Not counted.** Rows 2c and 6 (1.73 h and 7.40 h of voided K). The 00:36:54–10:29:53 wait for the training end. Waits for the dispatch between resumes.
