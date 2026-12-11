# A4 codec-1 复用为正式 codec-1 的实现解释决定 v1

日期：2026-11-03（Asia/Shanghai）
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 用户原文

Claude 问：A4 训出的 codec-1 能否当正式实验的 codec-1。用户回复：

> 这件事情我也不确定，ARIS是怎么讲的？如果ARIS没讲的话，我建议你去看一下这个A4里面训练codec-1的逻辑和数据结果，然后你客观分析一下是否能当作正式实验的codec-1.

Claude 给出分析后，用户回复：

> 可以，如果满足能复用的条件，那就复用。

## 依据

- ARIS（`experiment-bridge`）没有关于校准或试跑产物能否复用的规定。
- 预注册 `execution_plan.A4_calibration_pilot` 写的是 “codec-1 training plus one raw and one output_only run … calibration only, counted in budget, not part of the confirmatory grid”。这句话没有说清 codec-1 是否也只能用于校准；正式网格指 q×head×seed×codec×lr 的训练 run，codec-1 是这些 run 的输入。
- 预注册 `codec_training_and_selection_provenance` 登记了 codec-1 的规格：在 D0 上训练，用 V0 的重建 ADE（单位米，按记录加权）选最佳 epoch；架构是现有 `_TrajectoryVAE`，loss 和优化器都固定，Adam lr 1e-3、batch 128，最多 400 epochs，seed=1；归一化统计量只在 D0 上估计。
- 复用不会泄漏信息：codec 的选模规则事先固定，不看 raw/output_only 的结果，也不接触 B。而且 U 本来就是在这个 codec-1 上校准的，复用反而保证 U 和 decoder 一致。用同样规格、同一个 seed 重训，不会带来新的独立信息；稳健性复制由 codec-2（seed=2）承担，codec-2 的设计不变。

## 决定

以下五个条件**全部满足**时，A4 里训练的 codec-1 就作为正式实验的 codec-1，不再另外训练：

1. A4 的 codec 训练完全按照登记的 codec-1 规格执行，包括 epoch 上限 400、最佳 epoch 按 V0 重建 ADE 选择、seed=1、所有归一化统计量只用 D0。不得为了节省时间少跑 epoch，也不得改用其他选模指标。
2. A4 使用的训练代码 SHA，以及 D0/V0 inputs/targets manifest 的 SHA，与正式实验使用的完全一致；D0/V0 都是全部提取完成后的最终版本。
3. 完整登记来源账本：checkpoint 哈希、所选 epoch、V0 重建 ADE 曲线、代码和数据的 SHA、资源和起止时间。
4. A4 的 raw 和 output_only 两个 run 只用于校准，**不进入**正式网格。这一点不变。
5. A4 启动之前，本决定已通过 fresh Codex 的跨模型决定文本审查，并登记到 tracker 和 `AMENDMENT_REQUEST.md`。

任何一条不满足，就按原路线在正式实验前另外训练 codec-1。

本文不修改合同、预注册、codec-2 的设计、网格或任何统计方法，也不授权 A4 或任何服务器动作。

## 记录

提出者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic；会话不是 fresh；决定由用户作出。
