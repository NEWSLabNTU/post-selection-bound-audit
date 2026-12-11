# WORKER_RESERVE_SECONDS, v2 (2026-11-14; replaces V1 after Codex P1 round 2 non-blocking item 2)

中文摘要：V1 把 600 秒写成"由证据推导出的上界"，这一点说过头了。Codex 指出：每次更新的平均时长不能限定单个无检查间隔；134 秒的加载段也不能证明它是训练、FLOPs 测量和序列化全过程中最长的间隔；而且 run v17 在加载后的 GPU 等待中其实有检查。本版改为：600 秒是工程上的预留量（工程取舍第 2 条的最小值），现有证据与之相容，但证明不了它对任意卡顿都足够。预留只缩短批准时限内的可用时间，绝不延长时限；有限的预留也不能保证在任意卡顿或 I/O 故障下一定写成证据，写不成时按"证据缺失"停下报告。

## What the value is
`WORKER_RESERVE_SECONDS = 600` is an **engineering allowance**: the floor that ENGINEERING_DECISIONS_V1 decision 2 sets (max(600 s, 3 x the longest observed gap between budget checks)). It is not a derived upper bound on any gap. It only moves the worker's own budget check earlier, inside the approved limits; no limit is extended. The budget tool counts it per run.

## What the evidence shows, and what it does not
Returned 241 Q reruns (RERUN_V1_241/A4_ACTIONS/*_r1/ATTEMPT1/RETURNED/*/provenance_summary.json; qraw1001 ran on 243):

| run | startup to post-load check | training_seconds | other worker time | s per update (average) |
|---|---|---|---|---|
| qout1001 | 78 s | 6202 | 163 s | 0.323 |
| qout1002 | 73 s | 5927 | 159 s | 0.309 |
| qout1003 | 134 s | 6322 | 157 s | 0.329 |
| qraw1002 (k2) | 71 s | 10511 | 530 s | 0.547 |
| qraw1003 | 92 s | 6483 | 185 s | 0.338 |

- The startup-to-post-load interval contains the data load, which has no budget check inside it, followed by the post-load capacity wait, which does check (wait_for_post_load calls check() before every observation). Its longest observed value, 134 s, is therefore an upper bound on the unchecked data load in these runs only.
- The average time per update does **not** bound an individual unchecked interval; the returned evidence has no per-step timestamps.
- The non-training worker time (157-530 s) covers the FLOPs measurement, the step-0 V0 evaluation (checked per 32-record batch in trainer v8), finalization and serialization. Its parts were not timed one by one. So these runs do not establish that the data load is the longest unchecked interval.
- Consequence: the evidence is consistent with 600 s (no observed interval comes close to it, and 3 x 134 s = 402 s), but it does not prove 600 s sufficient for every phase or for unusual stalls.

## What a finite reserve cannot guarantee
A reserve does not guarantee durable evidence under arbitrary stalls, a hung filesystem or I/O failures. If the record cannot be written before the parent's hard deadline, the run's evidence is missing, which the registered rules treat as stop and report (never instability, never a silent success).

The real-worker regression `run17fin` (test_run17_finalization_v1, shortened-reserve case) shows the mechanism working: with a 40 s reserve and every check slowed to 1 s, the soft budget fires and the record is complete before a 90 s hard deadline. That is evidence for the mechanism, not for the size of the production reserve.

## Status
The value stays 600 s. The derivation in run v17's module docstring and in the self-check is corrected to this wording. A measured per-phase bound (for example timing the longest gap between checks in the calibration batch's own evidence) may refine the allowance later; it would need its own reviewed change.
