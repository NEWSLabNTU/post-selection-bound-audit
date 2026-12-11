# CL788 补充 05 r2 · 四窗证书并发验收计划

Tier 2 - 四窗检验占 GPU 0 MIG，并应在训练步时超过界线时退出该次检验。输出用串行证书逐窗验收。
Action: none

实机在全量 `input_check` 通过后进入，按补充 05 r2 运行 4 进程和 8 进程两个独立任务。输入、模型、动作和串行证书来自原 20261007 四窗 [C01][C02][C03]。

| 性质 | 脚本与判据 | 通过例 | 单处变化拒绝例 |
| --- | --- | --- | --- |
| 范围与父进程 [C01][C02][C03][C04] | `prepare_parallel_watch_s05.py` 核全量验收已通过，与实机 `parallel_certificate_s05.py` 复核串行证书、四窗、20261007 和当前 MIG。记录 4 或 8 个 worker PID 与前向重叠时间。 | 4 或 8 个有重叠的子进程全部交回。 | 只将前序范围记为 rehearsal。 |
| 按序分片与批一 [C02][C03][C05] | 并发脚本用原 `predict_window` 和 batch 1，逐片核原串行行动与输入摘要，汇总每个动作一次、总计 7,537。 | 原 window 动作按记载的顺序接回，每批 1。 | 一段首动作位置单独移后一位。 |
| 逐窗字节等价 [C01][C02][C03][C05] | 并发脚本按原顺序、数组键和写入器组装分片，并逐窗 SHA-256 对串行证书。两个并发数均匹配才采用支持的并发方案，任一不同则用串行并保留原始差异。 | 替身的 4 与 8 组装均等于串行；实机四窗以原账本为准。 | 只改一个概率项，所在窗摘要不同。 |
| 训练护栏 [C01][C02][C03][C05][C06] | 入场重新取 `batch_s` 最新 60 个完整行做基线，沿用 r4 的 10% 触发值与采样。停止时先收回本次实际子进程的占用，再写回执。 | 合成步时升 8% 或实机在 10% 内。 | 只将观察中位步时增到基线的 111%。 |

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_SUPPLEMENT_05_CL788_AFTER_R5_r2.md | dbcb70cf19223d0122949c58675f860a911fd3850322ac80be02256bb098bf4c
C02 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C03 | sha | cl788_wayformer_ledger_stage_b/records/parallel_certificate_s05.py | 177d26f6ede239287c5e6bc2467cf3b28110ab0840d75525010512e1be80060f
C04 | sha | cl788_wayformer_ledger_stage_b/records/prepare_parallel_watch_s05.py | fec60052eae289d8d281ea09bc48e89dcc747d36007f8a20ec08c700ce17af60
C05 | sha | cl788_wayformer_ledger_stage_b/records/test_parallel_certificate_s05.py | 0d64e0f2e3dfde2b71cbb269a6a8102e7ec589782fd04fa7113fde5300a95316
C06 | sha | cl788_wayformer_ledger_stage_b/code/gpu_rehearsal_r4.py | dcb15f83fa1cf35bbef9a5e664104765625b990e588fde975dbfe38d62b42f9a
```
