# 公开模型平台调研 v1（2026-11-14，台北时间）

用途：在写任何修订之前，先确认有没有合适的公开模型，可以在其上复现本研究的接口对比（用户 2026-11-14 的要求："不能修订之后再去找公开模型"）。本文件只是调研，不是修订，也不授权任何下载或运行。

## 1. 现状：SkillFormer 的骨干从哪里来
- 本地审计留存的源码 `audit/source-text/current-wayformer-wayformer.py` 显示，SkillFormer 的场景骨干是自写的 Wayformer 复现：
  - EarlyFusion 编码器，把历史、交互、道路折线融合成 memory；
  - Perceiver 式 decoder；
  - 外挂一个冻结的轨迹 VAE；
  - 用自己的 nuPlan 数据管线（`Wayformer-Nuplan-dataset`）。
- 它不是取自某个公开框架。
- 所以，只在它上面得出的结论，外部效度最弱：只有一个骨干，而且是自写的。

## 2. 平台须满足的条件（由合同推出）
1. **代码公开**：许可证允许研究使用；如用到权重，权重的许可证另查。
2. **支持 nuPlan**：四个数据角色（D0/V0/A/B）都按 nuPlan 父日志划分，换骨干不能换数据集，只能把同一批记录喂进新骨干。
3. **场景编码器与输出头可分离**：要能挂上合同的三个 head：raw `[30,2]`、`D(h)`（冻结 decoder）、joint。
4. **能做三种观测条件**：去掉其他参与者、再去掉地图。模型要能用 mask 处理缺失的模态，而且训练和测试一致。
5. **输出与评估口径一致**：自车单条轨迹，3 秒 30 步，米单位，自车局部坐标。
6. **算力可行**：单卡 RTX 5090、与他人共享的条件下能跑完。

有利的一点：冻结的轨迹 codec（VAE）只在 D0 的未来轨迹上拟合，与骨干无关，可以原样复用。所以换骨干不需要重做 codec，三个 head 的定义也不变。

## 3. 候选
| 候选 | nuPlan 支持 | 架构与本研究的差异 | 可分离性 / 改造量 | 主要顾虑 |
|---|---|---|---|---|
| **PlanTF**（Cheng 等，arXiv 2309.10443，github.com/jchengai/planTF） | 原生：基于 nuPlan devkit，有缓存、训练、评估脚本，Test14/Val14 基准 | 自车规划用的纯学习 transformer：agent、地图、自车分别编码，拼接后过 transformer encoder，输出自车 8 秒轨迹。结构与 Wayformer 的 early-fusion + latent query 明显不同 | 输出头简单，换成三个 head 改造量小；需改为 3 秒 30 步 | 许可证未核实；它是规划基准，自车当前状态的处理方式（state dropout）要核对是否影响 q 条件 |
| **UniTraj** 中的 **AutoBot** 或 **MTR**（EPFL，ECCV 2024，github.com/vita-epfl/UniTraj） | README 写明支持 nuPlan，需先经 ScenarioNet 转换 | AutoBot 约 1.5M 参数，MTR 约 60.1M（MTR 是 WOMD 2022 冠军，很多领先方法以它为骨干）。两者都与 Wayformer 不同 | 统一框架，同一管线可跑多个模型；多模态输出要改成单条 | 数据要经 ScenarioNet 转换，须保证记录 ID、时间锚点、父日志角色与我们完全对应；许可证未核实；UniTraj 里的 Wayformer 也是复现，与我们的骨干太像，不宜选它 |
| future-motion（KIT，Wayformer / RedMotion，github.com/KIT-MRT/future-motion） | 主要面向 Waymo / AV2；2025 年的论文（arXiv 2512.03756）用了 nuPlan | 又是 Wayformer 一系，多样性不足 | 中等 | 许可证未核实；nuPlan 管线成熟度不明 |
| SMART（NeurIPS 2024，Apache 2.0） | 有 nuPlan 闭环规划结果 | 离散 token 的生成式模型 | 不适合：它是逐 token 生成，不是回归头，挂不上三个 head 的对比 | — |
| QCNet 等 | 主要面向 AV2 / WOMD，非 nuPlan 原生 | 差异大 | 管线改造大 | 不建议作首选 |

## 4. 初步判断
- **首选 PlanTF：** nuPlan 原生，与我们的数据和记录最容易对齐；架构与 Wayformer 差别大，能体现骨干多样性；输出头简单，挂三个 head 的改造量小。
- **备选 UniTraj 的 AutoBot（轻量）或 MTR（重量级、代表性强）：** 架构差异更大、更有代表性；代价是 ScenarioNet 转换，以及要证明记录和角色一一对应。
- **不建议：** 再选一个 Wayformer 系（太像现有骨干），或 SMART（结构上做不了这个对比）。

## 5. 修订之前还须确认的事（建议顺序）
1. **核实许可证：** 查 PlanTF、UniTraj、ScenarioNet 的 LICENSE 文件；本次搜索没有拿到原文。
2. **只读可行性检查：** 把候选仓库取到本地，只读阅读接口：编码器输出、输入特征、mask 处理、如何喂入我们的记录清单。取仓库属于下载，须先经用户批准。
3. **成本估算：** 换一个骨干，大致要按正式网格再跑一遍（3 个 q × 三个 head × 多个种子 × 学习率网格），还要先做该骨干自己的稳定性检查。用 241 上已测的吞吐估时长，给出最小可行方案和完整方案两档。
4. **以上都可行时，才写修订请求：** 明确算确证性还是稳健性证据，并写明登记截止点必须在正式网格读取 B 之前。

## 6. 与当前主线的关系
- 本调研不影响主线：校准批次照常运行，第 2b 包照常推进。
- 唯一的时间约束：若要作为确证性证据，修订必须在读取 B 之前登记。
- **joint 身份修订与本调研无关：** 它只涉及当前骨干里 joint head 用不用 QK-RMS，无论是否加公开模型都需要定，而且要在批次 E 计划批准前定。

## 来源
- [UniTraj 论文（arXiv 2403.15098）](https://arxiv.org/pdf/2403.15098)，[UniTraj 代码](https://github.com/vita-epfl/UniTraj)
- [PlanTF 论文（arXiv 2309.10443）](https://arxiv.org/pdf/2309.10443)，[PlanTF 代码](https://github.com/jchengai/planTF)，[项目页](https://jchengai.github.io/planTF)
- [SMART 代码](https://github.com/LLLiuTC/SMART)
- [future-motion 代码](https://github.com/KIT-MRT/future-motion)，[arXiv 2512.03756](https://arxiv.org/pdf/2512.03756v1)
- [闭环评估与 UniTraj 结合的研究（arXiv 2509.22754）](https://arxiv.org/html/2509.22754v1)
