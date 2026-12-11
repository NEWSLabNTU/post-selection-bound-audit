# WORKER_RESERVE_SECONDS derivation, v1 (2026-11-14)

中文摘要：按工程取舍第 2 条，工作进程预留时间 = max(600 秒, 3 × 预算检查之间最长的观测间隔（含一次 V0 评估）)。依据 241 上 5 条 Q 重跑返回的证据：唯一没有预算检查的连续阶段是数据加载加加载后 GPU 等待，最长 134 秒；3 × 134 = 402 秒，小于 600 秒，所以取 600 秒（原暂定 900 秒）。这个值只缩短批准时限内的可用训练时间，不延长任何时限。

## Rule
ENGINEERING_DECISIONS_V1 decision 2: one reserve constant replaces the two proposed margins (finalization R and evidence M). Value = max(600 s, 3 x the longest observed gap between budget checks, including a V0 evaluation), derived from the returned 241 rerun evidence (no GPU action). It only shortens usable training time inside the approved limits and never extends a limit; the budget tool counts it per run.

## Evidence (returned readbacks on this machine, RERUN_V1_241/A4_ACTIONS/*_r1/ATTEMPT1/RETURNED/*/provenance_summary.json)
| run | load gap (post_load - startup check) | training_seconds | total_worker_seconds | other non-training time | s per update |
|---|---|---|---|---|---|
| qout1001 | 78 s | 6202 | 6443 | 163 s | 0.323 |
| qout1002 | 73 s | 5927 | 6159 | 159 s | 0.309 |
| qout1003 | 134 s | 6322 | 6614 | 157 s | 0.329 |
| qraw1002 (k2) | 71 s | 10511 | 11112 | 530 s | 0.547 |
| qraw1003 | 92 s | 6483 | 6761 | 185 s | 0.338 |

(qraw1001 ran on 243 and is not 241 evidence.)

## Gaps between budget checks (trainer v8 / run v17)
- Data load (load_d0_v0) plus the post-load GPU check and wait: no budget check inside. Observed at most 134 s. This is the longest unchecked interval.
- Training: one check per update (observed 0.31-0.55 s per update on average, V0 evaluations included).
- V0 evaluation (step 0 and the 20 scheduled ones): trainer v8 checks before every 32-record batch (finding 6), so one gap is one batch.
- FLOPs measurement and finalization (serialization, checkpoint and provenance writes): checks between steps; the whole remaining non-training time is 157-530 s, split over many checked steps (530 s includes the full step-0 V0 pass on the slow shared-GPU run).
- The returned evidence has no per-step timestamps, so the in-training gaps are bounded by the averages above, not measured one by one.

## Value
max(600 s, 3 x 134 s = 402 s) = **600 s**. Set in formal_training_run_v17.py (`WORKER_RESERVE_SECONDS = 600`); the provisional 900 s is withdrawn. Stage v19's own margins (guard T + 660 s, run-one entry T + 600 s) are separate and unchanged.
