# CL1247 | Seed 08 reference sealed and full actions running on 241 GPU1 [C01]
Tier 0 - A timing estimate may drift. Use subsequent progress for updates.
Action: none

Written 2026-12-15 10:38 Taipei for 科研（9） under CL635, v6 and the initial release [C07]. SSH 9345 and 9346 were read-only [C01][C04][C08].

The reference started at 10:30:55, sealed at 10:33:52, and exited completed at 10:33:53. The /home directory held 51571233 bytes for 5858 windows. Start to seal took 177 seconds, about 33 windows per second or 291 kB of final output per second including computation, repeats and readback. This cannot isolate disk bandwidth. The first pass ran about 256 windows per second. Most time went to the single-window pass, about 131 seconds compared with 77 for 07 [C01][C02][C03][C06].

Peak reserved memory was 22024 MiB, peak allocated about 21844 MiB. Adding context 652 and margin 256 then rounding up to the next multiple of 16 gives 22944 MiB, matching both handover and main release. The reference seal digest matched the handover event. Generation and arm returned zero. Handover finished at 10:34:16. At 10:34:34 full actions launched with 30455 MiB free. The launch and release digests agree. PID 542633 in START is on GPU1. Both outputs are under /home. No current blocker or new attempt observed [C01][C02][C03][C08].

At 10:37:38 the full action count reached 115982 of 3150786, about 644 actions per second. At that cumulative pace, forward and writes would finish around 11:56 and the main segment around 11:57, allowing roughly 65 additional seconds as in 07. Adding the 38792 seconds of active work from the 11 later segments of 07 gives a baseline around 22:44 on December 15. These estimates use an early sample and exclude future queueing, transitions, extra I/O delays and recovery. GPU sharing and the different disk can change the result. No later set is claimed complete [C01][C02][C03][C05][C06][N01].

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed02.txt | 2b02e6d169de5158a5be343df39f599abac0a2558cb2badd03d2008ae366110f
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\rates.txt | b458b6fe6f6ce35de8057ed313ebabea8c55cc3b2f636173268696d859a216f3
C03 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed_calc.py | 08c25d2773b05fc001d189a8cd4db29af5daddc57bc26a2935c1e296c20cc3eb
C04 | exec | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\read_speed.sh | e3d3621b07dd5e1f584486594d9dc7fa3080b874a23006eb9fd51b53d9729c45
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_SECOND_RETURN_S07_MAIN_20261213.md | 4ccf606fc03113b095a9bb4c1d548352696aa31a57aaf09a5314305715c7b104
C07 | sha | T5\cl1247_wayformer08_p7_gate\RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.md | eaaebcf6a19a69cded29eab90a5c97b821ec179d7dfdb14d7fae17a00c466833
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed01.txt | 5e6ac08522e4e5cdca6cdb938fff1348ab182d11517f747b0e4694dced5457a9
N01 | nocode | Forecast assumptions, limitations and scope of the status observation
```
