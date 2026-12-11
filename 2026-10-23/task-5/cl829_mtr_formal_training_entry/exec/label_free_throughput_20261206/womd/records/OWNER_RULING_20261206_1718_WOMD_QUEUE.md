# Owner ruling, WOMD throughput slot (recorded 2026-12-06T17:18:56+08:00, clock read in the preceding tool call)

Context: the executor reported that the running serial driver `run_three_seeds_nas.py` (PID 1693931; seed-06 child PID 1693936) launches seed 07 within seconds after seed 06's native exit and chain/NAS check (lines 108-141), with no stopping point or control file, and that ssh_log.py permits only a user-approved `kill -TERM "$p"`, not STOP/CONT. Three options were offered (replace driver; GPU0 in parallel; WOMD not measured now).

Owner's answer, verbatim (AskUserQuestion reply in this session):

> 选 WOMD 先不测，并补充：不动 run_three_seeds_nas.py，不对 1693931 或 1693936 发任何信号，07、08 照现行队列接续。不依赖权重的准备（部署、服务器干检、输入名单与摘要落盘）现在照做并交付。实测改为：MTR WOMD 08 训完后、正式账本生产前，在 241 GPU1 上用 06 的 epoch40 权重做一次，仍按派单 45 分钟总占卡与测法；若此前 241 出现无人占用的空卡，先报告再测。本次 WOMD 段报告“07 已按队列开训，未测，原因：驱动无停靠点”。nuPlan 那次照派单执行。

Consequences applied by this executor:
1. No change to `nas_cuda_recovery10/run_three_seeds_nas.py`, no signal to PID 1693931 or 1693936; the dispatch's queue-insertion authorization (section 2) is not used.
2. Weight-independent preparation only: deployment, server dry checks (no GPU), input list and digests written to disk; delivered now.
3. Measurement moved: after MTR WOMD seed 08 completes and before formal ledger production, 241 GPU1, seed 06 epoch-40 checkpoint, the dispatch's 45-minute total card budget and method. If an unoccupied card appears on 241 earlier: report first, then measure.
4. The WOMD segment of the delivery states: 07 continues per the queue, not measured, reason: the driver has no stopping point. (The "07 已按队列开训" status is written only once observed; until then the report states the observed queue state with its time.)
5. nuPlan segment: handled by the nuPlan executor session per the dispatch.
