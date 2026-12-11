# CL722: gate of the Phase B delivery, and supplement 02 (Phase C: full-pass memory on batch 0001, and concurrent single-sample throughput; r2, the file without r2 was refused by the commit check and is void)

Tier 2 - if this is wrong, a Phase C segment disturbs the formal Wayformer run in training on the same host, or the owner rules the MTR map scheme and the evaluation batching on readings that do not separate the options; recovered by the guards of the released scripts, the readbacks, and new labels for repeated segments.
Action: run [C01][C02][C03]
Written 2026-11-29 00:44 by the reviewer (the session that wrote dispatch [C10] and release [C11]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `DELIVERY_CL722_PHASE_B_20261129.md` [C04]. Read with the dispatch, supplement 01, the native-metrics ruling, the GPU 0 ruling and release r3; none is changed. Inputs: as in release r3 (the two MTR training products in the task folder; the formal Wayformer training cache of batch 0001). Write targets: the task folder on /tmp3. Possible spend: segment labels, about 30 minutes of the idle MIG instance, and a slowdown of the formal run while MTR training segments run (section 1, row 9). The owner's sending of this file approves Phase C; no further release file is needed for it.

## 1 Gate of the Phase B delivery

Read whole: the delivery [C04], the r5 diff [C05], the r5 addendum [C06], the r5 reason file, and all 23 fetched JSON files under `records\phase_b_20261129\fetched`. I recomputed every throughput rate, the R3 summaries, the memory conversions and the derived 69.0 ms from the fetched JSON files with my own script. Not opened: the collector, the inventory scripts, the monitor, the CPU compatibility check body (its PASS line is in receipt 0075 [C12]).

| # | Item | Source | Result |
|---|---|---|---|
| 1 | Delivery digest and receipt | recomputed [C04] | match; receipt ends in RESULT: PASS |
| 2 | r5 revision inside release section 5 | diff [C05], addendum [C06], binding [C07] | the adapter drops one logging keyword of `LambdaLR` inside `fit` and restores the constructor; optimizer, schedule, step and the seven-call check unchanged; new labels; addendum carries the three digests; launcher r5 digest recomputed equal to the addendum value. Accepted |
| 3 | Formal run | 30 readbacks, before/after JSON | same identity, PID, state and card around every segment; after.json identical bytes in all six |
| 4 | R1 (768, batch 256) | `trial_r1r5/trial_result.json` [C13] | OOM before the first measured step: 38.78 GiB allocated by PyTorch when 192 MiB more was requested; peak allocated 39,728.1 MiB |
| 5 | R2 (768, batch 128) | `trial_r2r5/trial_result.json` [C14] | OOM after 15 measured steps; at the failure 28.50 GiB was allocated and 9.45 GiB was reserved but unallocated, for a 1.41 GiB request: a fragmentation failure. Peak allocated 37,839.7 MiB. The 15 rows were not kept (the driver writes rows on completion) |
| 6 | R3 (first 256 polylines, batch 256) | `trial_r3r5/trial_result.json` [C15] | complete; compute 1.5323 s/step mean, wait 0.0554 s mean with the input 97% in the page cache; peak allocated 37,623.3 MiB, reserved 39,550.0 MiB, of 40,442 MiB seen by PyTorch |
| 7 | Memory varies across batches | R2 sampler series in [C14] | GPU 0 usage moved between about 33,982 and 39,850 MiB across steps of identical tensor shapes; so 20 steps do not bound the peak of a 40-epoch run |
| 8 | R4, R5 | fetched JSON | all sixteen rates equal samples / elapsed; untrained weights |
| 9 | R7 | the six R7 files | baseline medians 0.393-0.395 s/step. During MTR training segments the formal run's median step was 0.559, 0.528, 0.538 s (about +34% to +42%); during R4 and R5 0.402 and 0.396 s (means). The "preceding" windows of R2, R3 and R4 overlap the previous segment, so their before-columns are contaminated (R4's 0.470 includes R3); the R1r5 and R5 windows are clean |
| 10 | Socket file left in the task tmp folder | receipt 0101 | 0 B; it stays (no deletion) |

Conclusion: delivery accepted; no constraint breached.

What the readings say, and what they leave open:
- Map scheme 乙 (768 polylines) does not run at the UniTraj default batch of 256 on one 40 GB instance [C16]. At batch 128 it failed on fragmentation, with a peak need measured near 37.8 GiB.
- The scheme 甲 stand-in at batch 256 completed 20 steps at the same memory level (37.6 GiB allocated). Row 7 shows that 20 steps do not bound the peak. Both options sit at about 93% of the instance, and neither has a measured margin.
- Scheme 乙's step time at a batch that fits is not measured.
- Single-sample forward cost per seed (estimate, from the RAM full-forward rates and the forward counts of design r9 [C17][C18]): MTR about 64 h on the nuPlan development windows and 79 h on WOMD; Wayformer about 19 h and 24 h. Batched at 128: MTR about 2.2 h and 2.7 h. With three seeds and two datasets, single-sample MTR is about 430 card-hours. Noise-control forwards are not included.
- At batch 1 the card is far from saturated: Wayformer runs 38 samples/s at batch 1 and 1,652 at batch 128, both GPU-resident. Whether several single-sample processes on the same instance multiply the rate is not measured. That reading decides whether candidate 甲 (single-sample evaluation) is affordable without giving up its construction.

## 2 Phase C readings

The executor writes the scripts as revisions of the r5 files under the conditions of release r3, section 5 (the same ten invariants), and runs them without a further release. Segments run serially in the order below. Between segments, wait until the formal run has completed at least as many steps after the previous segment's end as the previous segment's own R7 window held; that keeps each "preceding" window clean.

- C1. Scheme 乙: 768 polylines, batch 128, `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`, one full pass over all 15,772 records in file order (drop_last as deployed), 4 warm-up steps. Report: complete or OOM, the step index at OOM, peak allocated and reserved, and the wait/compute rows and summaries. Keep the rows on OOM too.
- C2. Scheme 甲 stand-in: first 256 polylines, batch 256, same allocator setting, one full pass, same report.
- C3. Scheme 乙 at batch 64, same allocator setting, one full pass, same report. Run it whatever C1 returns, so that the owner sees one fitting 乙 configuration with its step time.
- C4. Concurrent single-sample throughput, MTR then Wayformer: N independent processes on the MIG instance, N in 1, 4, 8, each in eval mode, no gradients, batch 1, RAM-to-device input, full deployed forward. Each process preloads its own disjoint share of the 384 records. Report the aggregate samples/s over a window during which all N processes are in their timed loop, each process's peak allocated memory, and the GPU 0 sampler peak. A failure at a given N (OOM or startup) is a reading; stop that model's ladder there.
- R7 for every segment as before.

Wall caps as in release r3. Labels new (C1, C2, C3, C4m, C4w or similar); a repeated segment takes a new label.

Stops: as in release r3, section 4.

## 3 Delivery

Per segment, as in release r3, section 6. In addition: for C1 to C3 the peak against 40,442 MiB, and the step at which the peak occurred; for C4 the aggregate rate at each N for both models, and per-seed hours from the rates and the forward counts named in section 1, labelled as estimates. No recommendation on the map scheme or the evaluation batching is asked of you.

Record for the formal MTR training dispatch, not for Phase C: the deployed MTR passes `verbose=True` to `LambdaLR`, which the installed Torch rejects [C19]; the formal training entry will need the same adapter or an equivalent, disclosed as an engineering change.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_run_r5.py | 9c8354e3d7264f1d240ab40ed11f123167b49b8190f9d558d6a594c0ec2e5bc8
C02 | exec | T5\cl722_mtr_trial_dispatch\trial_train_r5.py | 4f844dc4d0bbeea09893cea77dd27deb0a92f53e777a5742bab086be12994b7a
C03 | exec | T5\cl722_mtr_trial_dispatch\trial_eval.py | db9f0eee607d9383ce1f8adfb6023417453ed6eec0321093450b90a5a9a1e298
C04 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_B_20261129.md | c3c5e4fd62a1c630e46d6042f0fb3a57aa062ae344316be0da7bfd1b6df190f7
C05 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_b_r4_to_r5_20261129.diff | 18a9b9bcef31cc54839c336a62ee50f0f7b5d2fd92a1150bc2503febfa5bce07
C06 | sha | T5\cl722_mtr_trial_dispatch\TRIAL_PHASE_B_RELEASE_ADDENDUM_R5_20261129.md | a103251e91aec76c2b311ee566882cdd8b127dd799e2d9f464a4279d2a1a9b0d
C07 | sha | T5\cl722_mtr_trial_dispatch\trial_phase_b_binding_r5_20261129.json | 96519cd2d9ab0063ec53584a0870e124e503996a9302c8042a6040914b9da17f
C10 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
C11 | sha | T5\cl756_cl722_prelaunch\RELEASE_CL722_PHASE_B_20261129_r3.md | c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1
C12 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0075_10.2.15.142\stdout.txt | regex ^CL722_R5_CPU_COMPATIBILITY_PASS$ | exactly 1
C13 | output | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r1r5\trial_result.json | regex 38\.78 GiB is allocated by PyTorch | exactly 1
C14 | output | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r2r5\trial_result.json | regex 9\.45 GiB is reserved by PyTorch but unallocated | exactly 1
C15 | sha | T5\cl722_mtr_trial_dispatch\records\phase_b_20261129\fetched\trial_r3r5\trial_result.json | 5c1fecf22d305196558eaf10bf57b17fc22872a0a89feb761f1db12b4673601e
C16 | line | T5\cl649_three_model_tech_survey\repos\UniTraj\unitraj\configs\method\MTR.yaml | 51 | contains "train_batch_size: 256"
C17 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=31 batch=128 \{"actions": 2563170 | exactly 1
C18 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex WOMD K=31 batch=128 \{"actions": 3150786 | exactly 1
C19 | output | T5\cl447_wayformer_train_h5_build\remote\ssh142_log\0073_10.2.15.142\stdout.txt | regex ^TypeError: LambdaLR\.__init__\(\) got an unexpected keyword argument | exactly 1
```
