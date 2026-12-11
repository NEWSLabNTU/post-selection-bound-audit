# CL722 gate of the Phase C delivery, and the reviewer's recommendation on the MTR map scheme and the evaluation batching

Tier 1 - if this is wrong, the owner rules the map scheme and the evaluation batching on misread readings; recovered by the raw result files, which stay on the PC and on 142.
Action: none
Written 2026-11-29 09:51 by the reviewer. Delivery [C01]. No run is ordered by this file.

## 1 Check table

Read whole: the delivery body; the C1, C2, C3 result and R7 files; the C4m8 and C4w8 result files (first 600 characters each). Recomputed from the fetched JSON with my own script: C1-C3 compute means, peaks in MiB and GiB, row counts and the seven native calls; all C4 hours from rate and forward counts.

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivery digest and receipt | [C01] | match; RESULT: PASS |
| 2 | C1 scheme 乙, batch 128, expandable segments, full pass | [C02] | complete, 123 steps; peak allocated 39,714,319,872 B (37,874.5 MiB, 36.99 GiB, 93.6% of 40,442 MiB) at step 46; compute 1.1545 s/step |
| 3 | C2 first 256, batch 256 | [C03] | complete, 61 steps; 37,633.8 MiB (36.75 GiB); 1.5346 s/step |
| 4 | C3 scheme 乙, batch 64 | [C04] | complete, 246 steps; 19,492.9 MiB (19.04 GiB, 48%); 0.6766 s/step |
| 5 | Native step in C1-C3 | same files | seven calls present in each |
| 6 | C4 | delivery section 3 | MTR 10.75, 21.54, 25.92 samples/s at 1, 4, 8 processes; Wayformer 36.50, 96.04, 128.58; 299 and 203 MiB per process; hours recomputed equal |
| 7 | R7 offsets | three R7 files | baseline offset check pass in each |
| 8 | Formal run | readbacks as listed | same identity and PID throughout; executor's reading |

Delivery accepted.

## 2 What the readings establish

- Per-sample training compute, page cache warm: scheme 乙 9.0 ms at batch 128 and 10.6 ms at batch 64; first-256 stand-in 6.0 ms at batch 256.
- Scheme 乙 fits one 40 GB instance at batch 128 for one pass over batch 0001. The margin is 6% of the instance, over 2.2% of the training data (inferred share: 15,772 of about 706,000 records, the latter from 5,515 Wayformer steps of 128). At batch 64 it uses 48%.
- Effect on the formal Wayformer during full-pass training segments, medians against the clean baseline of about 0.394 s: C1 +18%, C2 +2% (+6.5% against its own preceding window), C3 none. My Phase B reading of +34% to +42% came from 24-step segments in which start-up dominates the window. That reading overstated the steady-state cost and is withdrawn.
- Concurrent single-sample evaluation, eight processes, estimates: MTR 27.5 h per seed on the nuPlan development windows and 33.8 h on WOMD (about 184 card-hours for three seeds on both); Wayformer 5.5 h and 6.8 h. Noise-control forwards are excluded. MTR's gain from 4 to 8 processes is small (21.5 to 25.9).
- Not measured: reading the input from a cold disk. Per sample, scheme 乙 needs about 1.96 MB of input, so the training rate above asks about 185 to 217 MB/s from the /tmp3 disk that the formal run also reads; the stand-in needs about 126 MB/s. The batch-0001 file was almost entirely in the page cache during every segment.

## 3 Recommendation (for the owner's ruling)

Item A, map scheme.
- Decision: scheme 乙 (768 polylines, original map design), micro-batch 64 with gradient accumulation over 4 steps, so that each optimizer step sees 256 samples as in the UniTraj default. Expandable segments on.
- Reasoning: the design page's rule moves to 甲 when 乙 cannot be scheduled [C05]. 乙 now runs, so the reason that rule gave for 乙 (the change sits at the object cap alone, and dynamic map collection stays active) holds. Accumulation keeps the effective batch of the default config [C06]. MTR's polyline encoder uses BatchNorm [C07], so the normalisation sees 64 samples per micro-batch; I judge this immaterial because each micro-batch normalises over tens of thousands of points (inferred). Batch 64 instead of 128 costs about 17% more time per epoch and removes the 6% memory margin problem for a multi-day run.
- Cost (estimate, warm cache): about 2.1 h per epoch on nuPlan, about 83 h per seed for 40 epochs.
- Main risk: input volume. 乙 needs about 1.4 TB of nuPlan input against about 0.53 TB for 256 polylines (inferred from the tensor bytes per record). That volume must be built, moved to 142 (the relay ran at about 1.9 MiB/s) and read at about 185 MB/s from a shared disk. Two things would change my decision to 甲: no transfer or storage path for 1.4 TB within a few days, or a cold-read measurement on /tmp3 below that rate.
- Alternative: 甲 (Beyond Accuracy settings), about 47 h per seed and a third of the data. Not chosen because at 256 polylines dynamic map collection does nothing [C05], so the model is no longer the MTR the paper names.

Item B, evaluation batching.
- Decision: single-sample forward (candidate 甲) for both Wayformer and MTR, run as eight or more concurrent processes per card.
- Reasoning: it removes the batch-composition explanation by construction, which the design page preferred if affordable. Wayformer costs about 37 card-hours for three seeds on both datasets, and MTR about 184.
- Main risk: MTR's 184 card-hours compete with MTR training for the same cards. If the schedule cannot hold both, MTR evaluation would fall back to batched forward with the registered two-level line and single-sample remedy. Wayformer would stay single-sample.

Item C. Before item A is ruled, one measurement removes the main risk: a short sequential cold read on /tmp3 of a file not in the page cache, reporting MB/s. It needs no GPU, at most a minute, and a slight slowdown of the formal run. It can go in the next dispatch on this line if the owner wants it; I have not written that dispatch.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C02 | output | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c1\trial_result.json | regex "bytes": 39714319872 | exactly 1
C03 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c2\trial_result.json | 6ba7917adff5e67883895ce2c66b5daa49a8d2839de594594c05789a3391f57c
C04 | sha | T5\cl722_mtr_trial_dispatch\records\phase_c_20261129\fetched\trial_c3\trial_result.json | 083eb6c0704771f1b439857b71055cba8b9c86ddbca0a154f40327caaf7f7c7c
C05 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 65 | contains "方案乙的显存与时间若使三颗种子乘两个数据集在可用的卡上排不下，改用方案甲"
C06 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
C07 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\models\mtr\MTR_utils.py | 36 | contains "nn.BatchNorm1d"
```
