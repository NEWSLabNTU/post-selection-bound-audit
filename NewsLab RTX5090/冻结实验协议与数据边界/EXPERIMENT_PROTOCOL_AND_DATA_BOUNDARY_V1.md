# 正式实验协议与数据边界 v1（冻结版）

日期：2026-10-20（Asia/Shanghai）  
状态：`FROZEN_PRE_DB`。冻结时间：2026-10-20T22:03:42+08:00。  
用户于2026-10-20核对rev1并授权进入下一步。冻结仅确定协议和数据边界；尚未授权训练或访问confirmation。修订依据：`DECISION_REVIEW_SWAP_CACHE_THRESHOLDS_2026-10-20.md`。原始v1草案保留作审计历史。

## 0. 目的与研究问题

本协议把后续正式研究限定为：在固定 agent 输入预算下，审计事后 exact full-outside swap oracle headroom 能否被无未来真值的可执行策略兑现、兑现机制是什么、代价是多少。

三个预先问题：

1. 强预测模型上是否仍存在稳定的 fixed-K full-outside-swap oracle headroom？
2. oracle headroom 能否预测并转化为可执行策略的真实收益？
3. 收益主要来自分数变化导致的 Top-1 原始槽位切换，还是同一原始槽位轨迹几何变化？

响应感知（signed-response）选择器是待证伪的候选方法，不预设其有效，也不把广义 agent importance、interaction selection 或 counterfactual response 宣称为原创。兑现率指标借鉴已有 oracle-realization 思路；由既有 1% ADE SESOI 派生模型特定兑现率要求，是本协议的问题特定代数推导，不作为算法原创性主张。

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
4. 第一阶段选择性解压白名单只能是 `train_pool_v2 ∪ development_v2_full` 的既有 6,887 个 DB 成员；7b 前 confirmation 不得解压、打开、转换或枚举内部时间戳。
5. `sealed20` 及其同日 blocked recordings 在全流程保持关闭。
6. 任何 confirmation 结果被读取后，禁止改变数据边界、窗口规则、主指标、主要比较或多重比较规则；若此前确需改边界，必须另立新协议版本并使既有模型和 7b 失效。

## 2. 锚点、目标、转换与缓存规则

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

### 2.4 转换 pilot

正式全量转换前必须做小规模 pilot，只测样本数、字节和吞吐，不训练、不看预测收益：

- 每个城市层从 `train_pool_v2` 按 `SHA256("cache-pilot-v1|" + recording_id)` 升序取 2 个 recording；不足 2 个则全取。
- 每个城市层从 `development_v2_full` 按独立键 `SHA256("cache-pilot-dev-v1|" + recording_id)` 升序取 1 个 recording。
- pilot 名单必须在打开 DB 前生成并哈希。
- 分别外推 ScenarioNet 字节/DB字节、场景数/recording、UniTraj样本数/锚点、目标数/锚点、各模型字节/样本、转换吞吐和缓存构建吞吐。

### 2.5 ScenarioNet 长期共享层预算

ScenarioNet 是模型无关的共同上游，与模型 H5 缓存分开记账。mini 比率外推仅作先验，不作为实测：train+development 约 0.779 TB，confirmation 以后约 0.411 TB。

| 项目 | rev1 草案上限 |
|---|---:|
| train+development ScenarioNet | 0.90 TB |
| confirmation ScenarioNet（仅在7b后进入一次性确认阶段时） | 0.50 TB |
| 两者长期保留合计 | 1.40 TB |

若 pilot 外推超过对应上限，停止该层全量转换并报告；不得用增大 UniTraj 锚点步长来假装缩小 ScenarioNet。要改变 ScenarioNet 场景生成规则必须另立协议版本。

### 2.6 模型缓存预算与顺序生命周期

| 项目 | rev1 草案上限 |
|---|---:|
| Wayformer 当前活动的 train+development H5 | 2.25 TB |
| AutoBot 当前活动的 train+development H5 | 1.10 TB |
| 任一转换/缓存阶段结束时 `/mnt/disk1` 最低空闲余量 | 4.00 TB |

两模型训练缓存不得默认同时长期保留。生命周期固定为：

1. 构建一个模型的 train+development 缓存；
2. 训练并冻结 checkpoint；
3. 完成该模型 development 研究及必要复核；
4. 长期保留 development/必要审计缓存、checkpoint、optimizer/scheduler恢复状态、split/anchor/target manifests、配置、代码commit、环境lock、构建日志和哈希；
5. 只有用户看到精确路径、`du -sb`、上游哈希、重建命令和预计重建时间并逐项批准后，才可删除该模型的 train H5；
6. 再构建下一模型缓存。

清理后的 train H5 可从保留的 ScenarioNet 层机械重建，但重建不是零成本。pilot 必须给出每模型重建 ETA；在此之前按每模型 1–3 天作资源规划。不得自动删除，不得删除共享 ScenarioNet、开发/确认必要缓存或任何不可重建证据。

若模型缓存预计超过上限或无法保留 4 TB 空闲，按统一训练步长阶梯 `{2,4,6,8,10,12,16,20}` 秒选择满足模型缓存预算的最小步长，仍执行每天最多500；开发和确认的15秒规则不变。最终训练步长必须在全量模型缓存生成前写入7a前置登记并哈希。若20秒仍超限，停止并由用户另立协议。

## 3. 模型范围与准入

### 3.1 主模型

- Wayformer：主确认模型。
- AutoBot：主确认模型。
- MTR：条件性第三模型；只有7a在仍然关闭confirmation的前提下，于`development_v2_matched`同时满足“至少15/40个vehicle-day含合法swap”且“至少100个评估窗口含合法swap”，并完成CUDA扩展与训练链路的独立冻结后，才允许在7b提出进入扩展确认family；否则只作开发侧探索性边界模型，不进入confirmation，也不影响前两模型协议。

不得把 UniTraj 实现未经核对地称为 nuPlan SOTA；统一称“代表性公开预测架构”。

### 3.2 agent 预算 K

- AutoBot：`K=14` 个非目标 agent（配置总槽位15，含目标）。
- Wayformer：`K=31` 个非目标 agent（配置总槽位32，含目标）。
- MTR：7a静态审计后绑定其“实际传入模型的非目标 agent 数”；在该值写入带哈希的协议补页前不得转换MTR缓存或运行MTR。

K 的含义始终是“非目标上下文 agent 数”，不得把含目标槽位数和非目标数混写。

### 3.3 强模型最低门禁

每个正式 checkpoint 在进入 headroom 研究前必须：

1. 训练、checkpoint、恢复续训和确定性评估链路通过；
2. 相同输入重复前向：轨迹坐标最大差 `≤1e-5 m`，模态分数最大差 `≤1e-6`，Top-1槽位完全相同；
3. 开发matched上Top-1 ADE优于常速度参照；多模态模型的minADE@6优于冻结的简单多模态参照。配对vehicle-day bootstrap 95%区间上界必须`<0`；
4. 未通过时，该模型不得用于证明“没有headroom”；允许报告为训练失败或弱模型，不得用其否定研究假说。

模型和训练超参数将在训练前另行冻结；本协议不授权现在训练。

## 4. 固定 K 的完整动作空间

### 4.1 原生基线 S0

S0 为每个模型自身预处理得到的原生当前距离 Top-K 非目标 agent 集合及原生槽位顺序。必须先做恒等测试：自定义选择路径返回S0时，全部输入张量与原流程逐元素一致。

候选池只使用模型原生截断之前、历史中至少一帧有效的非目标对象；不凭未来轨迹、标签、城市或模型损失过滤候选。当前帧无效对象沿用原生距离处理并单独计数。

### 4.2 主动作集合 `A_all`

对每个窗口 `w`：

- `N_w`：原生截断前符合候选规则的非目标 agent 数；
- `o`：S0内任一非目标槽位，共K个可能；
- `i`：S0外任一合格非目标agent，共`max(N_w-K,0)`个可能；
- 动作`(o,i)`：在`o`的原始张量槽位原位换入`i`，其他K−1个agent的槽位、ego、地图及全部非agent输入逐元素不变；
- 每窗至多执行一次swap，或弃权保持S0；
- 动作数为`K×max(N_w-K,0)`；`N_w≤K`时没有合法swap，策略强制弃权、收益记0。

`A_all`上的exact maximum称为 **exact full-outside swap oracle**。不得在未穷举全部合法动作时使用该名称。

### 4.3 7a 动作量与吞吐门

在读取任何模型收益前，7a必须登记：

1. 每模型逐窗`N_w`、`N_w-K`与`K(N_w-K)`，以及总和和分位数；
2. 按固定键`SHA256("swap-throughput-v1|"+window_id)`在`development_v2_full`选至少100窗，并覆盖`N_w-K`分位层；
3. 分开测动作构造、GPU前向、紧凑结果写出的吞吐与峰值显存；
4. 用真实动作总数机械计算development与confirmation的ETA；
5. 若资源不可接受，只能暂停并另立“预算约束动作空间”协议，不得据收益选择outside深度。

全动作枚举必须流式进行。长期保存每个动作的身份、标量收益、必要的紧凑response标签和哈希；完整多模态轨迹/logits只保存S0、oracle动作、各预登记策略动作及固定哈希审计样本。若选择器需要所有动作的完整response张量，必须先另做存储pilot并获得用户批准。

### 4.4 对照

必须保留：S0、随机`A_all` swap的精确期望、常速度/碰撞时间启发式、直接标量gain预测器、signed-response预测器。删除策略`P_del`作为不同输入个数的描述性对照；同成本larger-K基线在7b前按第6节计时规则机械确定。

## 5. 结局、机制分解与聚合

### 5.1 逐窗口量

- 主损失`J`：ego Top-1 ADE（前三秒）。
- 次要：Top-1 FDE、minADE@6、miss rate（若定义可跨模型一致）。
- 动作收益：`D_w(a)=J_w(S0)-J_w(a)`，正值为改善。
- oracle headroom：`H_w=max(0,max_{a∈A_all}D_w(a))`。
- 策略收益：`U_w=D_w(a_policy)`；弃权时为0。
- 兑现率：先按预定层级加权后计算`R=sum U/sum H`；不得平均逐窗口比值。分母为0则未定义。

### 5.2 多模态机制

对Wayformer、AutoBot的S0、oracle动作、各策略动作和固定哈希审计动作保存原始query槽位轨迹与logits/scores。设S0 Top-1原始槽位为`m0`，swap后Top-1为`m1`：

- 几何项`R_geom=J(ŷ0[m0])-J(ŷa[m0])`；
- 槽位切换项`R_switch=J(ŷa[m0])-J(ŷa[m1])`；
- 恒等式`D=R_geom+R_switch`必须逐窗在数值容差内成立；
- `m1!=m0`记作score-induced Top-1 slot switch。

主分解使用原始query槽位；基于轨迹几何匹配的分解只作敏感性。不得把“模态重排”和“分数重排”当成两个独立现象。

### 5.3 层级聚合

所有策略比较都使用完全相同的窗口：

1. 窗口差值先在recording内平均；
2. 同一vehicle-day的recording均值再平均；
3. vehicle-day等权形成模型总值。

开发full的多recording不得提高该日权重。matched方差只从full交叉拟合的OOF结果中抽取预选recording后计算。城市、密度、截断程度和基础误差分层均为次要；Boston/Pittsburgh开发样本过少，不作分城市推断。

## 6. 可执行选择器、交叉拟合与成本

### 6.1 选择器训练位置

- 开发：`development_v2_full`上按vehicle-day分组做5折交叉拟合；同一天全部recording/窗口在同一折。
- confirmation：完成7b并冻结后，在243个confirmation vehicle-day内部做同规则5折交叉拟合；每个评估日只用不含该日任何数据的训练折模型。
- 折分机械规则：每个城市层按`SHA256("selector-fold-v1|"+vehicle_day)`升序，依次轮转分配到折0–4；每层从折0开始以保证层内平衡。不得随机重抽折或挑选有利折。

这是一项分组交叉验证意义下的可执行策略估计，不等于“用40个开发日训练一个模型后零样本部署到确认集”；论文必须披露。

### 6.2 信息边界

选择器只能读取决策时可得的历史、地图、agent类型/有效性、S0排名及无需目标预测器前向即可得到的冻结辅助特征。不得读取未来轨迹、真实误差、oracle动作或当前评估日其他窗口的标签。

主成本档要求每窗恰好一次目标预测器前向；选择器不得为了打分候选反复调用目标预测器。oracle枚举另账，不属于部署成本。

### 6.3 时延与 larger-K

统一batch=1，在同一GPU/环境下预热50次、正式重复200次；每次同步CUDA。报告中位数、IQR、P95、峰值显存和目标预测器调用数。

同成本larger-K候选为`{K+4,K+8,K+16,2K}`中模型能无代码修改接收的值。选择不超过signed-response完整管线中位时延`110%`的最大K′；若无K′合格，记为“不存在已测试的同成本larger-K”，不得换硬件或放宽110%。该选择在开发集计时后、查看confirmation结果前冻结。

## 7. 统计主张与实用意义

### 7.1 确认性 family

主模型Wayformer、AutoBot分别检验：

1. signed-response策略相对S0的vehicle-day等权Top-1 ADE收益是否为正；
2. signed-response策略相对最强的非-response预登记基线是否有额外收益；
3. vehicle-day级oracle headroom与OOF realized gain的Spearman相关是否偏离0。

一共6个主检验，统一双侧`α=0.05`，Holm校正。方向虽预期为正，仍使用双侧区间，避免有害策略被单侧检验掩盖。MTR只有满足第3节门禁才加入独立扩展family，否则不参与主family多重比较。

### 7.2 预设实用幅度

1. 策略对S0或基线的最小有意义收益保留此前Q2登记：`G_SESOI=0.01×J_S0`，即S0平均Top-1 ADE的1%。这是为保持历史连续性，不称行业标准。
2. 不设跨模型固定10%兑现率门槛。每个模型按同一层级聚合机械派生：`R_required=G_SESOI/H=(0.01×J_S0)/H`。若`H=0`则兑现率未定义；若`H<G_SESOI`，即使100%兑现也不足1% ADE，记为“oracle ceiling低于预登记实用幅度”。
3. Spearman不设独立实用硬门槛。主检验、点估计和区间照常报告；实际意义由策略是否达到1% ADE及其成本共同判断。`ρ=0.20`只作为通用“弱相关”敏感性参考，不决定主张成立或失败，不称轨迹预测领域标准。

统计显著但策略收益未达到1%，只写“方向证据存在但策略收益低于预设实用门槛”。达到1%但区间含0，写“幅度可能有意义但证据不确定”。兑现率与相关性不得脱离绝对ADE收益和成本单独包装为实用成功。

### 7.3 区间

以vehicle-day为唯一重抽单位，固定OOF结果后做10,000次percentile bootstrap；每次同步重算分子、分母和比值。开发侧区间只用于7b规划，称参考区间；confirmation区间仍条件于固定训练/折分/超参数，须说明不覆盖重新训练不确定性。

机制分解、兑现率、灾难率、执行率、minADE@6、城市/密度分层和larger-K均为次要结果，不因结果好看升级为主检验。

## 8. 阶段顺序与停止点

1. **已完成**：用户审阅并批准rev1草案及最终决策表；正式版状态为`FROZEN_PRE_DB`并生成不可变SHA256清单。
2. 只按v2白名单选择性解压train+development full。
3. 完成conversion/cache pilot；分别核对ScenarioNet预算与模型缓存预算。
4. 完成7a：真实小时数/锚点/目标数、模型特定`N_w`、全`K(N_w-K)`动作量、有效recording/day、K与输入身份审计、swap吞吐和ETA；冻结代码和统计规则。
5. 机械冻结最终训练步长，仅训练通过准入的Wayformer/AutoBot；MTR按条件处理。
6. 按单模型缓存生命周期完成开发集机制诊断与response-aware最小证伪；不得访问confirmation。
7. 完成7b：matched方差/MDE/检验力，冻结checkpoint、选择器、折、分析代码和哈希。
8. 一次性进入confirmation：按登记recording解压/转换/构建必要评估缓存并运行；不得据结果调参或回拨数据。
9. sealed20保持封存，是否启用另立协议。

本文件当前完成第1步。下一任务只能起草并审核第2–4步的服务器执行提示词；本次冻结操作本身不连接服务器、不打开DB、不转换、不训练。

## 9. 已冻结决策

1. 主动作空间采用完整`K(N-K)`，7a测速后才产生正式ETA。
2. ScenarioNet长期预算为0.90/0.50/1.40 TB；模型缓存顺序构建，Wayformer/AutoBot活动上限2.25/1.10 TB；全过程保留至少4.00 TB空闲。
3. 只有模型H5超预算时才使用`{2,4,6,8,10,12,16,20}`秒训练步长阶梯；不得用该阶梯处理ScenarioNet超预算。
4. 三个效应数字按`FINAL_DECISION_TABLE_V1.md`冻结。
5. MTR进入扩展确认family的结果前门槛为development matched中至少15/40个有效vehicle-day且至少100个合法swap窗口。

冻结后不得静默修改上述任何项目。若在打开新DB前确需修改，必须另立新协议版本并重新生成全部正式哈希；读取开发或confirmation结果后还须遵守更严格的数据依赖限制。

