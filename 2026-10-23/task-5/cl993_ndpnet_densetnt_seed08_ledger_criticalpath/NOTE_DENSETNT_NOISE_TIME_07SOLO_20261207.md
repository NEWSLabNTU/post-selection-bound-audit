# NDPNet 08 end time (correction) and DenseTNT noise times at the 07 ledger rate

Written 2026-12-07 22:5x by the NDPNet/DenseTNT coordination session, answering the coordinator「科研（6）」. It replaces the DenseTNT duration cells of `NOTE_DENSETNT_NOISE_TIME_06FULL_20261207.md` (9b61937c6414c0adbfcc7dbb6027a997d97c808e81a518f04cb35fd5bbb1eaa4) as the current estimate; that note and `CRITICAL_PATH_NDPNET_DENSETNT_20261206.md` are not changed. Every number below is printed by a saved script; outputs are named. All durations and end times are estimates that assume the stated rate holds.

## 1 NDPNet 08 end time: my "12-12 early morning" was an arithmetic error

- In my chat reply of about 22:19 I wrote that 32 epochs of seed 08 would end early on 12-12. That was a mistake in adding 94.7 h to the 21:27:41 start. No slowdown factor was applied, and none was intended.
- `seed08_prep/tools/eta118_08.py` (b4b35696…) on `status_ndp08_03.txt` and `status_ndp08_m01.txt` → `seed08_prep/records/eta118_08_01.txt` (e49d2816…). Total updates = 32 × 12,122 = 387,904.

| Rate basis | Updates/h | Epoch 1 end | Run end |
|---|---|---|---|
| Start 21:27:41 → update 3000 at 22:11:38 (start-up included) | 4,097 | 12-08 00:25 | 12-11 20:08 |
| Start → update 5000 at 22:41:35 (start-up included) | 4,060 | 12-08 00:26 | 12-11 20:59 |
| Update 3000 → 5000 (start-up excluded) | 4,007 | 12-08 00:29 | 12-11 22:15 |

- The coordinator's figure (about 12-11 20:00) is right for the first basis; the run end lies about 12-11 20:00–22:15 across the three bases. This agrees with row T4 of the critical path table (12-11 20:09–21:02).
- Shared reads with NDPNet 07: every 08 rate above was measured while 07 was training on GPU0 from the same stores, so the shared-read cost, whatever it is, is already inside these rates; no separate factor is added. The bases are short (44 and 74 min).
- Effect on 07, `dense07_concurrency/tools/rate118_07_segments.py` (e3d3baa8…) → `records/rate118_07_segments_01.txt` (e398031b…): 4,128 and 4,041 updates/h before 08 started; 4,148 updates/h in the 29 min from 22:04:51 to 22:33:47, all with 08 running. At the resolution of one log line per 1,000 updates, 07 shows no slowdown.
- 07 ends about 12-10 22:22 (estimate, `progress118_ndp_03.txt`); after that 08 runs alone. I add no speed-up for that part: the readings show no contention to remove.

## 2 What 59.03 rows/s is

`dense07_concurrency/tools/rate133_07_bases.py` (6ad0a48f…) → `records/rate133_07_bases_01.txt` (1f3aedf2…):

- 59.03 rows/s = 239,030 rows / 4,049 s, from the launch at 21:15:13 to the boundary seen at 22:22:42 (start-up included).
- Other bases on the same two readings give 58.96–59.64 rows/s, so the choice of basis changes the times below by about 1 %.
- Host state during the measurement: the RTX 5090 on 133 was shared with another user's CarlaUE4 process (7,886 MiB) and a python process (8,582 MiB, 63–76 % SM); load average 3.17; the 07 writer used one core (`records/server_13_both.txt`).

## 3 Recomputed DenseTNT times at 59.03 rows/s

`tools/ledger_total_r2.py` (5f00e6a0…) with the K31 counts → `outputs/LEDGER_TOTAL_DENSETNT_07SOLO_5903.txt` (1cdab388…):

| Per seed | At 59.03/s (07 ledger, this note) | At 44.87/s (06 whole-run mean) | At 70.17/s (06 after 01:16) | At 19.93/s (06, card and CPU shared) |
|---|---|---|---|---|
| Main ledger, 3,299,254 forwards | 15.5 h | 20.4 h | 13.1 h | 46.0 h |
| Noise reading subset, 12,591,428 forwards | 59.3 h | 78.0 h | 49.8 h | 175.5 h |
| Remaining noise amplitudes, 17,978,760 forwards | 84.6 h | 111.3 h | 71.2 h | 250.6 h |

Three DenseTNT seeds, main ledger plus noise reading subset: 224.3 card-hours at 59.03/s, that is 9.3 days on one card, 4.7 on two, 3.1 on three (even split, no contention, a lower bound on wall time). With all noise amplitudes: 478.1 card-hours (19.9 d on one card). The other columns come from the 06FULL note.

## 4 Can the noise subset be converted from the main-ledger rate in proportion?

Not as a measurement. As a central estimate it is reasonable only if the noise entry keeps the main entry's per-forward work. Reasons:

1. **The work count is exact; only the rate is assumed.** The forward counts come from `cl991…/outputs/K31_COUNTS.txt` (N1 and N1b 2,996,460 per delta, N2 3,299,254 per eps). The conversion assumes one noise forward costs what one main forward costs.
2. **No noise entry exists yet** (row N0). The only ledger entry is `prep133/predict_ledger_133.py` (68cce20c…); its arguments (lines 19–22) have no noise option. Its per-forward work for DenseTNT is: `bridge.vector_input` for the action (line 95, CPU), the captured encoder rows checked against the scenario (lines 100–103), one model call with a batch of one (line 106), and one database row (line 109). Scene parsing and the road graph are done once per window (line 76), and the commit is once per window (line 112).
3. **How a noise entry could differ.**
   - **Faster:** perturbed inputs that reuse this loop would cost about the same per forward. Batching several draws into one model call, dropping the boundary checks, or writing a smaller row would make it faster.
   - **Slower:** if a perturbation forces the per-window work (scene parse, road graph) to be redone for every draw, it would be slower.
   - **Not decided yet:** which of these applies is a design choice of N0.
4. **The host state moved the same code's rate by a factor of 3.5.**
   - 19.93 rows/s when the card was shared and the load average reached 39; 70.17 rows/s later on the 06 ledger; 59 rows/s now, with a GPU co-tenant and a load of 3.17.
   - Why 07 runs below 06's late rate is not known. Candidates are the co-tenant on the card and the mix of windows.
   - Inference: one busy core does not show that the writer is CPU-bound, because a CUDA wait can keep a CPU thread busy.
5. **What I would use until N0 exists:** 59.3 h per seed for the noise reading subset on 133 in its present state, with the range 49.8–175.5 h from the measured host states. The first hour of the noise entry on the target card is the only direct basis.
