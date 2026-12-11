# CL722 supplement 04 r2: lzf compression of the MTR input, faster routes to 142, and 241's cards, disks and training speed for a WOMD MTR build and training (r2 replaces the unsent file without r2)

Tier 1 - if this is wrong, the map scheme and the WOMD build host are decided on wrong numbers; recovered by repeating the measurement; the one training run is some tens of steps on a free 241 card, nothing builds a full dataset, and no formal run is changed.
Action: run [C01]
Written 2026-11-29 21:54 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_03_20261129.md` [C02]. Ordered by the owner at 21:46, all items in one round, results today [C03]; r2 adds his two items of 21:52 [C06]. Inputs: the MTR batch-0001 product on 243 and its copy on 142; existing files on 142, 243 and 241, read without change. Write targets: your task folders on 243, 142 and 241 (on 241 a new task folder under the disk you name). GPU use: one free 241 card for item 3.4. No label decoding, no formal run touched.

## 1 Item 1: lzf compression of the MTR input

1. On 243, repack the batch-0001 MTR file with lzf, read-only on the original, into your task folder. Field shapes, dtypes and values are unchanged. Chunking is yours to choose. Check: every field of every record in the repacked file equals the original byte for byte, verified by a stored digest per record, not by printing values.
   - If the Wayformer caches' lzf repack script is on the PC or 243, reuse its method and name it.
2. Report the compressed bytes per sample at 768 polylines, the ratio against 1,957,464 B, and the repack wall time and cores used.
3. Decode throughput through the deployed loader path:
   - Move a contiguous subset of the repacked file, about 1,000 records, to your CL722 task folder on 142.
   - Read it there with the deployed `MTRDataset.__getitem__` and collate, eight workers, no GPU, no model. Report samples/s and per-worker CPU time.
   - Records are decoded into tensors in memory and discarded. No value is printed or stored, and the same rule as the trial applies (training-split product, already read by the training step).
4. Also report the ratio for the first 256 polylines (slice before compression), for the 甲 comparison.

Pre-stated rule (reviewer's schedule [C04], section 4): 乙 if its compressed size is at most 0.87 MB per sample and the eight-worker decode keeps up with 10.6 ms per sample, otherwise 甲.

## 2 Item 2: routes to 142

1. From the records on the PC (start with `cl447_wayformer_train_h5_build` and `cl471_wayformer_training`), find how the Wayformer training caches reached 142: route, tool, bytes and duration. Report the achieved rate from those records.
2. Measure each route that exists without new trust on any server: 243 to 142 direct, 241 to 142 direct, and the relay through the PC with several parallel streams.
   - Use your existing pinned wrappers. A temporary SSH agent on the PC is allowed under the conditions of the direct-route ruling of 11-28 [C05].
   - Each test sends at most 4 GiB of an existing training product into your task folder on 142, for at most 10 minutes.
   - Report MB/s per route. A route that cannot connect is reported with its error, not retried more than once.
3. While a test writes to /tmp3, report the formal run's per-step times before and during, as in supplement 03.

## 3 Item 3: 241 for WOMD

1. Report:
   - `nvidia-smi` occupancy of both cards (processes, memory, owner);
   - every mounted filesystem with size, free bytes and whether it is rotational;
   - which disk holds the WOMD converted training scenes.
2. For each disk with at least 0.5 TB free, measure the direct-I/O read rate on an existing file. Use one reader and then eight, each at most 60 seconds and 16 GiB, as on 142.
3. State for 乙 (768, uncompressed and at the ratio from item 1) and for 甲 (256) whether the WOMD MTR input fits on that disk with 20% margin. Use the supplement 03 sizes [C02].

4. Training speed on 241:
   - Send a copy of the item-1 subset of about 1,000 records to your task folder on 241.
   - On a 241 card with no compute process of anyone, run the deployed MTR training step for some tens of steps. Run it at 乙 micro-batch 64 and at 甲 micro-batch 128, with the trial's settings (eight workers, prefetch 2, 4 warm-up steps, expandable segments, the LambdaLR adapter, the seven-call check).
   - Report wait and compute per step and peak memory against the card.
   - Building the MTR operators for this card is engineering and yours to do in your task folder.
   - Stops: as in the Phase B release, applied to whatever runs on 241 (any process you did not start is left alone; a card occupied by anyone is not used).
5. One WOMD MTR build on 241, if a 241 disk has at least three times the size of one training shard free: build one WOMD training shard's MTR input with the deployed build code into your task folder. This is a build, not a read; nothing is decoded or printed.
   - Report: build wall time, records emitted against the shard's identity-manifest rows, bytes.
   - If no disk has the room, report that and use the 243 pilot build rate instead.

Data that stays on 241: WOMD evaluation shards do not leave 241 [C06]. The MTR evaluation input on WOMD is built on 241. If the WOMD training input is built on 243, the training shards are the files copied from 241, and nothing else is.

Pre-stated rule for the WOMD build and training host [C06]: the option whose completion date (build finished and the three WOMD seeds trained) is earlier.
- Option 241: build on 241 (item 3.5 rate), train on 241 cards (item 3.4 step time, limited by the item 3.2 disk rate when that is lower).
- Option 243: copy the training shards from 241 to 243, build on 243 (pilot rate), move to 142 by the fastest route of item 2, and train on 142 after the nuPlan trainings, under the single-disk rates of supplement 03.
- The reviewer computes both dates from your numbers.
- The micro-batch and accumulation are the same on both datasets: 乙 64 x 4; 甲 128 x 2 if 甲 trains on a 32 GB card, otherwise 256.

## 4 Item 4: WOMD noise-control counts

Your supplement 03 found no WOMD noise arm. The WOMD registration addendum 04 (frozen) registers items 9 and 10 on WOMD [C07], and the Wayformer WOMD module v0.4 (draft, unsigned) carries them to the new models with 31L draws [C08]. Count the forwards per seed for K = 31 on the 5,858 WOMD windows with the same script, arms and zero-amplitude rules as for nuPlan. Name any difference of arms between nuPlan and WOMD, with the addendum's line.

## 5 Delivery

One report with the four items, raw outputs, receipts, scripts and digests. No decision is asked of you.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2146_compression_routes_241_wayformer_cert.md | 3 | contains "第 3 条（压缩测量）同意。把下面三项并进同一份派发，一次做完，今天出结果"
C04 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C05 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md | 38c81ce4a570d6f906e16c8c64b739f86b11feb69d7f479849c7f2d68553f917
C06 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2152_wayformer_cert_supp04_r2.md | 6 | contains "评估分片不离开 241，MTR 在 WOMD 上的评估输入在 241 上建"
C07 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C08 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md | 41 | contains "单对象平移 0.1/0.3/1.0/3.0 m 四幅、31L 次"
```
