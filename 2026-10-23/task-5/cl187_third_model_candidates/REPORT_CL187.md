# CL187：第三个复现模型候选比较

检索日期：2026-11-14（Asia/Taipei）。仅比较与排序，**不作第三个模型的选择决定**；选择仍留待第一个模型的开发阶段结果出来之后。

任务书 SHA-256：`e5528131e2f9501ef131548e33228de49f4dc49c498ce700079c5538f2f8da98`，与派发的 `e5528131…98da` 相符。

## 比较口径与主要发现

共列 **6 个候选**：EMP（M/D 视为同一模型的两种解码器）、MTR、Forecast-MAE、SEAM、SHARP、DONUT。优先覆盖当前 UniTraj 的预测模型注册表；AutoBot、Wayformer 是已有基线，MAE 是 Forecast-MAE 的预训练阶段，不另计候选；SMART 在仓库中归于 sim agents，未展开为本表的直接预测候选。[UniTraj 注册表][U-reg]、[README][U-readme]

**当前官方 UniTraj 不止原来的三个模型。** README 记载 2025-09 集成 Forecast-MAE、EMP，2026-11 集成 SEAM、SHARP；本报告把这些新增集成纳入核查。采用公开上游快照 `0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1`，没有读取本地其他实验目录，也不把该快照当作用户正在使用的版本。[更新说明][U-readme]

下表的 `N` 指含预测目标的输入 agent 总槽位；`K=N−1` 指通常情况下的周边对象槽位，与任务书 AutoBot 的 14、Wayformer 的 31 对齐。UniTraj 数据代码按目标坐标系下**最后历史帧的二维距离**排序，末帧无效对象距离置为 `1e10`，截取 `max_num_agents`，不足则补零；预测目标索引重置为 0。它先排除整段历史全无效的轨迹。[筛选与补齐，base_dataset.py L597–643][U-select]；[基线配置][U-auto-cfg]、[Wayformer 配置][U-way-cfg]

固定槽位是**具体实现的数据接口属性**，不能从论文模型名直接推断。特别是 EMP、Forecast-MAE 的原始 AV2 实现是 150 m 半径筛选；它们在 UniTraj 中才有 `N=100` 的前置最近邻截断，并仍有额外半径/有效性过滤。SEAM、SHARP 虽有前置 `N=32` 上限，流式窗口内还会重新筛选并形成可变长度输入。注意力的 KNN 数、图邻接上限、输出模态数均不等于输入的周边对象 K。[U-select]、[U-convert]、[U-stream]、[EMP 原始筛选][E-data]、[Forecast-MAE 原始筛选][F-data]

“未找到”表示在列出的官方资料/代码中没有找到；“未核实”表示访问不完整或没有实测证据。推理时编辑对象的结论限于源码可见的输入与掩码接口，**没有运行模型验证删除/替换效果或排列不变性**。没有任何候选被本报告确认能在本任务的 nuPlan 数据规模上，用单卡 32 GB 在一周内完成完整训练；其他数据集的成本不外推为该承诺。

## 候选比较表

| 候选 | 1. 公开代码、许可、维护、数据管线 | 2. 输入数量上限与截断 | 3. 冻结推理时编辑对象与顺序 | 4. 多模态与概率 | 5. 官方训练成本与 32 GB 单卡证据 | 6. 公开权重及数据集 | 7. 相对 AutoBot / Wayformer 的架构差别 |
|---|---|---|---|---|---|---|---|
| **EMP（IROS 2024；EMP-M / EMP-D）** | 官方代码公开，原仓库 BSD-3-Clause；最后提交 2025-06-10。已集成 UniTraj，沿用其 ScenarioNet 数据入口与 nuPlan 支持；该集成分发的顶层许可另见下文。[E-readme] [E-license] [E-commit] [U-reg] [U-readme] | **UniTraj：N=100，K=99**，按共同代码距离截断并补齐；转换后再屏蔽当前帧超过 150 m 或无效对象。原始 AV2：默认 150 m 内当前存在的轨迹，可变数量，未找到固定 agent 数量上限；有可选距车道 5 m 的离群对象过滤。[E-cfg] [U-select] [U-convert] [E-data] | 有逐时刻 `x_padding_mask` 和逐对象 `x_key_padding_mask`，场景注意力使用后者；支持通过输入槽位及相应特征/掩码表达屏蔽或替换，不需改变网络层。目标明确读取 `x_encoder[:,0]`，因此不能任意移动目标；周边对象重排输出是否严格不变**未核实**。完整增删替换未实测。[E-model] | 两种解码器均输出多模态轨迹及 `pi`；默认 6 模态，UniTraj wrapper 对 `pi` 做 softmax。具备按概率取 Top-1、对 6 模态计算 minADE 的输出要素；任务指定 ego 前 3 秒指标未实测。[E-dec] [E-wrap] [E-cfg] | 作者在 AV2 上报告 **1×V100 16 GB、60 epochs、batch 96**；EMP-M 约 **11.6 h**，EMP-D 约 **12.7 h**；1×RTX 4090 约 6 / 6.3 h。16 GB 是使用的卡容量，峰值分配显存未报告。已有低于 32 GB 的单卡完整训练实例；**UniTraj/nuPlan 的 32 GB 和一周约束未核实**，且 UniTraj 默认训练配置是 100 epochs。[E-paper] [E-cfg] | 官方 README 链接 EMP-M、EMP-D 的 **AV2** 权重；UniTraj 文件树也列出两者。只核对链接/文件名，未下载；nuPlan 权重**未找到**。[E-readme] [U-tree] | 有地图。目标中心输入；先对每条 agent 历史做时间注意力和池化，形成每对象一个 token，再与 lane token 联合做场景注意力。M 用 MLP 解码，D 用注意力解码；不是 AutoBot 的时间/社交交替编码，也不是 Wayformer 的 Perceiver 潜变量瓶颈。[E-model] [E-cfg] [B-auto] [B-way] |
| **MTR（NeurIPS 2022；UniTraj 集成）** | 原作者代码 Apache-2.0，最后提交 2023-08-24；UniTraj 集成仍在当前注册表中。共享 ScenarioNet/nuPlan 入口。因“优先查 UniTraj 已有模型”纳入，不冒充近三年新论文。[M-readme] [M-license] [M-commit] [U-reg] [U-readme] | **UniTraj：N=64，K=63**，共同最近邻筛选。配置 `NUM_OF_ATTN_NEIGHBORS=7` 是编码器局部注意力邻接数，不是周边输入数；`NUM_MOTION_MODES=6` 是输出数。原作者 WOMD loader 保留有历史的 agents，已读路径未找到固定 agent 数量截断；不能把 UniTraj 的 64 称为原论文固定值。[M-cfg] [U-select] [M-native] [M-model] | `obj_trajs_mask` 逐时刻有效位，汇总成 `obj_valid_mask` 后参与编码；目标由 `track_index_to_predict` 读取。可以在相同输入结构内表达对象屏蔽/替换；位置、对象特征、掩码、目标索引须保持语义一致。任意排列不变性、删除后 KNN 边界行为**未核实**。[M-model] | 默认保留 **6** 条轨迹；候选查询分数先 softmax，再经 NMS 选出最终模态。有可排序概率分数；截取后的 6 个分数未在该函数内再次归一化，不能声称它们必然和为 1。[M-cfg] [M-output] | 原论文/官方训练说明：**8×RTX 8000、30 epochs**。官方峰值显存与完整墙钟时长**未找到**；UniTraj 配置为 40 epochs、train batch 256，这不是单卡成功运行证据。**32 GB 单卡完整训练及一周内完成未核实**。[M-paper] [M-train] [M-cfg] | 在原作者 README、训练说明和公开 releases 检索中，官方可下载预训练权重**未找到**；训练文档引用的是用户训练产出的 checkpoint 路径，不能算发布权重。nuPlan 权重**未找到**。[M-readme] [M-train] [M-releases] | 有地图，目标中心多段线编码；局部 KNN attention、全局意图查询与逐层局部运动细化，动态收集相关地图线。相较 AutoBot / Wayformer，主要差异是显式意图先验与迭代细化解码，而不是又一个相同的输出头。[M-model] [M-cfg] [B-auto] [B-way] |
| **Forecast-MAE（ICCV 2023；UniTraj 的 forecast）** | 代码公开；原作者仓库的独立 LICENSE 文件及明确全库许可**未找到**，不能由 EMP 的 BSD 许可倒推。最后提交 2023-12-19。已集成 UniTraj，共享 ScenarioNet/nuPlan 入口；论文早于严格的 2023-11-14 三年窗口，按已集成优先项纳入。[F-readme] [F-tree] [F-commit] [U-reg] [U-readme] | 下游 **forecast：N=100，K=99**；共同最近邻截断，然后 150 m/有效性屏蔽。**MAE 预训练配置 N=15**，不能拿它充当下游预测器的默认 K。原作者 AV2 代码为 150 m 内可变 agents，目标放首位；有可选距车道 5 m 过滤。[F-cfg] [F-mae-cfg] [U-select] [U-convert] [F-data] | 有时间/对象 padding masks；注意力接收对象 mask。目标输出来自 `x_encoder[:,0]`；替换周边 token 的输入接口不依赖网络结构变更，但目标槽不能任意移动。周边对象顺序的严格数值不变性**未核实**。[F-model] | 下游 decoder 显式输出 **6** 条轨迹和 `pi`；wrapper softmax 得概率。MAE 重建网络本身不等同于该下游六模态预测器。[F-dec] [F-wrap] [U-reg] | 原作者 README 给出 **4 GPU、每卡 batch 32** 的预训练/微调命令，明确支持单卡；官方 GPU 型号、峰值显存、墙钟时长**未找到**。EMP 作者的对照实测另报：单 V100 从零训练约 22.7 h，预训练+微调 >80 h；这是 **EMP 团队测量，不是 Forecast-MAE 官方成本**。本任务 32 GB/一周**未核实**。[F-readme] [F-paper] [E-paper] | 官方公布 MAE 预训练、scratch、fine-tune、multi-agent 的 **AV2** 权重链接，位于 SharePoint；链接发布事实已核实，当前匿名下载可用性**未核实**，未打开权重下载。nuPlan 权重**未找到**。[F-readme] | 有地图，目标中心；每条轨迹/每段车道压缩成 token，统一 Transformer encoder 和简单 MLP 六模态解码。特色是历史/未来互补遮蔽及地图遮蔽预训练；与 AutoBot 分解式注意力、Wayformer 潜变量编码不同，但与 EMP 的场景编码更接近。[F-model] [F-paper] [B-auto] [B-way] |
| **SEAM（WACV 2026）** | 原作者代码 BSD-3-Clause；最后提交 2026-10-30。2026-11 已加入 UniTraj 注册表；共享数据入口，原仓库另有 AV2 管线。存在集成不等于 nuPlan 全流程已成功复现。[S-readme] [S-license] [S-commit] [U-reg] [U-readme] | **UniTraj 前置 N=32，K≤31**。之后每个流式窗口按 150 m、当前有效性及距车道 <5 m 筛选，窗口内可变长度、batch padding；不是每一步恰好 31 个有效周边。原作者普通 AV2 loader 亦按半径取对象；README 另述 ONNX 部署版固定最近邻预算，其默认数字本次**未核实**。[S-cfg] [U-select] [U-stream] [S-data] [S-readme] | 有有效位 mask，但还输入/输出 `memory_dict`，保存先前场景表示和预测；编辑当前输入不能被等同为删除缓存中的影响。单窗口特征可编辑，不需更改层结构；完整“去掉一个对象/换一个对象”的无残留语义和任意重排**未核实**。[S-model] [S-wrap] | UniTraj 默认 **k=6、ma=False**；单目标多模态输出有 `pi`，wrapper softmax。原论文另有联合多目标 world scores，不与单目标概率混同。[S-cfg] [S-wrap] [S-paper] | 原作者报告 **1×Quadro RTX 8000、batch 32、80 epochs**；峰值显存、墙钟时长**未找到**。不能由单卡 RTX 8000 的成功训练推断 32 GB 可行；本任务显存与一周约束**未核实**。[S-paper] | 原仓库公布 **AV2 单目标** checkpoint（Git LFS），README 给出评估结果；多目标权重说明仍为 coming soon。nuPlan 权重**未找到**；没有下载权重。[S-readme] | 有地图；目标中心场景表示加上**以前一帧预测终点为中心**的局部场景表示，双上下文注意力解码，并跨帧传递状态。与两个既有快照式基线的显著差异是状态化推理及终点上下文。[S-model] [S-paper] [B-auto] [B-way] |
| **SHARP（CVPR 2026）** | 原作者代码 BSD-3-Clause；最后提交 2026-09-12。已加入 UniTraj；原仓库有 AV2、AV1、nuScenes 数据处理、训练和推理代码；现成 UniTraj/ScenarioNet 入口存在，nuPlan 成功训练记录**未找到**。[H-readme] [H-license] [H-commit] [U-reg] [U-readme] | **UniTraj 前置 N=32，K≤31**，后续与 SEAM 共用窗口筛选和 padding，实际窗口输入可变。原始 AV2 loader 默认半径 150 m；原模型的 30 m 终点上下文是第二层 token 筛选，不能作整场输入 K。[H-cfg] [U-select] [U-stream] [H-data] [H-paper] | 除有效位掩码，还用 `agent_ids`、`cache_ids` 与历史 memory 建立对象关联。UniTraj 窗口转换中的 `agent_ids` 来自保留的输入索引；因此仅替换槽位数值不足以证明身份/缓存语义正确。冻结模型可接收编辑后的结构，但完整单对象干预及顺序独立性**未核实**。[H-model] [U-stream] | UniTraj 默认 **k=6、ma=False**，wrapper softmax。原论文 nuScenes 结果使用 **5** 模态，不误写成它的所有配置均为 6。[H-cfg] [H-wrap] [H-paper] | 原论文附录：**1×Quadro RTX 8000 48 GB、batch 32**；AV2 80 epochs、AV1 60、nuScenes 25。训练峰值显存和墙钟时长**未找到**；文中的 <10 GB 是推理数据，不能作训练显存。UniTraj SHARP.yaml 为 60 epochs，与论文 AV2 80 不同。**32 GB/一周未核实**。[H-paper] [H-cfg] | 原仓库提供 **AV2 单目标和多目标** checkpoints；README 说明发布的多目标 checkpoint 与 train+val 最终 challenge 提交不同。未找到 nuPlan 权重；未下载。[H-readme] | 有地图；短观察窗口、跨窗口实例关联的上下文传递、终点上下文、双训练目标。与 AutoBot / Wayformer 的一次快照编码明显不同，但与 SEAM 是相关模型家族，不能把两者当完全独立路线。[H-model] [H-paper] [B-auto] [B-way] |
| **DONUT（ICCV 2025；外部候选）** | 官方代码 Apache-2.0；最后提交 2026-03-23。当前 UniTraj 注册表**没有** DONUT；官方仓库是 AV2 管线，现成 ScenarioNet/nuPlan 接口**未找到**。[D-readme] [D-license] [D-commit] [U-reg] [D-tree] | 场景中的有历史轨迹以**可变节点数**进入；未找到整场固定 K 输入槽位。默认 social attention 半径 **50 m**，`radius(...max_num_neighbors=500)` 限制的是局部邻接，不是固定最近 500 个输入对象；饱和时具体保留规则未核实。训练另有 edge_limit，不作为推理 K。[D-data] [D-attn] [D-args] [D-layer] | 有 `valid_mask` 和图/批次索引。增删/替换要求节点特征及索引保持一致；源码会重建半径边。不能据此宣称只改一行输入就满足冻结干预；而且 rollout 后会设置新的预测 mask，单靠历史 mask 是否等价删除**未核实**。对象顺序数值不变性亦**未核实**。[D-data] [D-forward] [D-attn] | 默认 **6** 模态，预测器输出 `pi`，评估中 softmax。输出是逐 agent 的轨迹，官方 AV2 focal-agent 评估不等于本任务 ego 前 3 秒已验证。[D-args] [D-prob] | 官方 README：**4×H100、每卡 batch 8、60 epochs，约 4.5 天**。GPU 显存规格/峰值显存**未找到**；脚本默认 devices=1、batch=2 并支持梯度累积，只能证明配置入口存在。**单卡 32 GB、完整训练一周内未核实**。[D-readme] [D-train] | 官方 README 有 **AV2** DONUT checkpoint 链接；未下载，nuPlan 权重**未找到**。[D-readme] | 使用地图编码，但历史轨迹处理与未来预测由统一的**自回归 decoder-only**模型完成，以轨迹片段为 token，含 overprediction/refinement；相较 AutoBot / Wayformer 的 encoder–decoder，架构差异清楚。外部接口和成本证据是主要不足。[D-paper] [D-forward] |

## 前 3 名适合程度排序（比较判断，不是选型）

排序优先考虑：现有 UniTraj/ScenarioNet 接口、符合固定最近邻截断的具体实现、冻结输入编辑的清晰程度、官方资源证据，以及相对既有两模型的架构差异。论文榜单名次不直接决定这里的排序。

1. **EMP（当前 UniTraj 默认是 EMP-M；EMP-D 为同模型的解码器变体）。** 它同时具备已集成的数据入口、最近邻槽位截断、明确掩码和六模态概率输出，而且在候选中有最直接的低显存单卡完整训练证据。[E-cfg] [E-model] [E-paper] **最大障碍：成本证据来自原始 AV2 实现，当前 UniTraj/nuPlan 的完整训练成本与对应输入处理尚未核实。**
2. **MTR（UniTraj 版本）。** 它有现成数据入口和清晰的 N=64 截断，意图查询与逐层细化又提供了有辨识度的架构差别。[M-cfg] [M-model] **最大障碍：官方参考训练使用 8 卡，缺少单卡 32 GB、一周内完成的直接证据。**
3. **Forecast-MAE（下游 forecast 预测器）。** 它在 UniTraj 中也有固定上限、掩码和六模态概率，原作者明确支持单卡，并提供 scratch 与预训练后微调的不同公开模型说明。[F-cfg] [F-readme] [F-model] **最大障碍：原作者仓库的明确代码许可未找到；同时完整预训练加微调的本任务成本未核实。**

SEAM / SHARP 不进入前三的主要原因是流式 memory 增加了单对象干预的语义负担；DONUT 的可变图输入与多卡成本也使其与当前约束距离较大。这些是本次排序理由，不是排除决定，也不构成实验设计修改建议。

## 关键代码位置与证据边界

### 输入限制与编辑接口

| 核查点 | 已读文件与代码行 | 读到的事实 |
|---|---|---|
| 共同筛选 | [base_dataset.py L597–643][U-select] | 先去掉历史全无效对象，再按最后历史帧 xy 距离排序取 N，截取所有关联数组并补齐。不是按最后一次有效位置排序。 |
| EMP / Forecast-MAE 默认值 | [EMP.yaml L22–26][E-cfg]；[forecast.yaml L22–25][F-cfg]；[MAE.yaml L24][F-mae-cfg] | 下游各 N=100；MAE 预训练 N=15；默认未指定预训练 checkpoint。 |
| 下游第二层屏蔽 | [base_model.py L429–446][U-convert] | 150 m 外和当前历史末帧无效对象的所有 padding 位被置为无效，再汇总对象 mask；因此固定槽数不保证同数量的有效上下文。 |
| 流式窗口 | [base_model.py L464–488、L547–620、L698–723][U-stream] | 先把前置受限输入转换为窗口；窗口中再做半径、当前有效性、车道距离过滤，按 batch pad；对象 ID 使用保留槽索引。 |
| MTR 输入与输出 | [MTR.py L220–262][M-model]；[L780–798][M-output] | 时刻 mask 汇总为对象 mask，目标特征按索引提取；候选概率经过 NMS 返回六模态。 |
| EMP / Forecast-MAE 目标位置 | [emp.py L118–205][E-model]；[model_forecast.py L85–146][F-model] | 每对象 mask 参与 attention，目标均为第 0 个 token；未见作者提供本任务所需的排列不变性实测。 |
| 流式历史依赖 | [SEAM seam.py L197–358][S-model]；[SHARP sharp.py L312–350][H-model] | 当前预测还使用历史编码/轨迹；SHARP 用 ID 相等关系生成关联 mask。 |
| DONUT 总节点与邻接 | [argoverse_v2_dataset.py L216–285][D-data]；[donut_attentions.py L232–251][D-attn] | `num_agents=len(agent_ids)`；半径图最多 500 邻接，与整场 agent 输入上限不同。 |

上述位置来自固定提交，链接不随 main/master 漂移。源码审阅不等于端到端运行成功；没有执行任何仓库代码、训练、数据预处理、推理或对象重排测试。

MTR 原论文附录的延迟实验描述了最多 8 个感兴趣目标、最多 128 个其他对象；这是该 WOMD 实验的规模描述。已读作者 loader 未显示“按距离固定截到 128”的代码，故不把该数字写成架构的固定周边 K，也不与 UniTraj 的 N=64 混用。[M-paper] [M-native]

### 许可与维护快照

UniTraj 顶层 LICENSE 声明 GNU AGPLv3 或更高版本，并另含用途措辞；这里只如实区分顶层文件与原作者仓库，不作许可证兼容性法律判断。Forecast-MAE 在已读完整文件树中无 LICENSE 文件，README 也没有明确许可声明；这是一项缺失证据，**不是断言存在禁止使用条款**。[U-license] [F-tree] [F-readme]

| 官方仓库 | 本次固定提交 | 默认分支末次提交日期（UTC） | 已核查维护事实 |
|---|---|---|---|
| vita-epfl/UniTraj | `0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1` | 2026-11-12 | README 已包含 2026-11 的 SEAM/SHARP 集成，注册表存在对应项。[U-commit] [U-reg] |
| a-pru/emp | `149671a6b8f85164152fa42f9ceb087753bb5fa0` | 2025-06-10 | 公开代码及 AV2 权重发布说明仍可读。[E-commit] [E-readme] |
| sshaoshuai/MTR | `a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3` | 2023-08-24 | 原仓库代码/文档可读；不把近期 issue 活动当代码维护。[M-commit] |
| jchengai/forecast-mae | `cb86ea92601d23a8af7713389e9fb78d7e546a65` | 2023-12-19 | 原仓库代码及训练说明可读。[F-commit] |
| a-pru/seam | `f46969ce28fdaba4041ccd1dbfca8ef19b6dc817` | 2026-10-30 | README 包含 ONNX 部署说明及 SHARP 引用。[S-commit] [S-readme] |
| a-pru/sharp | `574bf4cc241b7628d0917e947d697523b5296f26` | 2026-09-12 | README 提供三个数据集支持和 AV2 checkpoint 说明。[H-commit] [H-readme] |
| MKnoche/DONUT | `962c05a15a82bff5ea47541e9fb3842c782b2a1c` | 2026-03-23 | 训练脚本、AV2 预处理、权重链接可读。[D-commit] [D-readme] |

日期取公开 GitHub 默认分支 commit API 的 committer 字段；不是 release 日期，也不证明维护者承诺持续支持。返回的公开 commit 元数据与已读代码副本保存在本目录 `sources/`，仅用于来源追溯。

## 检索记录

本次仅匿名读取公开网页、README、代码/配置、许可和公开仓库元数据；没有使用 API key、token、cookie，没有安装包，没有下载模型权重或数据集，没有连接实验服务器。所有写入均在本任务目录。初始读取任务书前做过工作区文件名查找及 Git 状态探测，Git 返回“非仓库”；任务书读到后未读取 task-5 的其他目录内容。

| 站点 / 入口 | 实际使用的关键词或定位方式 | 结果与限制 |
|---|---|---|
| [UniTraj 官方 GitHub][U-readme]、raw.githubusercontent.com、匿名 api.github.com | `UniTraj github models MTR pretrained training`；`github vita-epfl UniTraj MTR`；注册表与递归文件树；代码查找 `max_num_agents`, `argsort`, `padding_mask`, `memory_dict`, `softmax` | 核实五个已集成候选及共享输入处理。最初 raw MTR.yaml 网页缓存行号与当前提交不同，正式报告一律使用固定提交本地读到的行号。 |
| [EMP][E-readme]、[Forecast-MAE][F-readme] 原仓库；[EMP 论文][E-paper]、[Forecast-MAE 论文][F-paper] | `github "Efficient Motion Prediction" EMP`；`"Efficient Motion Prediction" "github.com"`；`Forecast MAE github trajectory prediction`；论文内搜 `GPU`, `Training Time`, `hours` | 核实单卡证据及原生半径输入；明确区分 Forecast-MAE 自述与 EMP 作者的对照测量。 |
| [SEAM][S-readme]、[SHARP][H-readme] 及论文 | 从 UniTraj 2026-11 更新链接跟进；检索 `radius`, `agent_ids`, `cache_ids`, `memory_dict`；论文附录训练设置 | 两者有现成集成，但窗口过滤、跨帧 memory 及训练硬件不能忽略。 |
| [DONUT][D-readme]、[CVF 原文][D-paper] | `github "DONUT" "Decoder-Only" trajectory`；代码 `num_modes`, `max_num_neighbors`, `edge_limit` | 纳入近三年外部架构候选；确认默认 50 m social radius、500 邻接保护上限、6 模态、4 H100 / 4.5 天。 |
| [MTR 原仓库][M-readme]、[训练说明][M-train]、[公开 releases][M-releases]、[论文][M-paper] | `site.github.com/sshaoshuai/MTR pretrained weights checkpoint`；`"Motion Transformer" "8" "RTX" "training"`；README/文件树/releases | 原仓库公开 release 列表为空，未找到官方预训练模型发布；训练脚本产物路径不当作公开权重。 |
| [WOMD 2024 Motion Prediction][W-board] | 先尝试 2025 motion-prediction 页面，再访问 2024 页面；跟进公开模型论文/仓库 | 2025 地址工具访问失败；2024 页面可读。本报告不声称已核实 2026 实时完整榜单或所有候选的当前名次。 |
| [Argoverse 官方任务说明][A-task]、[历史竞赛][A-history]、[AV2 EvalAI 榜单][A-board] | `site.argoverse.org motion forecasting leaderboard`；AV2 单目标 leaderboard 4098 | EvalAI 页面返回零可读正文，实时排名**未核实**；采用官方作者论文中的 benchmark 证据寻找候选，不把论文声称的 SOTA 当当前榜单排名。 |
| [nuScenes Prediction][N-board]、[官方教程][N-tutorial] | `site.nuscenes.org prediction leaderboard` | 可读部分榜单及概率输出接口；未据此声称完整榜单已穷尽。SHARP 的 nuScenes 支持由其官方代码/论文核实。 |
| [nuPlan 官方介绍][N-plan] | `nuPlan prediction leaderboard trajectory prediction open source 2024 2025 2026`；`site.nuscenes.org "nuPlan" "planning" benchmark` | nuplan.org 与 /nuplan 入口仅给出 JS 提示；官方 nuScenes 主页明确 nuPlan 是规划 benchmark。本次未找到独立、与本任务同定义的 nuPlan 轨迹预测榜单，未把规划榜单模型混入预测器候选。 |
| 外部初筛：[HPTR][X-hptr]、[QCNet][X-qcnet]、[SIMPL][X-simpl] | `HPTR trajectory prediction github agent top k`；`QCNet github trajectory prediction training GPUs`；`"DeMo" "Decoupled" motion github`；`"Efficient Motion Prediction" "github.com"` | 读到 HPTR 的 4 卡/至少 5 天、QCNet 的约 160 GB 总训练显存说明，SIMPL 公开仓库。DeMo 初始关键词混入同名优化器；这些只作初筛线索，未列为完成七项核查的额外候选，也未用二手聚合页补空白。 |

公开 HTTP 读取曾遇到受限环境 DNS 失败；获工具自动审核放行后仍只做匿名公共读取。少量源文件请求返回 501/404；实际作为证据引用的文件均已成功读取。MTR 的 MPI 论文镜像返回 403，已改用可读的 arXiv v2 全文核查。未读取或未能确认的事项保留“未找到/未核实”，没有用硬件线性缩放、默认配置或模型参数量推算本任务训练时长。

## 出处索引

以下参考链接均指向官方项目、作者论文或官方 benchmark。代码引用固定到上表提交；来源副本只包含文本材料，不含权重和数据集。

<!-- SOURCE_REFERENCES -->

[A-board]: https://eval.ai/web/challenges/challenge-page/1719/leaderboard/4098
[A-history]: https://www.argoverse.org/priorCompetitions.html
[A-task]: https://argoverse.github.io/user-guide/tasks/motion_forecasting.html
[B-auto]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/autobot/autobot.py#L1
[B-way]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/wayformer/wayformer.py#L24-L138
[D-args]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/predictors/donut.py#L539-L559
[D-attn]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/layers/donut_attentions.py#L232-L251
[D-commit]: https://github.com/MKnoche/DONUT/commit/962c05a15a82bff5ea47541e9fb3842c782b2a1c
[D-data]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/datasets/argoverse_v2_dataset.py#L216-L285
[D-forward]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/predictors/donut.py#L172-L288
[D-layer]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/modules/donut_layer.py#L96-L131
[D-license]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/LICENSE
[D-paper]: https://openaccess.thecvf.com/content/ICCV2025/papers/Knoche_DONUT_A_Decoder-Only_Model_for_Trajectory_Prediction_ICCV_2025_paper.pdf
[D-prob]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/predictors/donut.py#L432-L491
[D-readme]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/README.md
[D-train]: https://github.com/MKnoche/DONUT/blob/962c05a15a82bff5ea47541e9fb3842c782b2a1c/train_donut.py#L25-L79
[D-tree]: https://github.com/MKnoche/DONUT/tree/962c05a15a82bff5ea47541e9fb3842c782b2a1c
[E-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/EMP.yaml#L14-L33
[E-commit]: https://github.com/a-pru/emp/commit/149671a6b8f85164152fa42f9ceb087753bb5fa0
[E-data]: https://github.com/a-pru/emp/blob/149671a6b8f85164152fa42f9ceb087753bb5fa0/src/datamodule/av2_extractor.py#L16-L137
[E-dec]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/emp/layers/multimodal_decoder_emp.py#L1
[E-license]: https://github.com/a-pru/emp/blob/149671a6b8f85164152fa42f9ceb087753bb5fa0/LICENSE
[E-model]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/emp/emp.py#L118-L205
[E-paper]: https://arxiv.org/html/2409.16154v1
[E-readme]: https://github.com/a-pru/emp/blob/149671a6b8f85164152fa42f9ceb087753bb5fa0/README.md
[E-wrap]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/emp/trainer_forecast.py#L101-L120
[F-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/forecast.yaml#L14-L32
[F-commit]: https://github.com/jchengai/forecast-mae/commit/cb86ea92601d23a8af7713389e9fb78d7e546a65
[F-data]: https://github.com/jchengai/forecast-mae/blob/cb86ea92601d23a8af7713389e9fb78d7e546a65/src/datamodule/av2_extractor.py#L16-L137
[F-dec]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/fmae/layers/multimodal_decoder.py#L1
[F-mae-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/MAE.yaml#L14-L31
[F-model]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/fmae/model_forecast.py#L85-L146
[F-paper]: https://arxiv.org/html/2308.09882v1
[F-readme]: https://github.com/jchengai/forecast-mae/blob/cb86ea92601d23a8af7713389e9fb78d7e546a65/README.md
[F-tree]: https://github.com/jchengai/forecast-mae/tree/cb86ea92601d23a8af7713389e9fb78d7e546a65
[F-wrap]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/fmae/trainer_forecast.py#L90-L104
[H-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/SHARP.yaml#L1
[H-commit]: https://github.com/a-pru/sharp/commit/574bf4cc241b7628d0917e947d697523b5296f26
[H-data]: https://github.com/a-pru/sharp/blob/574bf4cc241b7628d0917e947d697523b5296f26/src/datamodules/av2_dataset.py#L12-L142
[H-license]: https://github.com/a-pru/sharp/blob/574bf4cc241b7628d0917e947d697523b5296f26/LICENSE
[H-model]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/sharp/sharp.py#L312-L350
[H-paper]: https://arxiv.org/html/2603.28091v1
[H-readme]: https://github.com/a-pru/sharp/blob/574bf4cc241b7628d0917e947d697523b5296f26/README.md
[H-wrap]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/sharp/pl_modules.py#L197-L213
[M-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/MTR.yaml#L1-L64
[M-commit]: https://github.com/sshaoshuai/MTR/commit/a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3
[M-license]: https://github.com/sshaoshuai/MTR/blob/a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3/LICENSE
[M-model]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/mtr/MTR.py#L83-L657
[M-native]: https://github.com/sshaoshuai/MTR/blob/a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3/mtr/datasets/waymo/waymo_dataset.py#L169-L208
[M-output]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/mtr/MTR.py#L780-L798
[M-paper]: https://arxiv.org/html/2209.13508v2
[M-readme]: https://github.com/sshaoshuai/MTR/blob/a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3/README.md
[M-releases]: https://github.com/sshaoshuai/MTR/releases
[M-train]: https://github.com/sshaoshuai/MTR/blob/a5ba7bdafa09a1a355cc34f8a895499a2b14ddb3/docs/TRAIN_EVAL.md#L1
[N-board]: https://www.nuscenes.org/prediction?externalData=all&mapData=all&modalities=Any
[N-plan]: https://www.nuscenes.org/
[N-tutorial]: https://www.nuscenes.org/tutorials/prediction_tutorial.html
[S-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/SEAM.yaml#L1
[S-commit]: https://github.com/a-pru/seam/commit/f46969ce28fdaba4041ccd1dbfca8ef19b6dc817
[S-data]: https://github.com/a-pru/seam/blob/f46969ce28fdaba4041ccd1dbfca8ef19b6dc817/src/datamodules/av2_dataset.py#L12-L149
[S-license]: https://github.com/a-pru/seam/blob/f46969ce28fdaba4041ccd1dbfca8ef19b6dc817/LICENSE
[S-model]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/seam/seam.py#L197-L358
[S-paper]: https://arxiv.org/html/2603.01864v1
[S-readme]: https://github.com/a-pru/seam/blob/f46969ce28fdaba4041ccd1dbfca8ef19b6dc817/README.md
[S-wrap]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/seam/pl_modules.py#L187-L204
[U-auto-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/autobot.yaml#L26
[U-commit]: https://github.com/vita-epfl/UniTraj/commit/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1
[U-convert]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/base_model/base_model.py#L429-L446
[U-license]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/LICENSE
[U-readme]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/README.md
[U-reg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/__init__.py#L1-L29
[U-select]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/datasets/base_dataset.py#L597-L643
[U-stream]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/models/base_model/base_model.py#L464-L723
[U-tree]: https://github.com/vita-epfl/UniTraj/tree/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1
[U-way-cfg]: https://github.com/vita-epfl/UniTraj/blob/0aa04994fd9bddbafec29c8c6d6a4c7e9f73e9d1/unitraj/configs/method/wayformer.yaml#L34
[W-board]: https://waymo.com/open/challenges/2024/motion-prediction/
[X-hptr]: https://github.com/zhejz/HPTR
[X-qcnet]: https://github.com/ZikangZhou/QCNet
[X-simpl]: https://github.com/HKUST-Aerial-Robotics/SIMPL
