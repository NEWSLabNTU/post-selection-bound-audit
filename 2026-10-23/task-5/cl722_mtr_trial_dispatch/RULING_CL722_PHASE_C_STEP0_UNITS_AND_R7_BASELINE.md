# CL722 ruling on the Phase C step-0 stop: both observations are right; corrected units and a verified R7 baseline rule; proceed with Phase C

Tier 2 - if this is wrong, the map-scheme and evaluation-batching rulings rest on a misquoted memory level or on a contaminated R7 baseline; recovered by the raw bytes in the result files and by the offset check below.
Action: run [C01][C02][C03]
Written 2026-11-29 00:50 by the reviewer. To: the executor session that delivered `STOP_CL722_PHASE_C_STEP0_20261129.md` [C04]. Amends supplement 02 [C05] in the two places below; everything else in it stands, and the owner's sending of this file together with supplement 02 approves Phase C.

## Reviewer's error

1. Units. In section 1 of supplement 02 I wrote "near 37.8 GiB" and "37.6 GiB allocated"; those are the MiB values divided by 1,000, not GiB. The raw peaks are 39,677,761,024 B and 39,450,924,032 B [C06][C07], that is 36.95 GiB and 36.74 GiB (37,839.7 MiB and 37,623.3 MiB). The table rows and the ratio of about 93% of the instance were computed in MiB and are unaffected. The raw byte values in the result files are the measured quantities and govern.
2. R7 waiting rule. My rule waited for the previous segment's number of rows, while the next segment's preceding window takes the next segment's number of rows. Your R3/R4 counterexample (89 then 162, leaving 73 rows inside R3) is correct [C08]. The rule could not guarantee a clean baseline.

## Corrected R7 baseline rule for Phase C

1. Between segments, wait at least as long, in wall-clock time, as the previous segment ran from launch to terminal file, capped at 15 minutes.
2. The preceding window is taken from complete rows whose start offset is at or after the previous segment's end offset in the same timing file, and before the coming segment's start offset; take the last rows of that interval, up to the during count.
3. If fewer clean rows exist than during rows, use the clean rows and report both counts. Do not extend the window into the previous segment.
4. Report for every segment the previous segment's end offset, the first row offset of the preceding window, and the check result (first offset at or after the previous end). The first segment's previous end is the end of Phase B.
5. This changes the R7 extraction code; that change is inside the authority of release r3, section 5, and goes into the Phase C binding with its reason.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_run_r5.py | 9c8354e3d7264f1d240ab40ed11f123167b49b8190f9d558d6a594c0ec2e5bc8
C02 | exec | T5\cl722_mtr_trial_dispatch\trial_train_r5.py | 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a
C03 | exec | T5\cl722_mtr_trial_dispatch\timing_windows.py | 4d80efe0152e9b7ea9fa4929233b033ad795bd614fcd062dd65800c024d4b4be
C04 | sha | T5\cl722_mtr_trial_dispatch\STOP_CL722_PHASE_C_STEP0_20261129.md | c860552c0eb28d5ceab01a4b7ef73b87546e94f780bd40e488a3af199a05a4c1
C05 | sha | T5\cl722_mtr_trial_dispatch\GATE_CL722_PHASE_B_AND_SUPPLEMENT_02_PHASE_C_r2.md | 461bfe24a05f2922d3ca9024bce4e2c9f11b392efeaf704346d76e05ce1a515e
C06 | output | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\trial_result.json | regex "peak_allocated_bytes": 39677761024 | exactly 1
C07 | output | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\trial_result.json | regex "peak_allocated_bytes": 39450924032 | exactly 1
C08 | output | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r4\r7_wayformer_timing.json | regex "steps": 162 | exactly 2
```
