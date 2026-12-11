# CL787 A 阶段把关（r3；前两份缺代码块结束符被拒，作废）

Tier 1 - if this is wrong, stage B builds the real Wayformer ledgers on code that does not meet the registered properties; recovered at the stage-B release, before any real forward.
Action: none
Written 2026-11-30 09:57 by the CL779 reviewer. Delivery [C01]; dispatch [C02]; plan [C03]. Nothing runs.

## 1 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 验收计划的摘要先于首次运行 | 计划 03:09:23、其 CLAIMS 03:09:29、测试输出 03:09:47（文件时间）；CLAIMS 记 draft sha 99b1999b… [C03][C04] | 成立 |
| 2 | 代码与清单 | `cl787_stage_a/SHA256SUMS_CODE.txt` 12/12 相符 [C05] | 成立 |
| 3 | 交付报告提交检查 | CLAIMS 回执 RESULT: PASS | 成立 |
| 4 | 模型前向不走算 loss 的分支 | `wfledger/adapter.py` 第 95–116 行：只调用 `_forward`，进入前检查评估态、确定性算法与 highest 精度 [C06] | 成立 |
| 5 | 双账本顺序与隔离 | `wfledger/scoring.py` 第 143–213 行：正式打分、正式半径、证书、证书半径依次；证书失败与半径失败各自捕获、写失败回执，不回到正式输出；标签每窗只读一次 [C07] | 成立 |
| 6 | 逐窗最佳动作 | `wfledger/scoring.py` 第 61–67 行：只取替换，收益严格大于 0 才取，正并列保留账本次序第一个，否则弃权 [C07] | 成立 |
| 7 | 测试只用替身、未连服务器 | 报告第 3、4 节；父层工具扫描 | 执行方陈述，未核：远端调用 0 次，我没有独立的会话记录可对 |

结论：A 阶段接受。

## 2 留给 B 阶段的（报告第 3 节与我的审读）

1. 真实生产者还没绑定：142 上 Wayformer 的构造器与配置、三颗末轮检查点、从真实开发 H5 经白名单投影历史的缓存生产器，以及 HDF5 读取库。
2. 装批比较的状态只有 ready 才能进入访问。修订 03 r10 第 1 节第 3 条与第 5A 节第 2 条 [C08] 要求：坐标差超过 0.1 mm 要在冻结前调查，超过 1 mm 时这项比较在查明原因前不进科学解读，这些都要在访问前“判定完”。现在代码没有“调查判定后继续”的入口，B 阶段要补一条按摘要绑定判定记录的路径；判定内容由审查方写、负责人定，不由代码定。
3. 规模：替身是 159 个动作；真实开发集每颗种子约 256 万个动作、两份账本。

```claims
C01 | sha | T5\cl471_wayformer_training\REPORT_CL787_STAGE_A_20261130.md | 03e6c3da5b5cc5f2404ba5bf27add5a179ea7397ff7651f0cab0c47adf033b3a
C02 | sha | T5\cl787_wayformer_ledger_stage_a\DISPATCH_CL787_WAYFORMER_LEDGER_SCORING_STAGE_A_r2.md | 7f82c511fad4b89db326f5e2e7c6382fe728972313237f4f4d51a01200a43de3
C03 | sha | T5\cl471_wayformer_training\ACCEPTANCE_PLAN_CL787.md | 99b1999b6603e106c85a62dcbe271ae3629ed15f106396356672f3094387473b
C04 | sha | T5\cl471_wayformer_training\CLAIMS_ACCEPTANCE_PLAN_CL787.txt | 88c6f84747e367b2df7c0b41a75b5a6ec0dad2b48e91ea9dff31ccabdfcd8dc6
C05 | sha | T5\cl471_wayformer_training\cl787_stage_a\SHA256SUMS_CODE.txt | 9a05e5a0a0a888c1fec6ee76d8d2287a022dccc0866dda9ed21e2c6d0ed2e639
C06 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 116 | contains "prediction = self.model._forward(history)"
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 61 | contains "def window_best(actions, gains):"
C08 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
```
