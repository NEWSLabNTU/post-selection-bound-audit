# CL722 supplement 04: lzf compression of the MTR input, faster routes to 142, and 241's cards and disks for a WOMD MTR build and training

Tier 1 - if this is wrong, the map scheme and the WOMD build host are decided on wrong numbers; recovered by repeating the measurement; nothing here trains, builds a full dataset or changes a formal run.
Action: run [C01]
Written 2026-11-29 21:48 by the reviewer. To: the executor session that delivered `DELIVERY_CL722_SUPPLEMENT_03_20261129.md` [C02]. Ordered by the owner at 21:46, all three items in one round, results today [C03]. Inputs: the MTR batch-0001 product on 243 and its copy on 142; existing files on 142, 243 and 241, read without change. Write targets: your task folders on 243, 142 and 241 (on 241 a new task folder under the disk you name). No GPU use, no label decoding, no formal run touched.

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

Pre-stated rule for the WOMD build and training host:
- WOMD builds and trains on 241 if three conditions hold:
  - a 241 disk holds the chosen scheme's input with 20% margin;
  - its eight-reader rate is at least the chosen scheme's stored bytes per sample divided by its per-sample compute time (乙: 10.6 ms at micro-batch 64; 甲: 6.0 ms);
  - one 241 card is free for the training period.
- Otherwise WOMD builds on 243 and moves to 142 by the fastest route from item 2.
- The micro-batch and accumulation are the same on both datasets. 乙 64 x 4 needs about 19 GB and fits a 32 GB card. 甲 at 256 needs about 37 GB, so 甲 on 241 would run at 128 x 2 on both datasets.

## 4 Delivery

One report with the three items, raw outputs, receipts, scripts and digests. No decision is asked of you.

```claims
C01 | exec | T5\cl722_mtr_trial_dispatch\trial_data.py | 3d6af5d10f212456a44d0daf58eb6ee7c7d8b57883e2dc4b8c21f0ffffa3a393
C02 | sha | T5\cl722_mtr_trial_dispatch\DELIVERY_CL722_SUPPLEMENT_03_20261129.md | 4171d0c83d4aeca8f5c3cb1c251e53ab875868e3276a0ef90097aa4c86e63465
C03 | ruling | T5\cl722_mtr_trial_dispatch\RULINGS_2026-11-29_2146_compression_routes_241_wayformer_cert.md | 3 | contains "第 3 条（压缩测量）同意。把下面三项并进同一份派发，一次做完，今天出结果"
C04 | sha | T5\cl722_mtr_trial_dispatch\SCHEDULE_MTR_WAYFORMER_AND_DECISIONS_20261129_r2.md | abb4ee0f0f66f1fcf38e3954bc7e40446d97aee7aeea43b365e8d838550d524e
C05 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_DIRECT_ROUTE_TRY_r2.md | 38c81ce4a570d6f906e16c8c64b739f86b11feb69d7f479849c7f2d68553f917
```
