# FINAL_PROPOSAL — SkillFormer frozen-decoder observation boundary

本文件是 ARIS 的方法入口。规范来源为 [冻结实验合同](../idea-stage/docs/research_contract.md)，科学原文为 [ResearchStudio 提案](../../researchstudio_2026_10_24_v0_1/generated/RESEARCH_PROPOSAL.zh.md)。尚未得到实验结果。

研究问题：相同冻结 8D trajectory codec、相同未来记录总体下，从完整输入减少为 ego+map、再减少为 ego-only，output-only frozen-D 对 raw waypoint 的开环单轨迹 ADE 优势是否反转。

方法由两层证据组成：第一层，在只由 D0 输入形成的嵌套 cell 中，以 A 拟合 a/b/p/s/u/v 六种固定动作，在 B 评分；第二层，三种 q 各训练 joint、output-only frozen-D、raw 三种 head，并将同一个 raw 预测投影回固定 D 作配对验证。两主比较 head 使用完全一致的 SmoothL1 和 V0 记录加权 ADE 选择。

G 是平方均值投影的最好已达不匹配，V 是校准未来分散，R 是单轨迹重建误差。G 的选择性关系须超出 V/R，且经 sham、ADE 同目标 u/v、solver 强化及 native 验证复核。有限反演不是全局 decoder 距离证书。

研究核心已经选定。不要重新进入 idea-discovery，不要把旧项目的邻居价值/Top-5%/selector 工作合并成这个问题。已有 trajectory loss、Jacobian 正则和 raw 对照思路不是新算法贡献。

当前执行入口应为 experiment-bridge，使用本地工程快照与本包实验计划；`BASE_REPO` 不设置远程 URL，防止重新 clone 后遗漏本地变更。具体数值超参须在 B 前登记。

