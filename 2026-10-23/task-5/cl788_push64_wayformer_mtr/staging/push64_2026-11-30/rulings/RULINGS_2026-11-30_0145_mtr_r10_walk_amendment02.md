# 裁定记录：MTR 设计页 r10 两处改动、Wayformer 账本只读走查、修订 02 接手（负责人 01:45）

Tier 1 - 写错的代价是修订 02 或设计页按不对的裁定起草，多一轮复审；恢复途径是签字前的 GPT 一侧复审与负责人对确切字节的签字。
Action: none
写于 2026-11-30 01:55，CL779 审查会话。

## 1 裁定的内容（逐句对应负责人原话）

1. “MTR 设计页 r10 基本同意，派发先不发。改两处再出新文件和新派发：(1) 第 10.1 节 “the MTR binding of section 2” 和第 10 节开头“section 指修订 03 各节”的说明冲突，改成指本页第 10.2 节；(2) 第 11 节第 2 条补引 Wayformer WOMD 模块草稿第 12 行（21 历史＋60 未来）。” → 设计页文件 _r4 [C01]；原派发作废，新派发见第 3 节。
2. “概率加权 ADE 用 64 路、BatchNorm 照现在的披露，都同意。” → 设计页第 10 节第 3.5 条与第 11 节第 1 条不改。
3. “Wayformer 账本的只读走查照你说的发给 CL471 训练执行方（最近交付 `REPORT_CL665_142_READONLY_STOP_20261127.md` 的会话），写好给我。” → 派发 [C02]。
4. “修订 02（`cl693`，草稿 r3）没有人跟，现在由你接：先读我 11-28 10:51 和 11:39 两次裁定，把第四个组成部分写进去，赶在 Wayformer 开发集打分之前登记。” → 修订 02 草稿 r4 [C03]。

## 2 审查方补充（待确认）

1. 设计页又出了 _r5 [C04]：在 8.9 节补列第 9 项——8.6 节还没有补第二轮两项终点与噪声对照的结果区间，这是负责人 11-28 11:39 第 4 条 [C06]，r9、r10 都漏列了，_r4 也漏了。签这一页定的是第 10、11 节与 8.9 节第 1 项所列各点；8.6 节在 MTR 第一个标签之前补齐并另签。
2. 修订 02：草稿 r3（11:18）[C05] 早于 11:39 的裁定，所以不仅第四个成分不在里面，负责人同意的三个成分也不在里面。r4 新加第 4 节，四个成分都写进去：
   - 第 1 项事后收益空间与第 2 项策略兑现收益，各给固定句；
   - 第 3 项留出集与第 4 项机制原样引用已登记的读法。投影–符号已由修订 01 第 2 节为 Wayformer 登记（S4 开发集、S3 留出集）[C07]，不用补；可加性在计划 v1.0 第 63 行（读法在第 382 行）[C09]。
   - 第 2 项不含 S0，因为它的兑现收益按定义为 0。U 的名义带与“半宽是 Δ 的几倍”是新登记的描述量。
   - 11:39 第 3 条（植入信号对照）由那条线自己的补充登记管，不在修订 02 里。
3. 10:51 的四句在 r3 里都已落实（第 1 至 3 节，第 6 节的时间安排），r4 没有改动那些文字。

```claims
C01 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r4.md | ce858449d7c90c7fb3f5fba40e5e6c8fa401924228608968b8dc47e2e78fd7c6
C02 | sha | T5\cl784_wayformer_ledger_walk\DISPATCH_CL784_WAYFORMER_LEDGER_READONLY_WALK_r2.md | 968bd994bd83f4690783ed7b8625d0dc9c9ba5898daafe7539da4798c026490f
C03 | sha | T5\cl785_wayformer_amendment_02_r4\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r4.md | dc9584a69945771a19c6096ccef4efe7edef28ae7516f084402293529b0764cd
C04 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r5.md | 0151912ba4abf4c6dec4c3750d6a3206b849e9352852428520133a01af480125
C05 | sha | T5\cl693_wayformer_amendment_02_draft\AMENDMENT_02_WAYFORMER_NUPLAN_v1_0_DRAFT_r3.md | e45ab812dbf2e40458c657afeb77360fb85a91047d3e630c29604de46cb880a7
C06 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 12 | contains "MTR 及后续模型含第二轮与噪声对照"
C07 | line | T5\wayformer_plan_amendment_01\AMENDMENT_01_WAYFORMER_NUPLAN_v1_0.md | 13 | contains "S3 and S4 projection-sign analysis"
C08 | ruling | T5\cl699_rulings_1139_strengthening\RULINGS_2026-11-28_1139_strengthening.md | 9 | contains "加第四个成分：机制"
C09 | line | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 63 | contains "B7 全表可加性"
```
