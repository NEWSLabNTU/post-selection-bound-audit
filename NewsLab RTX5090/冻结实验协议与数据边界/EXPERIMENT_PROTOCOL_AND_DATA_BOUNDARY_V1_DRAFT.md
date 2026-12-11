# 正式实验协议与数据边界 v1（审阅草案）

日期：2026-10-20（Asia/Shanghai）  
状态：`DRAFT_FOR_USER_REVIEW`；尚未最终冻结，尚未授权解压、转换、训练或访问确认集。

## 0. 目的与研究问题

本协议把后续正式研究限定为：在固定 agent 输入预算下，审计事后 oracle swap headroom 能否被无未来真值的可执行策略兑现、兑现机制是什么、代价是多少。

三个预先问题：

1. 强预测模型上是否仍存在稳定的 fixed-K boundary-swap oracle headroom？
2. oracle headroom 能否预测并转化为可执行策略的真实收益？
3. 收益主要来自分数变化导致的 Top-1 原始槽位切换，还是同一原始槽位轨迹几何变化？

响应感知（signed-response）选择器是待证伪的候选方法，不预设其有效，也不把广义 agent importance、interaction selection 或 counterfactual response 宣称为原创。

## 1. 不可变数据边界

唯一数据边界为 `split_registration_v2`，禁止复用 v1 名单或临时增删 recording。

| 集合 | vehicle-day | recording | 用途 |
|---|---:|---:|---|
| `train_pool_v2` | 139 | 564 | 模型训练；包含这些日期下登记的全部 recording |
| `development_v2_full` | 40 | 146 | 调参、流程、开发侧按日分组交叉拟合 |
| `development_v2_matched` | 40 | 40 | 从 full 的 OOF 结果取每天预选的一个 recording，估方差/MDE/检验力 |
| `confirmation` | 243 | 243 | 7b 完成后的一次性确认研究 |
| `sealed20` | 20 | 20 | 本研究继续封存，不访问内容、不评估 |

强制断言：

1. 四个逻辑 vehicle-day 集合 `train/development/confirmation/sealed` 两两不交。
2. `development_v2_matched ⊂ development_v2_full`，每天恰好一个 recording。
3. confirmation 的 243 个 recording 必须与 v2 CSV 逐项相同。
4. 选择性解压白名单只能是 `train_pool_v2 ∪ development_v2_full` 的既有 6,887 个 DB 成员；7b 前 confirmation 不得解压、打开、转换或枚举内部时间戳。
5. `sealed20` 及其同日 blocked recordings 在全流程保持关闭。
6. 任何确认结果被读取后，禁止改变数据边界、窗口规则、主指标、主要比较或多重比较规则；若此前确需改边界，必须另立 v2 协议并使既有模型和 7b 失效。

## 2. 锚点、目标与缓存生成规则

### 2.1 共同时间定义

- 观察历史、预测未来长度和采样频率使用冻结 UniTraj/ScenarioNet 配置；正式转换前必须把实际帧数、频率和时间范围写入 7a 并与代码逐项核对。
- 原始候选锚点只在同时具备完整所需历史和未来监督时合格；转换失败不得静默换邻近时间点。
- 所有模型共享同一份原始锚点清单；模型自身过滤造成的样本差异另表登记。

### 2.2 训练

1. 候选锚点采用 recording 有效时间范围内的 **2 秒规则网格**。
2. 每个 vehicle-day 最多 500 个训练锚点。若合格锚点数为 `n>500`，按时间升序取索引 `floor((i+0.5)*n/500), i=0..499`；去重后若不足 500，按时间升序补入尚未选择的最邻近索引，直至 500 或无剩余。
3. 训练目标为通过冻结 UniTraj `trajectory_filter` 的全部 `VEHICLE`，不只训练 ego；每个目标重新建立其自身坐标系并执行模型原生 agent 选择。
4. `remove_outliers=False` 明写进正式配置，不依赖缺省值。
5. Wayformer 与 AutoBot 使用相同原始训练锚点；每个模型生成其自己的原生缓存，不把一个模型的张量缓存冒充另一个模型的输入。

### 2.3 开发和确认评估

1. 采用 **15 秒规则网格**。
2. 每个 recording 最多 20 个评估锚点；若候选数超过 20，使用与训练上限相同的等时间机械索引公式，将 500 替换为 20。
3. 评估目标只取 ego；主评分未来为 anchor 后 +0.1 s 至 +3.0 s 的共同有效帧。模型若输出更长未来，只截取共同的前三秒评分，不为某模型改窗口。
4. `development_v2_full` 的全部 recording 均按此规则产生开发窗口；matched 只是在 full 窗口/OOF 结果中保留预选 recording，不另建另一套窗口。
5. confirmation 使用登记的 243 个 recording；无合格窗口的天保留为无数据单位并报告，不以其他同日 recording 替补。

### 2.4 转换 pilot 与硬预算

正式全量转换前必须做小规模 pilot，只测样本数、字节和吞吐，不训练、不看预测收益：

- 每个城市层从 `train_pool_v2` 按 `SHA256("cache-pilot-v1|" + recording_id)` 升序取 2 个 recording；不足 2 个则全取。
- 每个城市层从 `development_v2_full` 按同一独立键 `SHA256("cache-pilot-dev-v1|" + recording_id)` 取 1 个 recording。
- pilot 名单必须在打开 DB 前生成并哈希。

硬预算：

| 项目 | 上限 |
|---|---:|
| ScenarioNet 转换数据（train+development） | 0.75 TB |
| Wayformer 模型缓存 | 2.25 TB |
| AutoBot 模型缓存 | 1.10 TB |
| 当前两模型全部新生成数据合计 | 4.10 TB |
| 完成后 `/mnt/disk1` 必须保留的空闲余量 | 2.00 TB |

用 pilot 的实测字节/锚点、目标数/锚点和城市层加权外推。任何一项预计超过对应上限或无法保留 2 TB 空间时，不临时删除数据，按统一训练步长阶梯 `{2,4,6,8,10,12,16,20}` 秒选择**满足全部硬预算的最小步长**，仍执行每天最多 500；开发和确认的 15 秒规则不变。最终步长必须在全量转换前写入 7a 前置登记并哈希。若 20 秒仍超限，停止并由用户另立协议。

## 3. 模型范围与准入

### 3.1 主模型

- Wayformer：主确认模型。
- AutoBot：主确认模型。
- MTR：条件性第三模型；只有 7a 在仍然关闭 confirmation 的前提下，于 `development_v2_matched` 同时满足 `至少15/40个vehicle-day含合法swap` 且 `至少100个评估窗口含合法swap`，并完成 CUDA 扩展与训练链路的独立冻结后，才允许在7b提出进入扩展确认 family；否则只作开发侧探索性边界模型，不进入 confirmation，也不影响前两模型协议。

不得把 UniTraj 实现未经核对地称为 nuPlan SOTA；统一称“代表性公开预测架构”。

### 3.2 agent 预算 K

- AutoBot：`K=14` 个非目标 agent（配置总槽位 15，含目标）。
- Wayformer：`K=31` 个非目标 agent（配置总槽位 32，含目标）。
- MTR：7a 静态审计后绑定其“实际传入模型的非目标 agent 数”；在该值写入带哈希的协议补页前不得转换 MTR 缓存或运行 MTR。

K 的含义始终是“非目标上下文 agent 数”，不得把含目标槽位数和非目标数混写。

### 3.3 强模型最低门禁

每个正式 checkpoint 在进入 headroom 研究前必须：

1. 训练、checkpoint、恢复续训和确定性评估链路通过；
2. 相同输入重复前向：轨迹坐标最大差 `≤1e-5 m`，模态分数最大差 `≤1e-6`，Top-1 槽位完全相同；
3. 开发 matched 上 Top-1 ADE 优于常速度参照；多模态模型的 minADE@6 优于冻结的简单多模态参照。配对 vehicle-day bootstrap 95% 区间上界必须 `<0`；
4. 未通过时，该模型不得用于证明“没有 headroom”；允许报告为训练失败或弱模型，不得用其否定研究假说。

模型和训练超参数将在训练前另行冻结；本协议不授权现在训练。

## 4. 固定 K 的动作空间

### 4.1 原生基线 S0

S0 为每个模型自身预处理得到的原生当前距离 Top-K 非目标 agent 集合及原生槽位顺序。必须先做恒等测试：自定义选择路径返回 S0 时，全部输入张量与原流程逐元素一致。

候选池只使用模型原生截断之前、历史中至少一帧有效的非目标对象；不凭未来轨迹、标签、城市或模型损失过滤候选。当前帧无效对象沿用原生距离处理并单独计数。

### 4.2 主动作集合 `A_B8`

主研究限定为边界 swap：

- `o`：S0 内任一非目标槽位，共 K 个可能；
- `i`：按原生距离排名位于截断外的前 `min(8,N-K)` 个 agent；
- 动作 `(o,i)`：在 `o` 的原始张量槽位原位换入 `i`，其他 K−1 个 agent 的槽位、ego、地图及全部非 agent 输入逐元素不变；
- 每窗至多执行一次 swap，或弃权保持 S0；
- `N≤K` 时没有合法 swap，策略强制弃权，收益记 0；不得写成“这些窗口不存在删除收益”。

`A_B8` 上的 exact maximum 称为 **boundary-8 oracle**，不得简称为对所有截断外 agent 的全局 oracle。开发阶段可另报全 outside 候选敏感性，但不能替换主动作空间，也不能据其结果改 B=8。

### 4.3 对照

必须保留：S0、随机 `A_B8` swap 的精确期望、常速度/碰撞时间启发式、直接标量 gain 预测器、signed-response 预测器。删除策略 `P_del` 作为不同输入个数的描述性对照；同成本 larger-K 基线在 7b 前按第6节计时规则机械确定。

## 5. 结局、机制分解与聚合

### 5.1 逐窗口量

- 主损失 `J`：ego Top-1 ADE（前三秒）。
- 次要：Top-1 FDE、minADE@6、miss rate（若定义可跨模型一致）。
- 动作收益：`D_w(a)=J_w(S0)-J_w(a)`，正值为改善。
- oracle headroom：`H_w=max(0,max_{a∈A_B8}D_w(a))`。
- 策略收益：`U_w=D_w(a_policy)`；弃权时为0。
- 兑现率：先按预定层级加权后计算 `R=sum U / sum H`；不得平均逐窗口比值。分母为0则未定义。

### 5.2 多模态机制

对 Wayformer、AutoBot 的每个被评估动作保存原始 query 槽位轨迹与 logits/scores。设 S0 Top-1 原始槽位为 `m0`，swap 后 Top-1 为 `m1`：

- 几何项 `R_geom = J(ŷ0[m0])-J(ŷa[m0])`；
- 槽位切换项 `R_switch = J(ŷa[m0])-J(ŷa[m1])`；
- 恒等式 `D=R_geom+R_switch` 必须逐窗在数值容差内成立；
- `m1!=m0` 记作 score-induced Top-1 slot switch。

主分解使用原始 query 槽位；基于轨迹几何匹配的分解只作敏感性。不得把“模态重排”和“分数重排”当成两个独立现象。

### 5.3 层级聚合

所有策略比较都使用完全相同的窗口：

1. 窗口差值先在 recording 内平均；
2. 同一 vehicle-day 的 recording 均值再平均；
3. vehicle-day 等权形成模型总值。

开发 full 的多 recording 不得提高该日权重。matched 方差只从 full 交叉拟合的 OOF 结果中抽取预选 recording 后计算。城市、密度、截断程度和基础误差分层均为次要；Boston/Pittsburgh 开发样本过少，不作分城市推断。

## 6. 可执行选择器、交叉拟合与成本

### 6.1 选择器训练位置

- 开发：`development_v2_full` 上按 vehicle-day 分组做5折交叉拟合；同一天全部 recording/窗口在同一折。
- confirmation：完成7b并冻结后，在243个 confirmation vehicle-day 内部做同规则5折交叉拟合；每个评估日只用不含该日任何数据的训练折模型。
- 折分机械规则：每个城市层按 `SHA256("selector-fold-v1|"+vehicle_day)` 升序，依次轮转分配到折0–4；城市层结束后折号不中断但每层从折0开始，以保证层内平衡。不得随机重抽折或挑选有利折。

这是一项分组交叉验证意义下的可执行策略估计，不等于“用40个开发日训练一个模型后零样本部署到确认集”；论文必须披露。

### 6.2 信息边界

选择器只能读取决策时可得的历史、地图、agent 类型/有效性、S0 排名及无需目标预测器前向即可得到的冻结辅助特征。不得读取未来轨迹、真实误差、oracle 动作或当前评估日其他窗口的标签。

主成本档要求每窗恰好一次目标预测器前向；选择器不得为了打分候选反复调用目标预测器。oracle 枚举另账，不属于部署成本。

### 6.3 时延与 larger-K

统一 batch=1，在同一 GPU/环境下预热50次、正式重复200次；每次同步 CUDA。报告中位数、IQR、P95、峰值显存和目标预测器调用数。

同成本 larger-K 的候选为 `{K+4,K+8,K+16,2K}` 中模型能无代码修改接收的值。选择不超过 signed-response 完整管线中位时延 `110%` 的最大 K′；若无 K′ 合格，记为“不存在已测试的同成本 larger-K”，不得换硬件或放宽110%。该选择在开发集计时后、查看确认结果前冻结。

## 7. 统计主张与门禁

### 7.1 确认性 family

主模型 Wayformer、AutoBot 分别检验：

1. signed-response 策略相对 S0 的 vehicle-day 等权 Top-1 ADE 收益是否为正；
2. signed-response 策略相对最强的非-response预登记基线是否有额外收益；
3. vehicle-day 级 oracle headroom 与 OOF realized gain 的 Spearman 相关是否为正。

一共6个主检验，统一双侧 `α=0.05`，Holm 校正。方向虽预期为正，仍使用双侧区间，避免有害策略被单侧检验掩盖。MTR只有满足第3节门禁才加入一个独立的扩展 family，否则不参与主family多重比较。

### 7.2 预设实用幅度

- 策略对 S0 或基线的最小有意义收益：S0 平均 Top-1 ADE 的1%。
- oracle→realized 的最小有意义兑现率：10%。
- headroom→realized gain 的最小有意义 Spearman 相关：0.20。

统计显著但未达到实用幅度，只写“方向证据存在但幅度低于预设实用门槛”。达到幅度但区间含0，写“幅度可能有意义但证据不确定”。

### 7.3 区间

以 vehicle-day 为唯一重抽单位，固定 OOF 结果后做10,000次 percentile bootstrap；每次同步重算分子、分母和比值。开发侧区间只用于7b规划，称参考区间；confirmation 区间仍条件于固定训练/折分/超参数，须说明不覆盖重新训练不确定性。

机制分解、兑现率、灾难率、执行率、minADE@6、城市/密度分层和 larger-K 均为次要结果，不因结果好看升级为主检验。

## 8. 阶段顺序与停止点

1. 用户审阅并批准本草案；批准版改为 `FROZEN_PRE_DB`，生成不可变 SHA256 清单。
2. 只按 v2 白名单选择性解压 train+development full。
3. 完成 pilot，冻结最终训练步长与缓存预算外推。
4. 完成7a：真实小时数/锚点/目标数、模型特定 N>K 与合法 swap 窗口、有效 recording/day、K与输入身份审计；冻结代码和统计规则。
5. 仅训练通过准入的 Wayformer/AutoBot；MTR按条件处理。
6. 开发集机制诊断与 response-aware 最小证伪；不得访问 confirmation。
7. 完成7b：matched方差/MDE/检验力，冻结 checkpoint、选择器、折、阈值、分析代码和哈希。
8. 一次性运行 confirmation；不得据结果调参或回拨数据。
9. sealed20 保持封存，是否启用另立协议。

本文件当前停止于第1步：只生成本机审阅草案，不连接服务器、不打开DB、不转换、不训练。

## 9. 当前草案需要用户明确核准的五项

1. 主动作空间采用 boundary-8，而不是全部截断外 agent。
2. 缓存硬预算为 ScenarioNet 0.75 TB、Wayformer 2.25 TB、AutoBot 1.10 TB、总新生成4.10 TB并保留2 TB空闲。
3. 训练超预算时统一使用 `{2,4,6,8,10,12,16,20}` 秒步长阶梯；开发/确认仍固定15秒。
4. 三项确认性主张和 Holm 六检验 family，以及1%/10%/0.20的实用门槛。
5. MTR 进入扩展确认 family 的结果前门槛为 `development_v2_matched` 中至少15/40个有效vehicle-day且至少100个合法-swap窗口；门槛判断不得读取confirmation。

上述任一项修改都应在批准、解压和读取任何新DB内容前完成；批准后不再静默修改。
