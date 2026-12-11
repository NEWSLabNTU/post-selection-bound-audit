# 裁定记录（r2；无 r2 的文件被提交检查拒绝，作废）：修订 03 签字前（负责人 01:21）

Tier 3 - if this is wrong, the signed packing clauses let a radius failure after the label read touch the formal outputs, or carry an inaccurate basis for the batch choice; recovered before signature.
Action: none
Written 2026-11-30 01:23 by the CL779 reviewer. Sign request [C01]; r9 [C02]; r10 [C03]; v1.0 [C04].

## 1 裁定的内容（逐句对应负责人原话）

1. "签字请求基本同意。签之前出 r10，只改一处：第 5A 节第 2 条加一句……发 Codex 只确认这一处差异。" → r10 [C03] 只改第 5A 节第 2 条；CONFIRM9 只请 Codex 核这一处差异。
2. "第 1 项选择的依据改写准确：v1.0 第 414 行的 batch 128 是训练批量，评估批量那里列为待签，128 是你的选择。" [C04] → 设计页 r10 改写依据。
3. "MTR 条款 r5 现在不签，接受为草稿，随 MTR 设计页 r10 签；到 r10 时对照 MTR r9 核一下概率加权 ADE 用 64 路概率是否和登记口径一致。" → MTR 条款 r5 保持草稿状态；该项核对列入 MTR 设计页 r10 的待办。
4. "CL739 的事交给 `审查CL739` 会话，你写的补充 10（0e26e38e）已经被它的 r2 取代，不发，你也不再处理 CL739。" → 补充 10 作废；本会话不再处理 CL739。

## 2 核对表（项、来源、结果）

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 第 414 行的 128 是上游训练批量的显存先验，评估批量列为待签 | v1.0 [C04] 第 414 行（"上游 batch 128 的先验峰值约 28.5 GB"、"需签实际 train/eval batch"） | 成立；我在签字请求 [C01] 第 1 项里写"并记有上游 batch 128"，把它当成依据，属于夸大，TALLY +1 |
| 2 | 真值坐标不落盘，误差半径只能在访问内算 | v1.0 [C04] 第 280 行 | 成立 |
| 3 | r9 第 5A.2 条只写了证书一侧的失败，没有写半径失败 | r9 [C02] 第 5A 节第 2 条 | 成立 |

## 3 审查方补充（待确认，随 CONFIRM9 和签字一起定）

负责人给的那句我扩成了两句话写进 r10，理由如下。

- 半径不是按读数算的，是按每个损失算的。它的失败影响所有依赖严格区间的产物：第 1 轴，以及证书分数不可用时第 2 轴的区间认证计数（还有经由第 4 节传到迁移界的认证源分支）。只写"该读数的第 1 轴"会漏掉第 2 轴。
- 要做到"不影响正式回执"，半径要写在正式输出及其摘要之后，并且有自己的回执或失败状态；否则一旦半径属于正式回执，它失败就会连带正式回执。r10 把这个次序也写明了。

```claims
C01 | sha | T5\cl779_wayformer_amendment_03_packing\GATE_CL779_CODEX_CONFIRM8_AND_SIGN_REQUEST.md | 9923d625ca2527cd1a06dd4f520b9d069237b21ccb99270a495fd318598cbab8
C02 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r9.md | 57010a6ec8bbafe7bfb8d69a6ee3c45426af8590bb5079b02bb5a30ab761c7e3
C03 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C04 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 414 | contains "需签实际 train/eval batch"
C05 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 280 | contains "真值坐标、逐帧误差向量、稀疏格分位不落盘"
```
