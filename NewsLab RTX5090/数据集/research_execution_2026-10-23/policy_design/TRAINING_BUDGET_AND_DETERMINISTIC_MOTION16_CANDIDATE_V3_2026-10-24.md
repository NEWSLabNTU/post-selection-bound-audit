# 训练遍历预算与确定性 motion16 候选 V3

**DRAFT_NOT_APPROVED / NOT_EXECUTED / 2026-10-24（V3：只更正第 3 节一处选择边界表述）**  
本稿保留V1、V2和旧 donor HOLD，不训练、不安装、不占GPU，也不修改冻结协议。

## 1. 预算点必须是完整训练，而非未衰减的中途checkpoint

预算以累计 sample exposures、effective traversals、optimizer steps 和 GPU active hours共同记录；相关窗口、同场景多target与重复遍历不算独立样本。预先登记有限严格倍增网格 `B_j=B_min·2^j`，具体 `B_min`、档数和 `B_max` 仍待基于真实端到端pilot批准，不能看验证曲线后增点。

默认方案是**每个预算点独立训练**：同一冻结初始化规则、数据顺序规则和优化器族，但每个 `B_j` 都有按自身总预算定义的完整warmup/主体/衰减日程，并在该预算的终点得到候选模型。不能用为 `B_max` 设计、尚未衰减的中途checkpoint证明小预算模型表现。若网格严格倍增且最大档恰为 `B_max`，独立训练的训练exposure总和严格小于 `2·B_max`；该结论不包含验证、失败重试、I/O、checkpoint、不同seed或其它超参试验。

备选是从共同主线在每个预算点分叉，再跑一段预登记的衰减尾段。它改变各档实际exposure与优化轨迹，必须单独计费和定义；不默认更省，也不宣称与独立完整训练等价。本轮推荐独立训练，因其预算语义最清楚。

## 2. 预算选择只用train内部验证

`development_v2_*` 不用于预测器预算或checkpoint选择。先在 `train_pool_v2` 内按 vehicle-day 固定 fit/validation 分组；分组要同时报告城市分布、vehicle token与日期共享结构，必要时按连通组件约束，不能任意切出几个vehicle-days后称为独立。若依赖结构使所需分层不可兼得，预先记录优先级并把区间解释降级，而不是看结果后换折。

每个独立预算run只在train-fit更新；同一train-validation manifest评估所有终点。主指标和聚合层级在看损失前登记，取有限网格中的最优终点，完全并列时取较小预算。所有档位、seed、损失、动作/人口、资源、失败和hash全保留；不根据曲线临时追加预算。train内部验证已经参与选择，不能把其最优值写成无偏泛化结果。

冻结 `B*` 后，默认最终refit为：用全 `train_pool_v2`、从头初始化、按相同seed规则训练恰好 `B*` effective traversals；学习率日程按遍历比例缩放，终点checkpoint按规则直接采用，不再查看dev挑checkpoint。`B*` 在refit中定义为相对**全train合格人口**的遍历数，因此总exposure与optimizer steps会随全train人口重算。dev只执行预先登记的质量/失败审计，不反馈预算、scheduler或checkpoint选择。

这一内部保留→全train refit、独立预算日程和终点checkpoint规则在v1.2中尚未精确定义；虽未跨越train数据边界，但实质改变训练/步长/样本口径，必须以最小协议修订登记split身份、人口分母、scheduler比例、seed及refit规则后才能执行。

## 3. 默认不用学习型donor：先做确定性CV motion16

旧学习型 donor 继续 **HOLD**，本轮默认不重训。首选候选为历史-only常速度（CV）外推；常加速度（CA）仅作后续敏感性候选。确定性外推只是历史信息的固定表达，不增加新信息，也不能自动称为旧 `future16` 的等价替代。

先核验旧 `legacy_core.future_features` 生产器能否在不依赖学习型donor隐状态、未来mask或标签的情况下，把一条确定性预测轨迹转换为原16维描述。若实现和精确schema可回取并通过手算/边界测试，才可保留名称 `future16`；否则新输出必须命名为 `cv_motion16`，并另行登记16个分量、顺序、单位、时间点、归一化和缺失编码，不能为了凑16维捏造等价字段。

CV必须明确：只读截止anchor的历史有效点；使用哪两个有效时刻、真实时间差、坐标系和单位；不足两点、时间差异常、mask断裂与静止如何编码；固定外推时域与采样点。CA至少需足够的历史差分，且必须预先定义噪声平滑/截断、异常时间间隔、加速度上限和mask规则；在这些规则未审阅前不作为默认。

两者都要测实际CPU/向量化或缓存生成成本、缓存体积、DataLoader影响和端到端前向时延；不能写成“几乎为零”。比较120D history-only与120D+`cv_motion16`时，二者属于selector/策略选择，只能在development上按同一预登记的vehicle-day grouped OOF程序和有限候选程序比较（V1.2:237）；train内部验证只用于预测器预算与checkpoint选择。学习型donor只在资源有余且完整训练身份、train-OOF特征、成本和时延都可登记时再提案，不是当前关键路径。

## 4. 最小待决项

1. 批准倍增预算网格数值、每档独立scheduler形状、主train-validation指标及seed数；
2. 批准train内部vehicle-day分组算法和vehicle/date依赖处理；
3. 批准全train refit的遍历分母、终点checkpoint与最小协议修订文本；
4. 回取并审计旧16维producer；若不可复用，批准新名称 `cv_motion16` 及完整schema；
5. 批准CV的历史差分/mask/时间单位规则和真实时延测量方案。CA与学习型donor均后置。

现有约914.65MB、1,024固定读取样本的小H5只说明集中布局CPU基线；正式预算仍需真实sampler、H2D、前后向、优化器、验证与checkpoint的端到端测量。任何GPU运行、正式训练或冻结均需另行批准。

## 证据定位

- `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md:22–39,143–152,263–267,291–293`：train/development边界、checkpoint门与A/B线开发用途。
- Q2 `upstream/PROTOCOL.md` SHA256 `c200b3bf650159914d5ef19a94c2982ab3986382793ee8fc0608f33c392441a8`；`data.py` SHA256 `ac7fe27e597653badbbb518ac6fc88757c44d29a04c878f9299d76dc220213fb`；`features.py` SHA256 `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988`。
- V1、V2候选与旧donor HOLD均保留在本机交付目录，不被本稿覆盖；V2 SHA256 `59991816233a003e506136a3e7b234bfd907b5292f12bb4c891fd31b073307c1`。
