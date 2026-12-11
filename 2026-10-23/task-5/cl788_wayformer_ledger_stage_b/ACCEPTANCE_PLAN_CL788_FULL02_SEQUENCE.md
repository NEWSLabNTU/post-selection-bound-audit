# CL788 全量账本 · 逐颗交接与串行恢复验收

Tier 2 - 执行器负责限于本任务的三颗账本。前序终态与相同卡约束决定下一步能否起动。
Action: none
写于 2026-11-30 15:48（台北时间）。

20261006 正式账本已按 r6 运行。完整交接执行器消化同一个作业的终态，在同一卡上逐颗运行证书、抽验、比较和裁定。第三颗的训练终态和 checkpoint 由正式入口重新核对。[C01][C02][C03][C04][C05][C06]

| 性质 | 检查位置与来源 | 通过例 | 单项变化拒绝用例 |
| --- | --- | --- | --- |
| 前序终态与产物 | `coordinate_full02.py` 复核每次启动的 PID 和 seed 与终态 JSON 匹配，继续后序前核完整结果。按 06 → 07 → 08 顺序写 DELIVERY。[C05][C07][C01] | 初始账本完成且后序的抽验与装批通过，交付就绪。 | 单改当前终态为 stopped，使后序动作不启动。 |
| 抽验差异与训练护栏 | r7 抽验不一致的原始回执触发已放行的 r6 串行恢复。护栏、意外错误和比较调查门保留原输出并停下。[C01][C05][C08][C04] | 固定抽验差异回执、原错误归因相符时，进入一次串行路线。 | 单把停因改成训练护栏，无串行恢复。 |
| 20261008 入场 | 等待 daemon 的 finished / 150 和正常退出，接着 r6 再核末轮终态、RUN_LINEAGE 与检查点字节。[C01][C05][C08][C03] | finished 且完成 150 轮后准入。 | 只把完成轮数改成 149，拒绝生产。 |
| 按颗出具与整体收尾 | `DELIVERY.json` 绑定两份账本头、索引、完成标记、比较、差异、裁定及 GPU / 抽验文件。三颗均有交付回执后输出序列终态。[C05][C01][C04] | 三颗对应具名证据齐全。 | 缺一个比较或账本回执，摘要构造失败并保留未完成状态。 |

首次运行前记录脚本、验收计划和 r7 代码清单摘要。等待仅由这次全量账本的执行器处理，终态与进度供本会话的只读查询。[C05][C09][C04]

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md | a6d99fd06f59576369560f2874e664c88b6cfb98003d562f4a742898f4e14dea
C02 | sha | cl788_wayformer_ledger_stage_b/records/FULL02_STATUS_04_RAW.txt | a24b463e0714cbfb02761c9cc02751fb1a06c6ea7b60154ce8d5879e1fc137d4
C03 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_R6.md | b4ef030da5ad3b5a3c891adc454b0dee1ffdcbed93b926df511b4a4a17fccd2d
C04 | sha | cl788_wayformer_ledger_stage_b/ACCEPTANCE_PLAN_CL788_FULL02_R7.md | ee26284480527e66dd9c3f6470c7044048ba74a1dabe302f8afbe7db09a64916
C05 | sha | cl788_wayformer_ledger_stage_b/records/coordinate_full02.py | 237d592108b0317edeec2b768e895b8c46062726567ba118974888782650f518
C06 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
C07 | sha | cl788_wayformer_ledger_stage_b/records/run_full_ledger02_r7.py | 6815a2d805df3abd6d968bf29cfe462153d1fda2974ee7d213cdd011f6f7501d
C08 | sha | cl788_wayformer_ledger_stage_b/records/test_full02_sequence.py | 94719638ca21540e88530cb3f7648f95667ed48db7cc928ac9104bc9f3d4c776
C09 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r7.txt | e06bd618f829d50321481935c821439cba9d9420ba8052c2a16530d25b4d8ab4
```
