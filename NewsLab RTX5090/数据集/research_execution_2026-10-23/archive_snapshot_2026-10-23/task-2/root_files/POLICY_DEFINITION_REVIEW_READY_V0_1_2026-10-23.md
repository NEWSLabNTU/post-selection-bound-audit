# 策略定义审阅稿 V0.1

**REVIEW_READY_NOT_FROZEN｜2026-10-23**

本稿仅把现有 Q2 排序器与两个新候选操作化为可审阅定义；不授权训练、调参、confirmation 或修改既有 family。`G_direct-MSE` 与 `SR-error` 是本轮新增候选，不冒称已登记或已由新 Wayformer/AutoBot 验证。

## 一、三者共同边界

对固定模型、checkpoint、K 和窗口，按模型冻结 native distance order 得到候选池。仅当 `N>K` 时枚举 one-swap：`o=0,…,K-1`，`i=K,…,N-1`；action index 按 o-major、i-minor 排列，即 `a=o(N-K)+(i-K)`。动作替换后保持恰好 K 个唯一 agent。`N<=K` 为结构 no-op，不制造候选。

所有候选只读取决策时已有的历史、地图、agent 类型/有效性及 S0 排名，不读取未来真值、真实误差、oracle 动作或同一评估日其他窗口标签。监督标签只在训练折生成。主误差使用同一模型、同一窗口、同一 ego 目标及冻结 `+0.1…+3.0s` 30 个10 Hz评分帧；S0与各动作必须使用相同有效帧 mask，不得因动作改变评分人口。负 gain/负 response 完整保留。

共同动作规则为：每个合法动作得到一个标量 score；仅当 `max(score)>0` 时执行最高分 swap，否则 no-op。严格相等时取冻结 action order 中最早者。三个种子 `20261006/20261007/20261008` 分别训练、分别产生动作和损失，最终按现协议平均三 seed 损失；不平均 score 形成集成动作，不挑最佳 seed。

## 二、既有事实：原 Q2 排序器参考基线

原 Q2 `P_swap` 已实现但仅在旧 SF/WF 探索链运行，不能当作新 WF/AutoBot 已验证策略。

- 特征：`shared120 + future16 pair = 184D`。`shared120` 的构造见 `upstream/features.py:18–45`：5D rank/count、64D成对 history16、19D池/ego上下文、32D成对当前状态；`build184` 在 `48–53` 加入64D frozen-future描述。文件 SHA256 `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988`。
- 模型：`LayerNorm(184)→Linear(64)→SiLU→Linear(32)→SiLU→Linear(1)`，见 `upstream/shared_ranker.py:3–13`，SHA256 `c3b9b5155ecb83f30046ab175015247c1f201fbc7745a6d4b212c05c08c21819`。
- 标签与损失：真实动作 gain `J0-Ja`；对 `|gain|>1e-5` 做正负 BCE，并在每窗口抽512动作对做 RankNet，总损失 `2×BCE+RankNet`，见 `train_select.py:64–82`，SHA256 `9a20d4d2679c6135ad7b9512a81d260ba8d1a63d24c30fdb2bb33a4b379b1b7e`。
- score 只支持正负判别与排序，不是校准的米制 gain。其已测试价值不能因这一点被丢弃；它保留为“已实现的候选参考基线”。是否纳入新的确认 family 尚待审，不能在本稿中自动增加或删除既有 family。

## 三、本轮新增候选 A：`G_direct-MSE`

输入为每个合法 one-swap 的 **120D history-only** 特征，先不移植旧 future16。网络主体沿用 Q2 宽度：

`LayerNorm(120)→Linear(120,64)→SiLU→Linear(64,32)→SiLU→Linear(32,1)`。

监督目标为该动作的原始米制 gain：

`g_a = J(S0)-J(a)`，

其中 J 是30个共同评分帧上的 ego Top-1 ADE。训练损失固定候选为纯 MSE，但权重顺序必须明确：先在每个训练窗口内对全部合法动作等权平均 `mean_a((ĝ_a-g_a)^2)`，再对训练窗口等权平均；不把动作多的窗口赋予更高权重，也不在训练损失中改用日等权。不加 BCE、RankNet、Huber 或事后权重。输出 `ĝ_a` 直接作为动作 score。正式评估仍沿用既有 window→recording→vehicle-day 等权层次，不与训练抽样权重混用。

该定义使“direct gain”具有明确米制含义，但它是本轮新增操作化；Q2 未验证纯 MSE 的充分性。

## 四、本轮新增候选 B：`SR-error`

本稿明确把它命名为 **SR-error**，区别于“直接预测轨迹位移”的旧概念。输入使用与 `G_direct-MSE` 完全相同的120D特征；网络主体相同，但输出头为30维：

`LayerNorm(120)→Linear(120,64)→SiLU→Linear(64,32)→SiLU→Linear(32,30)`。

对动作 a 和共同评分时刻 t，监督对象为逐时刻 signed error response：

`r_a(t)=error_S0(t)-error_a(t)`。

本候选的闭合前提是：进入该策略训练与评估人口的窗口，其共同30个评分时刻对S0及全部合法动作均有效。该资格条件必须由正式数据规则和真实路径核对；若不能确保，本候选定义阻塞，不能通过逐样本读取未来mask改变score或人口。满足该前提时，训练损失依次为：每动作固定30时刻的分量MSE等权平均，再在窗口内对全部合法动作等权平均，最后对训练窗口等权平均。训练不改用日等权；正式评估仍使用既有聚合层次。推理动作 score 始终为预测30分量的固定算术均值，不访问未来mask：

`score_a = mean_t r̂_a(t)`。

在共同30帧全部有效且帧等权的条件下，真实 `mean_t r_a(t)=J(S0)-J(a)`，因此它与原始 gain 的聚合目标等价。两候选的网络主体相同，但一维与30维输出头容量不同，必须在报告中披露。该分解不增加决策信息，也不是新理论或因果机制证明；它用于比较两种监督操作化的有限样本表现。

## 五、训练与公平比较纪律

开发阶段按 vehicle-day grouped 5-fold 交叉拟合；同一天所有 recording/window 必须在同一折。特征生成、任何 normalizer、模型拟合、阈值/校准和checkpoint选择都只能读取训练折；留出折只用于锁定规则下的评估。B线在开发 full 的40天、146 recordings 上按已锁定配置最终拟合，confirmation 不参与拟合、标准化、early-stop、阈值或种子选择。

三种方法必须使用相同窗口、合法动作身份、120D公共字段（原Q2参考基线若保留184D，须明确它并非同输入容量对照）、30帧标签、训练抽样权重和模型选择预算。不得以开发真实 `U>0` 作为准入条件，也不得为获得正收益临时扩大搜索。

Q2 的 AdamW `lr=.001`、`WD=.0001`、clip5、steps `{50,100,250,500,1000}` 和512 pair draws只能作为历史起点，见 `q2_rules.py:16–20`（SHA256 `bcef7998a2e92827c3802e7f78e05b81833d318910ef16d424adff9d375ed769`）及 `train_select.py:84–117`；它们未证明新模型训练充分。正式训练前须锁定有限预算、候选空间、选择单位和tie规则，并保存完整试验记录。

## 六、最少未闭合项

1. **特征绑定**：把120D每一列绑定到实际 WF/AutoBot 输入字段、单位、坐标系、有效 mask、候选排序和代码版本；完成真实路径手算/回放测试。旧 future16 暂不移植。
2. **训练预算**：依据真实开发样本暴露，预登记有限 optimizer/checkpoint 候选与选择规则；验证完整 loss、动作身份和 no-op 回放，不以 `U>0` 调预算。
3. **family 选择**：正式决定原Q2排序器、`G_direct-MSE`、`SR-error` 哪些进入确认 family，以及相应多重性层级；本稿不自动扩大或删改既有 family。

## 2026-10-23 修订说明（本节优先于上文冲突表述；仍为 REVIEW_READY_NOT_FROZEN）

### 弃权阈值：由 grouped OOF 单轮选择，不固定为零

上文把 `max(score)>0` 写成共同最终规则，现撤回。每个候选的执行规则改为：给定预先登记的阈值 `tau`，仅当 `max_a score_a > tau` 时执行最高分 one-swap，否则 no-op；最高分并列仍按冻结 action order 决定。`tau=0` 必须是有限候选集成员，但不是自动胜出的最终阈值。

在读取 grouped OOF 结果前，须分别为原 Q2 排序器、`G_direct-MSE`、`SR-error` 冻结：（1）有限网格的基数；（2）分位点概率列表或等价的确定性生成规则；（3）选择准则；（4）完整 tie-break。最小合理候选是：每个候选、模型、seed/checkpoint 仅用该 OOF 折的训练部分 score 分布生成阈值，采用预先固定的一组分位点并显式并入 `0`，去重规则固定；验证折的标签既不生成阈值也不拟合 normalizer。三种候选使用同一生成程序、同一 OOF 聚合与选择准则，但由于 score 单位分别为未校准排序分、米制 gain、逐时误差响应均值，不共享同一组数值阈值。具体网格基数和分位点列表尚未批准，不能在看到 OOF 后补写。

候选选择准则应在训练前绑定到既有开发目标（同人口、同 vehicle-day grouped OOF 聚合）；若主准则完全并列，依次选择动作率较低者、较高阈值者，再按预登记的候选顺序决定。每个阈值的生成输入摘要、实际数值、覆盖窗口、动作率、损失/收益、缺失与失败均须完整保留，禁止只保存胜者。grouped OOF 已参与阈值和 checkpoint/model 选择，因此胜者的 OOF 分数只是开发期选择证据，不是完全无偏的泛化估计；独立 B confirmation 保留且不得反向调参。不新增校准网络，也不开放连续阈值搜索。

### `future16` 的实际来源与保留边界

`future16` 不因名称含 future 而自动判为标签泄漏，也不因协议允许冻结辅助特征而自动安全。旧 Q2 的静态调用链为：`upstream/data.py:35-43,63-65,118-123`（SHA256 `ac7fe27e597653badbbb518ac6fc88757c44d29a04c878f9299d76dc220213fb`）加载 `teacher_manifest.json` 的 5 个冻结 motion donor；每个窗口、每个 outer fold 构造只含 `pool/ego/present/history_times/ego_present/skill_eligible` 的 `obs`，显式断言 labels 不在输入，调用 `predict(donors[f], obs)` 后再以 `future_features` 和 `build184` 生成并缓存 `features{f}.npz`。因此旧缓存生成成本是每窗口每折一次 donor 前向（5 折即 5 次）；后续 selector 读取缓存本身不再调用 donor。`upstream/train.py:95` 记录固定 external donor 与 outer-test labels 未访问；`timing.py:35-55` 则表明未预缓存的推理计时会实际调用 donor，这项额外辅助模型成本必须计入全管线延迟。

`upstream/teacher_manifest.json` 把 5 个 donor 绑定到 `/root/autodl-tmp/selector_selection_conditioned_v1/motion80/{0..4}.pt`、各自 SHA256 及训练 scene/recording；`upstream/common.py:29-33`（SHA256 `26b85d4dae7644e59417b4410dc7c93b106949be9739fa37ca107a7fe9370560`）再绑定 frozen motion protocol、VAE/z 资产与哈希。`upstream/features.py:48-53`（SHA256 `f34ca78667d2ab7ad9a08e4f7bec64a39e5b9cf5d09df855f44e753b951f7988`）只验证 descriptor 为 `(N,16)` 并拼成 184D；本地快照未含 `legacy_core.py/future_features` 的实现，故 16 维精确定义、预测时域及其所有数据依赖尚不能静态闭合。

结论是保留 184D frozen-auxiliary 变体为待审候选，而非默认删除或默认纳入。正式复用前必须核对 donor 训练身份与新 development/confirmation 划分是否隔离、补齐 `future_features` 与 motion protocol 的源码审计、明确新 vehicle-day folds 到 donor 的映射，并把缓存生成或在线 donor 前向计入时延和资源账。120D history-only 仍是无需该额外依赖的候选，但不能据此宣称科学上必然优于 184D。

### `is_sdc_route` 的本机静态证据边界

在本机 vendored UniTraj 源码树中，对 `.py/.yaml/.yml` 的有限搜索未发现 `is_sdc_route`。`unitraj/datasets/base_dataset.py`（SHA256 `baddda02d5e6082d139b5b40b1a9fd67a9dc01f61f828febfcfc84c1e4c69b24`）的预处理在 `152-156` 行读取 `dynamic_map_states/tracks/map_features`，`199-280` 行从 map feature 消费 `type`、可选 speed limit/相邻边界和 polyline 坐标，`405-414` 行进入地图处理，`get_map_data`（约 `708` 行起）做坐标变换与裁剪；这些静态路径没有直接读取或按 `is_sdc_route` 过滤。该证据只说明此 vendored loader 的可见路径未消费该字段，不保证上游 converter/builder 在空 route 时成功，也不排除未回取的动态导入或服务器版本差异。

### 未闭合项更新

除原三项外，正式锁定前还必须完成阈值网格/选择准则的数值登记与审阅、184D 辅助预测器的数据边界和真实调用成本核验。以上均为候选定义修订，不表示 family、阈值或 future16 已冻结。
