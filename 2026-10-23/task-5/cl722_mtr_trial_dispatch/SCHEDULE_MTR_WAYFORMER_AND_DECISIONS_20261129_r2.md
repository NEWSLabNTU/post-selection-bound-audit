# Schedule for MTR (3 seeds x 2 datasets) and Wayformer evaluation, with the reviewer's decisions on the MTR map scheme and MTR evaluation batching (r2; the file without r2 was refused by the commit check and is void)

Tier 1 - if this is wrong, the map scheme and MTR batching are ruled on a wrong schedule; recovered before any build or training starts, since nothing here runs.
Action: none
Written 2026-11-29 21:39 by the reviewer, from supplement 03 [C01], Phase C [C02] and the ruling of 09:58 [C03]. Every figure below is an estimate computed by my script from those numbers; none is a measurement of a full run.

## 1 Gate of supplement 03 (complete)

Digest and receipt match [C01]. Cold reads on /tmp3, direct I/O, under the formal run's load: one sequential reader 197.86 MB/s; eight concurrent readers 165.39 MB/s. During the eight-reader test, the formal Wayformer's median step went from 0.396 s to 1.47 s. Accepted.

## 2 What binds the schedule

1. **One disk.** /tmp3 is the one disk on 142 with room [C01], and eight loader workers get about 165 MB/s from it. At that rate the input read costs per sample:
   - scheme 乙 (1,957,464 B per sample): 11.8 ms, more than its 10.6 ms compute at micro-batch 64, so training is bound by the disk;
   - scheme 甲 (753,240 B per sample): 4.6 ms, less than its 6.0 ms compute.
   Two concurrent MTR trainings halve the disk share each: 乙 then takes 23.7 ms per sample, 甲 9.1 ms. While an MTR 乙 training saturates the disk, any Wayformer training reading the same disk slows about 3.7-fold (the eight-reader test).
2. **Moving the input.** So far the relay through the PC is the route to 142 that has worked, at about 1.9 MiB/s. 乙's inputs for both datasets come to 2.33 TB (13.6 days at that rate); 甲's to 0.90 TB (5.2 days). The WOMD inputs have no build host yet, because 241's data disk has about 50 GB free.
3. **Evaluation forwards per seed** (main ledger on both datasets plus nuPlan noise controls): 35.77 million. MTR takes 30.3 h per seed batched at 128 and 383 h per seed single-sample with eight processes. Wayformer takes 77 h per seed single-sample.

## 3 Card plan (142 has two cards; 241's two cards stay on the AutoBot queue)

| Card | Until about 12-01 | Then |
|---|---|---|
| 142 GPU 1 | formal Wayformer seed 20261008 (executor's extrapolation) | Wayformer single-sample evaluation and noise controls, 3 seeds: about 232 h (9.7 days); then MTR evaluation and noise controls |
| 142 GPU 0 MIG | idle | MTR training as soon as a dataset's input is complete on /tmp3 |
| 243 | MTR nuPlan input build (20 batches) | WOMD build if 243 is chosen as its host |

MTR training, critical path, from the day the nuPlan input build starts. Transfer of WOMD overlaps nuPlan training.
- 乙, micro-batch 64 x accumulation 4, trainings serial on one disk: nuPlan transfer about 8 days, then 3 nuPlan seeds about 278 h (11.6 days), then 3 WOMD seeds about 192 h (8.0 days). Total about 28 days.
- 甲, batch 256, two trainings at a time once GPU 1 is free: nuPlan transfer about 3 days, 3 nuPlan seeds about 4.5 days, 3 WOMD seeds about 3.1 days. Total about 11 days.
- MTR evaluation and noise controls, batched: 91 h for 3 seeds, after training.

## 4 Decisions

**MTR evaluation batching: batched forward at 128 (candidate 乙 of design page section 8.3), with the registered two-level line and single-sample remedy.**
- The noise controls follow the ledger's own batching [C04], so single-sample MTR evaluation means single-sample noise controls: about 1,150 card-hours for three seeds, against 91 batched.
- The design page chose single-sample when affordable [C05]. At 1,150 card-hours it is not.
- What would change this: a single-sample rate several times the measured 25.9 samples/s per card. Going from 4 to 8 processes added 20%, so more processes are unlikely to provide it.

**Wayformer single-sample (ruled 09:58): affordable with noise controls included.** About 232 h on 142 GPU 1 after seed 20261008 ends. The figure in the ruling (37 card-hours) left the noise controls out; the decision stands on the corrected figure, which is yours to confirm.

**Map scheme: hold for one measurement, then decide by a derived threshold.**
- Both binding constraints (transfer and disk read) scale with the bytes stored per sample.
- The Wayformer training caches on 142 are already stored lzf-compressed (their path sits under `repack/lzf`) [C06].
- Measurement: repack the MTR batch-0001 file with lzf on 243, read-only on the original. Report:
  - the compressed bytes per sample;
  - the repack time;
  - the decode throughput of eight loader workers on 142 with direct I/O.
- Threshold, derived from the disk rate: choose 乙 if its compressed size is at most 0.87 MB per sample (ratio at least 2.25) and decoding keeps up with 10.6 ms per sample. Then two concurrent 乙 trainings stay compute-bound, and 乙's transfer (13.6 days / 2.25 = 6.0 days) is about 甲's uncompressed transfer. Otherwise choose 甲.
- Why not decide 甲 now: the gap between the two schemes is bytes, not GPU. The design page's reason for 乙 (the model as designed, with dynamic map collection active) is a reason about the paper, and it should not be given up for a cost a compression setting may remove.
- Your 09:58 inference was that the WOMD side is tightest. These numbers do not support that. The tightest parts are the single disk and the relay, which bind both datasets; the WOMD side adds an undecided build host.

```claims
C01 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | 3 | contains "B 中 Wayformer 用单样本前向，可以现在单独裁。"
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
C05 | line | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 199 | contains "吞吐排得下就选甲"
C06 | line | T5\cl722_mtr_trial_dispatch\trial_guard.py | 17 | contains "/tmp3/thsxw_wf/repack/lzf/"
```
