# Seed 07 a0001: first optimizer update and first-epoch duration (record, 2026-12-07 23:5x)

Asked once by the user (19:4x rule: "07 起跑后，回读第一次 optimizer 更新和第一轮的时长，报一次").
Source: #6364, 23:55:28–23:55:34 local, read_s07_first_epoch_r2.sh (request_sha256 1338f331…104a), read only.
Wall times: perf_counter (CLOCK_MONOTONIC) rows of timing_rank0.jsonl mapped with 241's own monotonic and wall clocks
read in the same process; the mapping agrees with the timing file's mtime to 1.3 ms. Local time = UTC+8.

| Item | Value |
|---|---|
| Child launch (launch.json) | 21:14:05.16, pid 3177161, mode train, config 770006…147d |
| Epoch-1 loop start (on_train_epoch_start) | 21:17:09.22 (184 s after launch: start-up, dataset, trainer) |
| First optimizer update | end of epoch 1 batch 3 (4 batches per step): global_step 0 → 1 at 21:17:13.19, 3.97 s after the loop start, 188 s after launch; lr 0x1.a36e2eb1c432dp-14 (1e-4); AdamW (lr 1e-4, weight decay 0.01) |
| Epoch 1 | 7602 batches, 486484 samples, 1901 steps |
| Epoch-1 loop duration | 7675.8 s = 2 h 07 min 56 s (21:17:09.22 → 23:25:05.03) |
| of which inside batches / between batches | 6473.7 s (mean 0.852 s) / 1202.1 s (mean 0.158 s) |
| Epoch-1 checkpoint | epoch=001-b6a6e619d7c534adf.ckpt, step 1901, file mtime 23:25:06.67; run events nas_archive_attempt + nas_archive_complete + checkpoint_replica |
| Gap epoch 1 end → epoch 2 loop start | 50.7 s (23:25:05.03 → 23:25:55.76) |
| Launch → epoch-1 checkpoint | about 2 h 11 min |
| At 23:55:34 | epoch 2 batch 1846, step 2362; 1847 epoch-2 batches in 1778 s = 1.04 batch/s |

Rate over the evening (batches/s, from polls and this readback): 21:20–22:19 0.794 (another account's job on GPU1,
GPU1 98–100 %); 22:19–22:50 0.956; 22:50–23:20 1.34 (that job gone by 22:50); 23:26–23:55 1.04 (GPU1 only 07,
73 % at 23:55; host load 12–17, vmstat bi up to 120964 blocks/s; GPU0 two processes of other accounts at 100 %).
So the epoch-1 rate is not explained by the GPU1 co-tenant alone; host CPU/I-O load is a plausible second factor,
not established. For comparison seed 06 a0016's last stretch ran at about 0.39 steps/s ≈ 1.57 batch/s.

Projection (estimate only, holds only at the measured rates): 1.0–1.34 batch/s → 1.6–2.1 h per epoch → the remaining
39 epochs of 07 take about 2.6–3.5 days, before 08 starts. Not a deadline; it moves with the host load.

Concurrent readings at 23:55:32: GPU1 20896 MiB used / 11255 free / 73 % (only 3177161, ours, child of driver 322219);
GPU0 10951 used / 100 % (pids 1054522 8822 MiB, 1729349 2096 MiB, not ours); load average 12.10 / 15.95 / 16.98.
