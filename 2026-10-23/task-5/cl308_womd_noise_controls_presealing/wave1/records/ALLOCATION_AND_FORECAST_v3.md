# CL308 wave 1 — forecast version 3 (before the resume)

Written 2026-11-19 16:15 +08:00, by the clock at the time of writing. Governing documents:
- PROMPT_CL308_WAVE1_RESUME.md, SHA-256 7cf478b7…
- RULINGS_2026-11-19_1449, SHA-256 5634f7cf…, ruling 6: 24 h per seed, 48 h for the first two seeds together, and the 3.23 h already used stays on the books.

The allocation rule is unchanged: shared work is split half to each seed and counted once in the pair total.

## Conditions measured at 16:12–16:14 (ssh_log #621–#623, all read-only)

**Training.**
- Epoch boundaries come from the checkpoint mtimes. console.log holds only JSON GPU-sample records, and RUN_LINEAGE.jsonl's checkpoint_complete records carry no timestamps.
- Epochs 58–62 took 17.04, 16.98, 16.70, 17.62 and 17.15 min. During the CL308 K run, epochs 54–56 took 32.1–65.7 min.

**/home.** Device sdb1 (ext4), scheduler `mq-deadline`. 5.68 TB free.

**Other load.**
- CL286: no process and no GPU use (rulings §4).
- CL307: no process running. Its last file write was 15:57:37 (`work_v7` rehearsal artifacts).
- Load average 13.9.

**GPU 0** (non-training card): about 11.4–11.8 GiB free. It is shared with VLLM (15,290 MiB) and a CARLA process (5,355 MiB).

## Gate K rate

K writes the same fsync'd partition shards that the positives write.

| Partition | Minutes |
|---|---:|
| 1 (includes the restart test) | 20.6 |
| 2 | 17.5 |
| 3 (13:30–14:29, concurrent with CL286's 132.8 GB seal read on sdb and training epoch 56) | 59.5 |

- **Central case:** the mean of partitions 1–2, 19.05 min. Today's conditions match those partitions: the CL286 seal read is over and training runs at about 17 min per epoch.
- **Pessimistic case:** the mean of all three, 32.5 min, which is 1.71× the central rate. This rate is applied to every part of the run bound by sdb writes or reads.

## Re-forecast

| Item | Charge | Central h | Pessimistic h |
|---|---|---:|---:|
| Already used (ledger rows 0–3, including the voided K) | S | 3.23 | 3.23 |
| Resume precheck, cleanup, records | S | 0.20 | 0.20 |
| K from scratch: 20 partitions | S | 6.35 | 10.85 |
| Pseudo-truth kernel on 241 (CPU, nvme reads) | S | 1.50 | 1.50 |
| Stub rehearsal, review, pin, pin check | S | 0.40 | 0.40 |
| **Shared total** | | **11.68** (5.84 per seed) | **16.18** (8.09 per seed) |
| R: 20,773 calls, no writes | seed | 0.70 | 0.70 |
| V: 22,165 calls plus 5,858 temporary shards | seed | 1.00 | 1.40 |
| Positives: 354 min of calls plus 172 min of writes | seed | 8.77 | 10.80 |
| Seal plus §6 acceptance (two reads of ≈35 GB on sdb) | seed | 2.00 | 3.40 |
| **Seed-specific** | | **12.47** | **16.30** |
| **Per seed** | | **18.3** (line 24) | **24.4** (line 24) |
| **Pair** | | **36.6** (line 48) | **48.8** (line 48) |

## Decision and guard

**Decision.** The forecast, taken at measured current conditions, is 18.3 h per seed and 36.6 h for the pair. Both are under the new lines, so the resume goes ahead.

**Guard.** The pessimistic case crosses both lines, but only if the 59.5-min contention seen during CL286's seal read lasts for the whole remaining run. The run is therefore guarded tightly:
- The projection is redone during K after each partition, from the INDEX timestamps.
- It is redone again before every later stage.
- I stop and report as soon as a projection, or the measured time, crosses 24 h for a seed or 48 h for the pair.

**Training finish.** At 17 min per epoch, the 38 remaining epochs end at about 03:00 on 11-20. Any `ionice -c2 -n7` relaxation allowed after that (ruling 5) is not counted in this forecast.
