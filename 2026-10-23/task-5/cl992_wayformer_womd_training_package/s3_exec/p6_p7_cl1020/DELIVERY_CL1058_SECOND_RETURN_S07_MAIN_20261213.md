# CL1058 second return: seed 07's two main segments are sealed, seed 06's chain goes on [C01]

Tier 0 - if this is wrong a number in the record is wrong; recovered by: the sealed files on 241 and the saved consoles.
Action: none

Written 2026-12-13 15:41, session 「Wayformer WOMD 缓存构建执行」, for 科研（8）, under release CL1058 r4 section 5 item 2 [C01], skills release `T5\cl635_skills_release_active`, reviewer tools v6.

**Result.** Both main segments of seed 07 ran once each and are sealed; the three steps ended `completed` [C02][C03][C04]. The ledger was sealed at 15:33:14 [C05] and seed 06's chain started its ninth segment 23 seconds later [C06]. No failure, no rerun.

Nothing here needs a ruling [N01].

## 1 Times and gaps, 12-13

| What | Start to end | Seconds |
|---|---|---|
| Gap: seed 06's segment 7 sealed, seed 07's reference launched | 14:27:29 to 14:28:00 | 31 [C07] |
| Seed 07, reference | 14:28:00 to 14:30:04 | 124 [C08] |
| Gap: reference sealed, ledger started | 14:30:04 to 14:30:39 | 35 [C09] |
| Seed 07, full-action ledger | 14:30:39 to 15:33:14 | 3,755 [C10] |
| Gap: ledger sealed, seed 06's segment 8 started | 15:33:14 to 15:33:37 | 23 [C06] |

Seed 06's chain was held for 3,968 seconds in all [C11]. The first event after step 3 is the `segment_start` of number 8, output `sets/s06_N1_a2` [C12].

## 2 Memory, threshold, speed

| Item | Value |
|---|---|
| Reference, peak_reserved_bytes | 23,093,837,824, which is 22,024.0 MiB [C13] |
| Ledger, peak_reserved_bytes | 23,100,129,280, which is 22,030.0 MiB [C14] |
| peak_allocated_bytes, both segments | 22,905,305,088, which is 21,844.2 MiB [C15][C16] |
| Threshold formed by the hand-over | 22,944 MiB, recomputed and equal [C17] |
| Pass 1, batch 128 | 23.3 s, 251.2 rows per second [C18] |
| Pass 2, the same batches again | 17.8 s, 328.8 rows per second [C19] |
| Pass 3, one window per batch | 77.0 s, 76.1 rows per second [C20] |
| Ledger, forward and write | 3,690.5 s for 3,150,786 rows, 853.8 per second [C21] |
| Allocator | `expandable_segments:True` [C22] |

Seed 06's ledger ran at 509.5 rows per second [C23]; seed 07's had less company on the card. I did not measure what part of the difference that explains [N01].

**Other users on the card.**
- Reference: no other user in the two readings of that time [C24]. The recorder writes a line when a process comes, goes or changes by 64 MiB, and at least every minute.
- Ledger: 67 readings, 10 of them with another user; the highest use by others was 2,470 MiB and the lowest free memory 6,969 MiB [C25].

**Repeat checks of the reference.** The same batches again gave identical trajectories; one window per batch differs by at most 3.06e-5 m in the first 30 steps, with no change of Top-1 [C26]. The ledger's zero-action rows differ from the reference by at most 1.91e-5 m over those steps, with no change of Top-1; the limit is 0.001 m [C27].

## 3 What comes now

- **Seed 06:** four positive sets, since 15:33:37. At 47 to 55 minutes each they would end at about 19:00 [N02].
- **Seed 07's later chain:** its step saw the main ledger completed at 15:33:19 and waits for seed 06's chain [C28]. Eleven segments, about 11 to 12 hours, so the morning of 12-14 [N02]. Return (b) of CL1063 follows when its first segment has started.
- **Release CL1095 r2** for the two re-arm scripts [C29]: file and receipt are in order. It reached me from another session without words of the owner, so I have asked the owner and **not sent either script** yet [N01]. Until they are on 241 a failure stops and I report it.
- **Disk:** 245.0 GB free at 15:39 [C30].

## 4 Raw text

- `records\READ_SECOND_RETURN_S07_241.txt` [C31]: ssh_log #7321, with all events, both headers, the comparison and the card readings from 13:20 on. Header lines are cut at 6,000 characters; neither of seed 07's reaches that.
- `records\WATCH_S07_MAIN_console.txt`: the readings from 14:04 to 15:39.
- Script of the numbers `scripts\s07_second_return_numbers.py` [C32], output `records\S07_SECOND_RETURN_NUMBERS.txt` [C33].

```claims
C01 | sha | T5\cl1058_gate_cl1038_wfwomd_main_first\RELEASE_CL1058_WFWOMD_S07_MAIN_FIRST_r4.md | 50c609c990be52eeecd36658c183a951d1a4cb37b72e0d02ddf9a7d941229485
C02 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 7 | contains ""status": "completed""
C03 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 12 | contains ""status": "completed""
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 16 | contains ""status": "completed""
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 34 | contains ""time": "2026-12-13T15:33:14+08:00""
C06 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 5 | contains "23 s (15:33:14 to 15:33:37)"
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 1 | contains "31 s (14:27:29 to 14:28:00)"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 2 | contains "124 s (14:28:00 to 14:30:04)"
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 3 | contains "35 s (14:30:04 to 14:30:39)"
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 4 | contains "3755 s (14:30:39 to 15:33:14)"
C11 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 6 | contains "3968 s"
C12 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 55 | contains "sets/s06_N1_a2"
C13 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 8 | contains "23093837824 MiB 22024.0"
C14 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 13 | contains "23100129280 MiB 22030.0"
C15 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 7 | contains "22905305088 MiB 21844.2"
C16 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 12 | contains "22905305088 MiB 21844.2"
C17 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 18 | contains "recomputed 22944 recorded 22944 equal"
C18 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 10 | contains "seconds 23.3 rows 5858 per second 251.2"
C19 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 11 | contains "seconds 17.8 rows 5858 per second 328.8"
C20 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 9 | contains "seconds 77.0 rows 5858 per second 76.1"
C21 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 14 | contains "seconds 3690.5 rows 3150786 per second 853.8"
C22 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 92 | contains "expandable_segments:True"
C23 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 17 | contains "per second 509.5"
C24 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 19 | contains "readings 2 lowest free 9451 MiB; others highest 0 MiB"
C25 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 21 | contains "readings 67 lowest free 6969 MiB; others highest 2470 MiB, readings with others 10"
C26 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 56 | contains ""max_abs_xy30_m": 3.0517578125e-05,   "top1_changes": 0"
C27 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 60 | contains ""max_abs_xy30_m": 1.9073486328125e-05"
C28 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_MAIN_console.txt | 553 | contains "15:33:19"
C29 | sha | T5\cl1095_release_cl1064_chain_rearm_wfwomd\RELEASE_CL1095_WFWOMD_CHAIN_REARM_r2.md | a5714ad4fa3884066e9d4610c20676dac89d916f025065c4dd9b16201ef9516d
C30 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\WATCH_S07_MAIN_console.txt | 594 | contains "245038526464"
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_SECOND_RETURN_S07_241.txt | 3922afec86df0a8bc9bc88bf1e9915c73e89d4b4ce52c981293a41b48b880482
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\s07_second_return_numbers.py | 151f25d2526f5ca328360a82a2fa861bd948fdfcdaf061a34ae41d9d738765c6
C33 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\S07_SECOND_RETURN_NUMBERS.txt | 9dc0ac6cd2dc27b33256ead79bb6b48799aa442a4fc1247ac02585893d4d960f
N01 | nocode | my statement on what I did, asked or did not measure
N02 | nocode | estimate from the wall times of seed 06's segments
```
