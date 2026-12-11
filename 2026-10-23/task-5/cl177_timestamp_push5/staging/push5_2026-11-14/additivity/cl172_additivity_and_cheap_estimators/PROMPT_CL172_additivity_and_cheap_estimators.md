# CL172：窗内可加性（B7）与廉价估计器（B8：E-rand、E-add），种子 2 与种子 3

执行方：做过 CL169 的 Claude Code 会话。审查方派发，2026-11-14。

性质：已登记的探索性分析。定义全部来自冻结的登记修订稿 `T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md`（SHA `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`）的 B7、B8 两节与乙部通用规定，以及 B7 引用的 `T5\cl124_ba_repo_additivity\ADDITIVITY_SPEC_DRAFT.md`（SHA 以 `7075d23c` 开头，先核对）第 1–5 节。两处冲突时以冻结稿为准（B7 开头已写明覆盖哪些条款）。本文不重述定义，也不改任何定义。

## 目标

对种子 2（20261007）与种子 3（20261008）各自、分开地给出：
1. B7：每个 L_w ≥ 2 的窗口的两因素可加拟合（全表），R²_w 的分布，"R²_w > 0.9 的窗口份额"，F 表的可加分解与自由度校正的交互占比，按 B5 的 L_w 切点分层。
2. B8：E-rand 与 E-add 两个估计器的指标 (1)–(7)，预算网格与验证规则照 B7 第 3 项和 B8。E-add 的两种设计（十字、随机连通的两个 m）都做。E-prox、E-sel、E-grad 不做。
3. 模型只有 `autobot`；Wayformer 不在本任务内。

## 输入

- 逐动作的三个指标：CL169 留在 241 的 `store_s2.npz` 与 `store_s3.npz`。先按 `T5\cl169_seed3_posthoc_replication\SHA256SUMS_CL169.txt` 或 REPORT_CL169 里记录的 SHA 核对。
- 窗口表：`T5\cl152_seed2_oracle_descriptives\results\out\window_quantities.csv`、`T5\cl167_seed3_scoring_and_descriptives\results\out\window_quantities.csv`。
- **不读真值。** 本任务所需的量都在上面两类文件里。如果发现确实缺某个量，停下报告，不要自行重读真值。

## 顺序（不能调换）

1. 先写抽样器（B7 第 2、3 项：子流种子、编号、十字设计、随机连通设计、E-rand 的子流），在合成表上测试：同一输入两次运行抽到相同格子；抽中的格子使行列连通；m 封顶；网格去重。测试通过后记录抽样器文件的 SHA，写进 `SAMPLER_BINDING.md`。**在这一步完成之前不打开任何 store 文件。**
2. 再写拟合与指标代码，在合成表上测试：纯可加的表 R² = 1、交互占比 = 0；植入已知交互的表得到手算值；E-rand 的期望命中率与 1,000 次抽样的频率在抽样误差内一致。
3. 在种子 2 上运行，然后在种子 3 上运行。代码与抽样器两颗种子完全相同。

## 对账（每颗种子）

- 每个窗口全表的最大值、最小值与该种子窗口表里的 H_top1、W_top1 一致（容差 1e-9 mm）；概率加权 ADE 与 minADE@6 下同样对 H_pw、H_min。
- L_w ≥ 2 的窗口数、H_w > 0 的窗口数、H_w = 0 的窗口数各自报出，三级聚合用的 recording 数与车辆日数报出。
- 两次完整运行的结果文件逐字节相同。

## 约束

- 只用 CPU；不占 GPU。在 241 上运行时照常遵守服务器规则（不动他人进程、不用 sudo、不删已有文件、不往 /home 复制大数据）。
- 只报点值（B7、B8 已写明不配区间）。
- 遇到定义上的歧义：两种读法都算、都报告，标明哪种是你判断更贴近原文的，继续执行，不要停。
- 报告只给定义的出处、数字和核对结果。不写解释，不比较两颗种子，不评价可加性"好不好"。
- 不做本文与 B7、B8 没有列出的分析。

## 停止条件

- 登记稿或可加性草案的 SHA 对不上；store 文件的 SHA 对不上。
- 抽样器测试不过。
- 对账不过。
- 需要读真值才能继续。

## 交付

`T5\cl172_additivity_and_cheap_estimators\REPORT_CL172.md`（种子 2 的表在前，种子 3 的表在后，表的结构相同）、`SAMPLER_BINDING.md`、代码、逐窗口的结果 CSV、`SHA256SUMS_CL172.txt`。回复里给出报告的 SHA、对账结果、遇到的歧义清单。
