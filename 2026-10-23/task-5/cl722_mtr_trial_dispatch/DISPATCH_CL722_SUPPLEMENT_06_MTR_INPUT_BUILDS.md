# CL722 supplement 06: full MTR input builds — nuPlan on 243 (moved to 142), WOMD training and evaluation inputs on 241; scheme 乙, stored lzf

Tier 2 - if this is wrong, the formal MTR trainings and evaluations start from inputs built with the wrong settings, or a build run left unattended disturbs the formal Wayformer run or another user's work; recovered by rebuilding, at the cost of days.
Action: run [C01][C02]
Written 2026-11-29 23:24 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_05_CLEANUP_CLOSEOUT_20261129.md` [C03]. Ordered by the owner at 23:22 [C04]; map scheme and host by the pre-stated rules [C05]. Inputs: the nuPlan training scenes on 243 as used for batch 0001; the WOMD converted training and validation shards on 241. Write targets: new task folders on 243 `/mnt/disk1`, 142 `/tmp3` and 241 `/home/thsxw`. No GPU use.

## 0 Settings (fixed; a difference is a stop)

- Build code and read config: the CL680 stage-A build that produced batch 0001 [C01][C06]. 768 polylines, 32 object slots, 21 history and 60 future frames, interval 1.
- WOMD uses the same frame lengths. Source: the frozen WOMD training registration, history 21 and future 60, interval 1, start frame 0 [C07]. The Wayformer WOMD module draft carries the same numbers [C08]. Any WOMD setting that the build would take from somewhere else is reported before the build starts.
- Storage: lzf by the method of supplement 04 (the Wayformer repack method, one lzf chunk per array field), verified per record by a stored digest over field names, dtypes, shapes and contents.

## 1 nuPlan on 243, then to 142

1. Build batches 0002 to 0020 with the batch-0001 code, config and invocation, one batch at a time, resumable per batch. Batch 0001 exists; reuse its verified product and its lzf copy from supplement 04.
2. Each batch's key set equals the Wayformer key set of the same batch, as checked for batch 0001. Report the per-batch counts and the 20-batch total against the 705,832 keys of the Wayformer build.
3. Repack each batch with lzf and verify. The uncompressed products stay on 243 until the owner says otherwise.
4. Move the lzf products to a new folder on 142 `/tmp3` through the PC relay: parallel streams, resumable chunks, digest equality on arrival.
   - Before and during each transfer, report the formal Wayformer's per-step times from its per-step record.
   - If its median step time rises by more than 10% over the preceding window, lower the transfer rate. This threshold guards the formal run and is a constraint, not a measurement.
5. Low priority on 243 (nice and ionice idle class); other users' jobs on 243 are not disturbed.

## 2 WOMD on 241

1. **Training input.** Build the MTR input of the 100 training shards from `/mnt/evo` converted_v2 into your task folder on `/home/thsxw`, with the deployed build code as in the one-shard build of supplement 04 [C02]. Repack with lzf and verify. Report emitted records per shard against the identity manifest; the one-shard test emitted six more than the manifest.
2. **Evaluation input** [C04]:
   - Build on 241 the MTR evaluation input for the registered WOMD evaluation windows. The key set must equal the 5,858 windows of the registered window list.
   - The evaluation shards and the built evaluation input do not leave 241.
   - This is a build, not a read. Record it in the WOMD access log the way earlier WOMD evaluation-cache builds were recorded. Find that log and the precedent entry in the records (start with the WOMD registration addendum 04 and the CL250 line). If no log or precedent can be identified, stop and ask before building.
   - No process opens, prints, summarises or reads back a future-trajectory field of the evaluation input. Checks use keys, counts, shapes, dtypes and file digests.
3. Low priority on 241. The cards are not used. Other users' processes are left alone.

## 3 Not part of this dispatch

- Intention-point clustering, which runs after the full training build, per dataset.
- The 241 training-speed measurement, which runs when a card is free (separate release).
- Any training.

## 4 Delivery

Partial deliveries are welcome as each dataset completes. Each delivery gives: per-batch or per-shard counts and digests; lzf ratios; build and transfer times; the formal run's step times around the transfers; and the access-log entry for the WOMD evaluation build.

```claims
C01 | exec | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_build.py | 88bea1269e51b378a5b682eee1ac7d8e31f49080ec1523d693baa826356f86f6
C02 | exec | T5\cl722_mtr_trial_dispatch\records\supp04_20261129\build_womd241.sh | 47e3e0d3c5cdebc83cbe4966633b9bdf9a28a745917d523d1ef703ce05d7658f
C03 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_05_CLEANUP_CLOSEOUT_20261129.md | f3dd2201aa8ea5a33f7621de6cea723488dee98327809dccf937de4597ed36ba
C04 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2322_builds_and_mtr_packing.md | 3 | contains "WOMD 评估输入在 241 上建，照“建不是读”记账，不打开未来字段，评估分片不离开 241"
C05 | sha | T5\cl722_mtr_trial_dispatch\GATE_SUPP04_AND_DECISIONS_MAP_SCHEME_WOMD_HOST.md | 6d6d6919e81a31b4005032832bd1fbd6efbf28bce871015529179a13cd2984b4
C06 | sha | T5\cl680_cl678_mtr_pilot_build_exec\code\mtr_read_config.json | c8e7364b1697ada463f8ee00d7bd51bff5cf018209d8f77e44aa5635edb8f97b
C07 | line | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 40 | contains "历史 21 帧、未来 60 帧，`trajectory_sample_interval = 1`"
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 12 | contains "每场景起帧 0、21 历史＋60 未来、interval=1"
```
