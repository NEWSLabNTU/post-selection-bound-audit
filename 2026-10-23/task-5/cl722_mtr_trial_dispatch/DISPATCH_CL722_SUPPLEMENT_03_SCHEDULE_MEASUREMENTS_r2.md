# CL722 supplement 03: three read-only measurements for the MTR schedule (disk read rates and space on 142; WOMD per-sample bytes and training count; noise-control forward counts; r2, the file without r2 was refused by the commit check and is void)

Tier 1 - if this is wrong, the schedule table and the two open rulings (MTR map scheme, MTR evaluation batching) rest on wrong rates or counts; recovered by repeating a read-only measurement.
Action: read-only [C01]
Written 2026-11-29 10:00 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_PHASE_C_20261129.md` [C02]. Ordered by the owner at 09:58 [C03][C04]. Inputs: files on 142 and 241 read without change; registration files on the PC. Write targets: your task folders (on 142 the CL722 task folder; on the PC this folder). No GPU use, no build, no label read.

## 0 Context, and one ruling you need

- The owner ruled that Wayformer evaluation uses single-sample forward [C03]. Item 3 below therefore counts Wayformer's noise-control forwards too, because the plan runs noise controls with the ledger's own batching [C05].
- The map scheme and MTR's evaluation batching are not ruled. Report numbers; no recommendation is asked of you.

## 1 Item 1: disk read rates and space on 142

1. List every mounted filesystem on 142 with size, free bytes, device and whether it is rotational, and which of them the formal Wayformer reads or writes. For each disk that could hold MTR training input (/tmp3 and any other with at least 1.5 TB free), report free bytes.
2. For /tmp3 and each such candidate disk, measure the read rate bypassing the page cache (direct I/O, so no cache drop is needed and no file has to be cold). The reads use existing files, and no test file is written outside your task folder.
   - Measure one sequential reader.
   - Measure eight concurrent readers at different offsets, which approximates eight loader workers.
   - Report MB/s for each.
   - Bounds: at most 60 seconds and 16 GiB read per measurement.
3. For /tmp3, report the formal run's per-step time (from its per-step record) during each measurement and during an equal window just before it, as in Phase C.
4. Stops: the formal run's identity, PID, state or card changes; any measurement would need root, a cache drop or a write outside your task folder.

## 2 Item 2: WOMD per-sample bytes and training sample count for MTR

1. Per-sample bytes. Derive the per-sample tensor bytes of the MTR input from the field shapes and dtypes that the deployed MTR dataset code produces under our read config, at 768 and at 256 map polylines.
   - The derivation must first reproduce the nuPlan values measured on 243: 1,957,464 bytes at 768 and 753,240 at 256 [C06].
   - Then apply the WOMD settings (past and future lengths, object cap, map caps) that the WOMD MTR build would use, and state where each setting comes from.
   - If a setting for WOMD is not fixed in any file, say so and give the value under each candidate.
2. Training sample count. Count the WOMD training samples that the deployed MTR selection of center objects would produce, label-free: from scenario metadata and object-of-interest lists, or from an existing WOMD training cache built by the same UniTraj selection rule, if you show that the rule is the same. No future trajectory is read.
   - Report the count, the files and lines it comes from, and the total input size at 768 and 256 polylines.
   - Do the same count for nuPlan from the batch-0001 manifest and the build reports, so that the nuPlan training count used in schedules no longer rests on Wayformer's step count.
3. If 241 is not reachable by your existing pinned wrapper, do item 2 from files on the PC and 243 where possible, and list what needs 241.

## 3 Item 3: noise-control forward counts per seed

1. From the noise-control registration and its addenda named in the plan's source register (codes NC, NC1, NC2, NC3), plan section 2.4 [C05] and design page r9, sections 8.2 and 8.6 [C07], count per seed the forwards of every registered noise-control arm: N1 and N1b at each amplitude, N2 at each amplitude, every zero-amplitude check that runs forwards, the fixed U32 control if it runs forwards of its own, and scheme C if it runs forwards of its own.
   - Count for K = 31 (Wayformer and MTR) on the nuPlan development windows.
   - Count on WOMD if a WOMD noise control is registered anywhere; otherwise state that none is registered and name the files you searched.
2. Use the per-window object counts already used for the ledger counts [C08], by script.
3. Acceptance: the same script, run with K = 14, reproduces the AutoBot counts recorded for the executed noise controls, at least the zero-amplitude N2 count of 2,915 windows, 14,828 batches and 1,688,922 actions per seed [C09], and any per-arm forward counts that record or its receipts state. A count that cannot be reproduced is reported as such and not used.
4. Report per arm and in total, and state whether MTR and Wayformer counts are equal by construction.

## 4 Delivery

One report with the three items, raw outputs and receipts, and the scripts with their digests. No schedule table is asked of you; the reviewer writes it from your numbers.

```claims
C01 | exec | T5\cl684_design_r7_section8\count_forwards_cl684.py | 8d7dc46b51cbc84bc1749291823c8dc01b71eabb3d39c7f604afee4cec866129
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_PHASE_C_20261129.md | 41e2999347a8163bb06ec9ad2f558f4ddf1c9cf2658b7557b62acc78cea7e694
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | 3 | contains "B 中 Wayformer 用单样本前向，可以现在单独裁。"
C04 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_0958_wayformer_single_sample_and_measurements.md | 4 | contains "先由你补一份只读测量，三项一起做"
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 276 | contains "各用本种子账本 batch、实际尾批、不跨窗、不加陪同行"
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\3103_10.4.42.243\stdout.txt | regex MAX_TENSOR_BYTES_PER_RECORD \{"256": 753240, "768": 1957464\} | exactly 1
C07 | sha | T5\cl695_design_r9\DESIGN_MTR_THIRD_MODEL_DRAFT_20261128_r9.md | 7ecc25579ef1714a4875600e0e6588500196a2f8cb59a83a0978b0eef0269fd1
C08 | output | T5\cl684_design_r7_section8\count_forwards_cl684_run1.txt | regex NUPLAN_DEV K=31 batch=128 \{"actions": 2563170 | exactly 1
C09 | line | T5\cl286_noise_controls_execution\amendment02\authority\CODE_FREEZE_CL286.md | 275 | contains "2,915 窗、14,828 批、1,688,922 个动作"
```
