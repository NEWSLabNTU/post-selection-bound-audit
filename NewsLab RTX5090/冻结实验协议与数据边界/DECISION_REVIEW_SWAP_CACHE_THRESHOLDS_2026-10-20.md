# 动作空间、缓存生命周期与实用门槛审阅备忘录

日期：2026-10-20（Asia/Shanghai）  
状态：`REVIEW_MEMO_NOT_FROZEN`；本文件不授权解压、转换、训练或访问 confirmation。

## 1. 全 `K(N-K)` swap 的计算影响

### 1.1 定义与影响范围

对某个评估窗口：

- `K` 是模型实际接收的非目标 agent 数；
- `N` 是原生截断前符合历史有效性规则的非目标候选总数；
- 截断外候选数是 `L=N-K`；
- 枚举所有“一进一出”动作时，动作数为 `K×L=K(N-K)`。

这项改动不增加 Wayformer/AutoBot 本体的训练步数或训练时长。它增加的是冻结 checkpoint 之后的 oracle 标签生成、开发审计和一次性 confirmation 审计时间；若用这些标签训练选择器，还会增加标签数据的生成量。

相对原草案 `boundary-8`，每个窗口的动作数放大倍数为：

`L / min(8,L)`。

因此只有 7a 得到真实 `L` 分布后，才能给出正式总时长。不得用单个平均 `N` 替代逐窗求和；正式动作总数必须计算为 `Σ_w K×max(N_w-K,0)`。

### 1.2 当前可给出的条件估算

窗口数按登记的理论上限计算：development full 至多 `146×20=2,920`，confirmation 至多 `243×20=4,860`。实际值只会在 7a 后确定。

吞吐参考来自 mini 冒烟实测，但不是 swap 专用 benchmark：

- Wayformer：961 个 val 样本 / 3.5 s，约 274.6 样本/s，batch 128，热缓存；
- AutoBot：5,052 个 val 样本 / 10.3 s，约 490.5 样本/s，batch 256。

下表把一次 swap 前向近似为一个普通评估样本，故“GPU 乐观值”不含动作构造、写结果、冷盘 I/O 和批次填充损失。`2–4×` 区间是工程预留，不是实测置信区间。

| 模型 | 假设平均 `L=N-K` | dev 动作数 | confirmation 动作数 | GPU 乐观总时长 | 工程预留 `2–4×` |
|---|---:|---:|---:|---:|---:|
| Wayformer (`K=31`) | 8 | 724,160 | 1,205,280 | 1.95 h | 3.90–7.81 h |
| Wayformer | 16 | 1,448,320 | 2,410,560 | 3.90 h | 7.81–15.61 h |
| Wayformer | 32 | 2,896,640 | 4,821,120 | 7.81 h | 15.61–31.23 h |
| Wayformer | 64 | 5,793,280 | 9,642,240 | 15.61 h | 31.23–62.46 h |
| AutoBot (`K=14`) | 8 | 327,040 | 544,320 | 0.49 h | 0.99–1.97 h |
| AutoBot | 16 | 654,080 | 1,088,640 | 0.99 h | 1.97–3.95 h |
| AutoBot | 32 | 1,308,160 | 2,177,280 | 1.97 h | 3.95–7.90 h |
| AutoBot | 64 | 2,616,320 | 4,354,560 | 3.95 h | 7.90–15.79 h |

正式冻结建议：采用全 `K(N-K)` 定义，但在 7a 增加一个不看模型结果的测速门：每个模型按固定哈希抽取至少 100 个 development 窗口，覆盖 `L` 的分位层；对同一批窗口分别测动作构造、GPU 前向和结果写出吞吐。随后用真实 `Σ K(N-K)` 机械计算 dev/confirmation ETA。不得因为预计耗时长而只保留有利的 outside 深度；若资源不可接受，应另立“预算约束动作空间”，不能继续称全局 oracle。

为避免磁盘随动作数爆炸，动作枚举应流式进行。长期保存每个动作的标量收益、动作身份、必要的紧凑 response 标签和哈希；完整多模态轨迹/logits只保存 S0、oracle 动作、各预登记策略动作及固定哈希审计样本。若选择器确实需要所有动作的完整 response 张量，必须先在 pilot 中单独预算，不能默认全部落盘。

## 2. ScenarioNet 与模型缓存

### 2.1 共享 ScenarioNet 数据有多大

目前没有 full-v2 的实际转换体量；草案的 0.75 TB 是硬预算，不是已测结果。

mini 实测：

- 64 个 DB 共 14,351,183,872 B；
- ScenarioNet 三个 split 共 14,242,108,222 B；
- 比率为 0.9923995。

若把该比率仅作粗略外推：

- v2 train+development 解压 DB 为 784,557,981,696 B；对应 ScenarioNet 约 778,594,977,349 B，即 0.779 TB（0.708 TiB）；
- confirmation 选中 DB 为 414,119,731,200 B；以后转换约 0.411 TB；
- 两者长期都保留时约 1.19 TB。

这不是承诺值：城市、场景筛选和 recording 构成会改变倍率，必须由 conversion pilot 实测。

重要修正：增加 UniTraj 的训练锚点步长通常只缩小模型 H5 缓存，不会缩小 ScenarioNet 转换层。原草案“ScenarioNet 超 0.75 TB 时用加大训练步长解决”的逻辑不成立，除非明确修改并冻结 ScenarioNet 的场景生成规则。建议把 ScenarioNet 与模型缓存设为两个独立预算门。

### 2.2 清理模型训练缓存后是否还能继续实验

后续仍需要缓存，但应拆分用途：

- 训练缓存：用于继续训练或重训；checkpoint 冻结且不再训练后，可以在用户逐路径批准后删除；
- development/confirmation 评估缓存：机制审计、选择器 OOF、7b 和 confirmation 仍需要，不能随训练缓存一起清理；
- ScenarioNet 转换层：模型无关、重建 H5 的上游，建议长期保留；
- checkpoint、optimizer/scheduler 恢复状态、split/anchor/target manifests、配置、代码 commit、环境 lock、缓存构建日志和哈希：必须长期保留。

模型 H5 缓存可从保留的 ScenarioNet 层机械重建，但“可重建”不等于零成本。mini 同条件外推约为：Wayformer 24.5 h、AutoBot 21.0 h；机械硬盘全量运行可能更慢，正式值由 pilot 给出。安全规划应按每个模型约 1–3 天的重建窗口，而不是假设即时恢复。

mini 中训练缓存约占 train+val 模型缓存的 86%。因此推荐生命周期是：构建某模型 train+dev 缓存 → 训练并冻结 checkpoint → 完成该模型 development 研究 → 保留 dev/必要审计缓存与所有 manifests → 用户确认后删除该模型 train H5 → 再构建下一模型。删除前必须列出精确路径、`du -sb`、重建命令、上游哈希和预计重建时间；不得自动删除。

## 3. 10% 兑现率与 Spearman 0.20 的先例核查

### 3.1 直接相邻工作

`Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features` 定义了 Oracle Realization Rate：

`ORR=(L_baseline-L_gate)/(L_baseline-L_oracle)`。

该文报告 1.7%、18.5% 和 57.8% 等观测值，并把 1.7% 描述为几乎无效、18.5% 描述为保留了相当一部分 ranking 性能、57.8% 作为最终结果；但没有预先提出 10% 为跨任务通用的实用合格线。它选择器对象是“专家模型”，不是固定 K agent swap，数值也不能直接移植。

`Selective Social-Interaction` 使用 0.5 的 importance-score 阈值调节保留邻居与 FLOPs；这属于分类/选择器运行阈值，不是 oracle 兑现率的实用效应门槛。

在本次定向核查的相邻轨迹预测工作中，没有找到把 `ORR≥10%` 或 `Spearman≥0.20` 规定为通用实际意义标准的先例。

### 3.2 方法学约束

Lakens、Scheel 与 Isager 的 SESOI 教程指出：最小有意义效应应优先来自可量化理论、应用上的成本—收益或可感知/可行动差异；直接借用“small/medium/large”经验档位是最弱的依据。资源约束可以用于灵敏度/检验力规划，但不能自动变成实际意义。

因此：

1. 保留此前 Q2 已预登记的 `1% S0 Top-1 ADE` 实用门槛，明确它是历史连续性选择，而非行业标准。
2. 不把 10% ORR 冻结成独立合格线。用同一 1% ADE 门槛机械派生每个模型所需兑现率：`R_required=(0.01×J_S0)/H`，其中 `J_S0` 和 `H` 均按同一 vehicle-day 层级聚合。若 `H<0.01×J_S0`，即使 100% 兑现也达不到既定实用收益，应直接判定 oracle ceiling 在该模型上不足以支持实用主张。ORR 本身连续报告点估计和区间。
3. 不把 Spearman 0.20 写成轨迹预测领域标准。相关性主检验仍检验是否偏离 0，并报告 Holm 校正和区间；实际价值由策略是否兑现至少 1% ADE 以及成本核算共同决定。`ρ=0.20` 可保留为透明的通用“弱相关”敏感性参考，不能作为贡献成立/失败的唯一门槛。

## 4. 建议对草案作出的修改（待用户决定）

1. `A_B8` 改为全 `A_all={(o,i): o∈S0, i∉S0}`，逐窗动作数 `K(N-K)`；oracle 明确称 exact full-outside swap oracle。
2. 增加 7a 动作吞吐 pilot、逐窗动作数和 ETA 登记；该 pilot 只看规模和耗时，不看收益。
3. 将 ScenarioNet 与模型缓存预算解耦；把 train H5、dev H5、confirmation H5 分开记账和清理。
4. 保留 1% ADE；删除 10% ORR 的独立硬门槛，改为从 1% ADE 派生 `R_required`。
5. 删除 Spearman 0.20 的硬通过线；保留连续估计、区间和 0.20 敏感性参考。

## 5. 证据来源

访问时间均为 2026-10-20（Asia/Shanghai）。

| 来源 | 类型 | URL/本地路径 | 支撑内容 |
|---|---|---|---|
| Dynamic Model Selection for Trajectory Prediction via Pairwise Ranking and Meta-Features | arXiv 论文 | https://arxiv.org/html/2511.00126 | ORR 定义与 1.7%/18.5%/57.8% 观测；未给 10% 通用门槛 |
| Selective Social-Interaction via Individual Importance for Fast Human Trajectory Prediction | arXiv/MIRU 2025 论文 | https://arxiv.org/html/2506.18291 | 0.5 是 importance score 的部署阈值，不是 ORR 实用幅度 |
| Equivalence Testing for Psychological Research: A Tutorial | 方法学论文 | https://doi.org/10.1177/2515245918770963 | SESOI 应由理论或成本—收益支撑；通用效应档位是较弱依据 |
| S2B mini pipeline 报告 | 本地实测报告 | `D:\RTX5090\S2B_logs\S2B_MINI_PIPELINE_2026-10-17.md` | mini 转换体量、缓存体量、预处理耗时、Wayformer/AutoBot eval 吞吐 |
| split registration v2 报告 | 本地登记 | `D:\Codex\NewsLab RTX5090\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md` | v2 解压 DB 字节数和集合边界 |

