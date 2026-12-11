# Wayformer nuPlan — first-round policy placement and payload
Tier 1 - If wrong, the first-round queue or data transfer plan is wrong; re-read the local inventory and correct before reserving or launching.
Action: none

This note supplements the delivered schedule without replacing or editing its digest-bound bytes. [C01]

**Placement:** run first-round P5/P6 and the corresponding V-add/V-loso diagnostic fits on **241 GPU1**, after the existing MTR WOMD 08 is fully complete and AutoBot WOMD multi-object forward is finished and has released the card. This order is supplied by the owner's latest ChatGPT instruction, not a launch authorization. CL231's AutoBot own/add/loso used 241 GPU1 under a 14-slot implementation; its timing is a comparator, not Wayformer throughput. [C01][C03]

**Data / transfer:** read #6780 on 241 found the three accepted CL812 development ledger paths already on 241 `/home/thsxw/cl812_s{06,07,08}_rehearsal_01/ledgers/formal` (58,200,654,635 logical bytes combined), the CL788 development history cache `/home/thsxw/cl788/full01_20261130_s05/full/cache` (4,559,820,766 bytes), and the CL1001 bound score tables and receipts (5,883,373,599 bytes; paths in the configuration and readback). These are development inputs, not held-out data. The shared real Wayformer 31-slot feature table is not yet materialized: build it on 241 from the history cache with the governing day folds. The tiny code/config/fold package is staged separately once bound; **0 bytes of these bulk research inputs need inter-host copy**, and no original ledger/cache needs an extra disk copy. Transformations and fit scratch are new output sized separately; bytes above are logical on-disk input sizes, not read traffic. [C02][C04]

Read scope: exact local schedule, prior fit report, existing development lock config and the stat-only 241 inventory. Did not rehash bulk payloads, read predictions or labels, move data, or start fitting. Before production bind the final shared feature and fold hashes and exact release, then verify predecessor receipts and GPU identity/free memory. [C01][C02][C03][C04]

```claims
C01 | sha | cl704_wayformer_line_roadmap/WAYFORMER_NUPLAN_SECOND_ROUND_PREP_AND_CAPACITY_20261211.md | dfbf9208d5bd435c2fa78e8994ea1d885942bcdadae7807f12371899ba579a7f
C02 | sha | cl131_post_seed2_tools/phase_b/ssh_log/6780_10.4.42.241/stdout.txt | a8c071be081ac4a590c0457fdcfcf135a7413f97b9ee3d21dfc67bb5e01dde48
C03 | sha | cl231_policy_stage_real_run/REPORT_CL231.md | acd8d4e5eb064f62def7ae2ebcb0c5dbb544f4bb7eb009e3ff684c859934447f
C04 | sha | cl1001_wayformer_s07_s08_f3_scoring_prep/records/delta_wf_lock_real_01_prep/REAL_CONFIG.json | bdb955028810c61f8570f3569dacc2ad373dd19650587a2bdca934bd4d2bed12
```

