# 观测减少时冻结轨迹先验的适用边界

**ResearchStudio Idea Spark 研究提案｜SkillFormer 独立项目｜2026-10-24**

本方案要回答一个具体问题：**同一个冻结轨迹 decoder，在完整场景输入下可能帮助预测；当可见信息减少，它是否会反过来妨碍单条轨迹预测？** 研究重点不是再造一个预测网络，而是用受控对照检验这种优势反转，并检验“decoder 无法表达合适的条件折中轨迹”是否是可信解释。

**当前状态：未验证的研究提案。** 两份独立审查均要求有限修改；本版只实施了一次有界修订，尚未接受修订后独立复审。没有运行模型、训练、数据实验或官方 ResearchStudio runner、merger、validator；没有性能、新颖性或资源可行性通过结论。文献与源码事实、拟实现操作、待证伪预测在下文分别说明。

## 一 研究方案与核心判断

固定 SkillFormer 的轨迹编码器与 decoder，固定相同的一批未来轨迹，只改变模型能看到的场景信息。比较三种输入条件：完整输入、移除非自车参与者、只保留自车历史和当前坐标锚点。每种条件都在训练和测试时一致应用，不把测试时突然缺失输入造成的失配当成研究结论。

方案同时使用两层证据：

1. **条件单元诊断。** 用过去与当前输入构建分组，在独立校准日志中拟合每组的固定轨迹输出，再在独立测试日志上评分。这一层不训练场景预测器，避免把场景编码器训练差异直接解释为输出接口问题。
2. **原始输入验证。** 用相同场景骨干比较原联合损失模型、只用轨迹损失的冻结 decoder 模型，以及直接输出路点的模型；再把同一 raw 模型的输出投影回固定 decoder，比较投影前后实际轨迹。只有条件单元和原始输入证据方向一致，才支持主张。

**待检验的核心预测：** 冻结输出接口相对 raw 路点模型的 ADE 差，在完整输入下为负，在信息减少后转为正；高投影不匹配分组中，“解码后平均”带来的独立测试 ADE 恢复，应不能只由条件分散程度、单轨迹重建误差或求解器失败解释。所有方向目前都未知。

该主张只针对有限训练、固定数据总体下的开环单输出预测。它不是“受限输出集合的最优 Bayes 风险优于无限制集合”的命题，也不推断现实中的不可约不确定性、驾驶意图或闭环安全。

## 二 项目已有基础与不应重复申报的内容

固定源码版本为 [`f963a8d0d3bbb6aedde789d05acf1799cce59702`](https://github.com/YatmingLuk/Real-Skillformer-Master/tree/f963a8d0d3bbb6aedde789d05acf1799cce59702)。静态实现是场景 `agents/matrix` → 单个 8 维 latent → 冻结 VAE decoder → 一条 `[30,2]` 自车局部坐标轨迹；默认预测未来 3 秒。这里的 skill 是连续表示，不是已验证的离散行为词典。[预测接口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L49)、[解码接口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L498-L574)、[未来标签](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L215-L263)

现有主模型已经使用 latent MSE 加 decoded trajectory SmoothL1；`use_z_norm` 的源码默认值是 False，不能沿用 README 的“严格 latent-only”描述。VAE 预训练也已有 Jacobian 正则。因此，增加轨迹损失、简单 Jacobian 度量或正则，都不是本方案的创新。[现有损失](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L51-L81)、[配置默认值](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L161-L167)、[VAE 正则](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L373-L432)

仓库已包含重建与预测 ADE/FDE 的逐记录导出。再画一张重建误差与预测误差的关系图，不能单独构成贡献；`D(μ(Y))` 也不是部署时可用预测器，更不是已证明的误差下界。[现有导出路径](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L992-L1045)

## 三 创新点与公开先行研究差异

**可争取的贡献是经验发现，而不是新算法。** 若预先承诺的结果成立，可以形成：①同一 codec 在不同观测条件下的适用边界；②超出聚合 raw-versus-latent 比较的受控诊断证据；③对条件折中动作受限这一解释的有限、可反驳支持。若只完成分析代码，或只复现均值的平方损失恒等式，这些贡献并不成立。

| 公开先行研究 | 已经解决或占据的部分 | 本方案仍需建立的差异 |
|---|---|---|
| [LaPla，2026 预印本，§III-B](https://arxiv.org/html/2609.04070v1) | 冻结轨迹 codec、连续 latent 解码、无需辅助 latent-target loss 的输出端监督。 | 本方案不申报这些机制；拟检验同一 codec、相同未来总体下，信息减少是否导致单输出 ADE 优势反转。 |
| [WALT，2026 预印本，§III–IV](https://arxiv.org/html/2609.30436v1) | 语义与重建表征、冻结 tokenizer 生成，且已有 raw-waypoint 比较。 | 增量不是“再加 raw 基线”，而是配对观测条件、无场景回归器的条件动作实验，以及原始输入上的必要验证。 |
| [Auto-JEPA，2026 预印本](https://arxiv.org/html/2607.29031v1)；[CUAE，2024 版本](https://arxiv.org/html/2310.19944v2) | 前者通过检索与评分实例化轨迹；后者处理多模态分布及非线性传播。 | 本方案仍只评分一条轨迹，不声称审计了检索系统，也不把增加多模态输出当成解法。 |
| [Blau 与 Michaeli，The Perception-Distortion Tradeoff，CVPR 2018，所读扩展版 v4](https://arxiv.org/pdf/1711.06077v4) | 条件平均、输出有效性与失真之间的张力，以及观测恶化下的相关权衡，已有明确先例。 | 该文约束输出分布；这里约束某个固定轨迹 decoder 的输出范围。不同约束不自动意味着新颖，仍须得到任务特定的经验结果。 |
| [Freirich 等，NeurIPS 2021，§3.2](https://proceedings.neurips.cc/paper/2021/file/d77e68596c15c53c2a33ad143739902d-Paper.pdf) | MSE 相对条件均值的位移分解，以及 Wasserstein 分布约束下的输出插值。 | 这些结论不能替代 ADE 下的动作选择，也不能证明固定 decoder 排除了所需动作；本版因此明确加入 ADE 目标匹配对照。 |
| [Asim 等，ICML 2020，§2](https://proceedings.mlr.press/v119/asim20a/asim20a.pdf)；[Latent Space Oddity，ICLR 2018](https://arxiv.org/pdf/1710.11379v3) | 生成器表达误差、latent 反演和 decoder 诱导几何均属既有工具。 | 本方案不更换生成器来修复单信号重建，而是在个体重建保持不变时检验条件动作；数值反演不提供全局可达性证书。 |

以上差异只针对已读方法段落。检索并非系统综述，相关别名谱系仍有缺口；没有发现完全相同构造，不等于证明全世界不存在。近期工作出现，使固定接口的适用边界值得检验，但不提供本项目的效果证据。

## 四 具体机制与输入输出

### 4.1 固定对象与信息条件

记 `X` 为允许的 `agents/matrix` 输入，`Y∈ℝ^(H×2)` 为以米计的记录未来，`H=30`。`μ` 是固定 VAE 后验均值编码器，`D:ℝ⁸→ℝ^(H×2)` 是固定 decoder。输出始终是一条轨迹。

三个条件 `q` 依次提供完整输入、ego 加地图、仅 ego。移除通道必须同时阻断数值和 attention 访问；保留 ego 历史与当前坐标锚点。同一 codec、相同记录 ID、相同 `Y` 与时间坐标约定，保证重建参考不随 `q` 改变；这种不变性是设计检查，不是实验发现。

### 4.2 不读取未来的嵌套条件单元

只在设计日志上构建 `c_q(X)`：规范邻居次序、移除 track 等标识符，按有效性 mask 填充张量，用设计集统计量标准化连续量。先按 ego 特征分组，再在每组内按地图特征细分，最后按邻居特征细分；三个信息条件分别使用相应层级。

分组数 `K_E/K_M/K_N` 与最低校准占用量 `n_min`，只由测试前的占用量和**输入特征**聚类中心稳定性确定，不得按测试 ADE 选择。共同有效记录集合须在比较前冻结，并报告排除质量与场景数。这是人为粗化的条件任务，不等于原始连续输入任务，更不是为同一个真实场景采集到多个反事实未来。

### 4.3 原有四种动作与负对照

对校准日志 `A` 中每个保留单元 `c`，计算：

- `a_c = mean_A(Y | c)`：原始未来的均值轨迹。
- `b_c = mean_A(D(μ(Y)) | c)`：同一批未来先逐条重建，再在输出空间平均。
- `p_c = D(z_c)`：以 `‖D(z)−a_c‖²_F/H` 为目标，进行多起点数值拟合后得到的最好已达结果。
- `s_c = D(mean_A(μ(Y) | c))`：先平均 latent 再解码的 sham；它仍是 decoder 的单点输出。

负载变量为 `G_c = ‖p_c−a_c‖²_F/H`；同时记录 `V_c = mean_A ‖Y−a_c‖²_F/H` 和 `R_c = mean_A ‖D(μ(Y))−Y‖²_F/H`，单位均为平方米。`G_c` 只是有限校准样本和有限求解下的已达不匹配，不是 decoder 全局距离或不可约误差。

独立日志 `B` 上以 ADE 为主指标，FDE 和平方位移误差为次指标。分别报告 `a_c→p_c`、`a_c→b_c`、`p_c→b_c`。最后一项是**复合输出操作对照**：它既改变单次解码构造，也包含平均重建偏差 `b_c−a_c`。`b_c` 位于校准重建轨迹的凸包内，但不一定在 decoder 范围之外；仅控制标量 `V_c/R_c`，也不能消除重建偏差的方向。因此，`p_c→b_c` 的 ADE 改善不能单独证明“合适轨迹被 decoder 排除”。

### 4.4 本次有界修订明确增加的目标匹配对照

**这是审查 N2 要求的强化项，不是已经执行的新实验，也不替换原来四种动作。** 在相同单元、相同校准样本上定义 `L_c^ADE(v) = mean_A ADE(v,Y | c)`：

- `u_c`：不限制输出范围，最小化这一校准 ADE；对应逐时间点的几何中位数，而不是坐标均值。
- `v_c = D(z_c^ADE)`：只允许 decoder 输出，最小化完全相同的校准 ADE，保留“最好已达”而非全局最优的解释。

两者都只使用 `A` 拟合，并在相同 `B` 上评分。受限控制沿用原有单元起点池和求解稳定性检查；数值拟合未解决时标为 indeterminate。**如果排除解释只在平方均值投影下成立，在 ADE 目标匹配比较中不能得到支持，则不能保留该解释。** 即使这些对照方向吻合，也不自动升级为全局最优性或因果归因证明。

### 4.5 原始输入上的必要验证

三个 head 共用场景骨干、数据预算与配对 seed：

| arm | 训练目标 | 角色 |
|---|---|---|
| 原联合损失 | latent MSE 加 `λ_traj` 乘现有 trajectory SmoothL1，保留归一化与未归一化选项 | 复核当前项目，不替代主比较 |
| output-only frozen-D | 对 `D(h_q(X))` 使用 mean SmoothL1 | 主比较的受限输出 arm |
| raw waypoint | 对直接输出 `g_q(X)` 使用**完全相同设置与 reduction**的 mean SmoothL1 | 主比较的无限制输出 arm |

主比较两臂统一按验证日志的记录加权 ADE 选择 checkpoint 与超参数，记录等额搜索预算、各臂搜索网格、参数量及 FLOPs；共享骨干不等于容量或成本精确相等。原入口按 `val_loss` 选 checkpoint，不能不加修改地用于此公平比较。[现有选择逻辑](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L109-L123)

额外把 raw 预测 `r_i` 送入同一固定 decoder 的平方距离拟合。初始化只能来自 `μ(r_i)`、校准集全局 posterior mean 均值及预先固定的 Gaussian 起点，不能使用当前测试记录的 `Y_i` 或 `μ(Y_i)`。评分对象必须真的替换为投影轨迹，不能只附加一个 latent 误差标记。这仍是已达投影操作的效果，不是最优受限风险。

## 五 具体实现路径与验收检查

以下文件与函数均为**拟新增或拟修改**，本轮未创建或执行研究代码。现有入口只说明接入位置，不表示运行通过。

### S1 固定数据角色与来源

拟新增 `analysis/interface_protocol.py::make_log_splits`。输入授权日志元数据、配置和权重 hash；输出四类互斥日志清单、角色账本、公共记录集合及不重叠评估窗口策略。

| 清单 | 允许角色 | 禁止事项 |
|---|---|---|
| `D0` design | codec 拟合、native 训练、所有归一化统计；分组拟合只读其 `X` | 用其 `Y` 决定分组边界或挑选成功阈值 |
| `V0` solver-calibration | codec 选择、native 调参/选择、solver 调参；共享须登记预算 | 把共享验证角色称作彼此独立证据 |
| `A` calibration | 条件动作、校准起点统计 | codec/native 拟合或选择 |
| `B` test | 固定预测后的独立评分 | 任何拟合、调参、选择或当前未来初始化 |

验收：日志交集为空；权重、选择过程及 normalization 来源可追溯。无法确认现成 checkpoint 未接触 `A/B`，该 run 就不能标为本协议的留出验证。cross-fitting 交换 `A/B` 时，逐 fold 重拟合动作和校准统计，`D0/V0` 仍与二者分离。不能沿用默认合并 train/val 的 VAE 提取路径而忽略来源。[提取入口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L125-L174)

### S2 构建观测条件与单元

拟新增 `analysis/interface_observations.py::erase_channels`、`::fit_nested_cells`，接入现有 `data_processor(...).build_mapping()`。[adapter 入口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/test_adapter.py#L88-L100)

输入 `agents/matrix`、有效 mask 与 `D0`；输出各 `q` 的可用输入和 `cell_id`。验收：不读 labels；移除特征不可经数值、token 或 attention mask 泄漏；ego 历史和坐标不变；空地图/邻居输入行为需实测，不凭源码存在推定正确。[attention 接口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L609-L702)

### S3 拟合校准动作

拟新增 `analysis/conditional_interface.py::fit_cell_actions`，调用已有 VAE encoder/decode 接口。输入 `A`、单元 ID 和冻结 codec；输出 `a_c/b_c/s_c/u_c`、计数、`V_c/R_c`、平均重建偏差及必要缓存。所有轨迹输出均为 `[30,2]`，只用校准未来。[codec 接口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L443-L574)

验收：记录 ID、单位、时间戳和坐标一致；测试未来不进入缓存拟合；均值与 ADE 几何中位数不能混用；占用不足按预先固定规则处理，不事后保留成功单元。

### S4 求已达投影并保留失败

拟新增 `analysis/decoder_projection.py::project_trajectory`。输入单元目标 `a_c` 或 native raw 预测 `r_i`、固定 `D` 和求解设置；输出 `p_c/p_i`、latent、起点与迭代轨迹、稳定性及 indeterminate 标记。同模块增加 N2 的受限 ADE 拟合 `v_c`，不删除原平方目标。

冻结 `D` 参数，但允许对 `z` 求导。单元起点保留该单元全部 `n_c` 个校准 posterior means、它们的均值、`μ(a_c)` 和 `R` 个固定 Gaussian 起点；**`R` 只表示 Gaussian 数，单元总数是 `n_c+R+2`，native 是 `R+2`，均需记录去重后的实际数。** 比较一阶与拟牛顿优化族，在 `V0` 固定步长、迭代、容差及加大搜索的稳定性阶梯；不加人为 latent support box。

验收：当前测试未来从不进入 native 起点；受限 ADE 与原单元拟合使用相同起点池；更强求解器敏感的记录不用于排除归因；无全局最优证书的结果不命名为“表达下界”。

### S5 独立评分条件动作

拟新增 `analysis/interface_protocol.py::evaluate_cell_arms`。输入冻结的全部动作、`B` 和校准确定的 `G/V/R` 分层；输出 ADE/FDE/平方位移、三个原动作对照及 `v_c−u_c` 的 ADE 对照。

验收：各 arm 同记录、同权重；高低 `G` 分层只取校准 quantile，并在 `V/R` 分层内比较；同时输出连续关系、占用和排除量。`G` 全部并列、有效单元不足或求解均不确定时，检验无信息，不用测试结果打破平局。

### S6 训练原始输入对照

拟修改 `Wayformer/wayformer.py` 的 head 与损失分支，拟新增 `configs/interface_diagnostic.yaml`，未来以已有 `train_wf.py` 为训练入口。输入 `D0/V0`、`q`、固定 seed 列表与共同调参预算；输出各 arm 的冻结 checkpoint 和单轨迹预测。[head 与 forward](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L92)、[当前 seed 入口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L25-L45)

验收：落实第四节的相同输出损失和验证 ADE 选择；显式保留未归一化默认；所有选择在测试前结束；原 joint arm 不能替代 output-only 主比较。此步需要后续实验授权，本轮没有训练。

### S7 配对投影 native 输出

将 S6 raw 预测送入 S4，再在同一记录比较 raw 与投影轨迹。输入为预测路径与固定校准统计，输出为两条实际被评分的轨迹及逐记录差值。验收：投影前后场景编码器不变，输出先冻结再读 `Y`；单独的 learned encoder 差异不能充当接口排除证据。

### S8 导出风险与不确定性

拟新增 `analysis/report_interface_boundary.py`，复用现有指标和记录标识导出接口。输出 `q×arm` 风险、各条件对照、日志聚类不确定区间、排除质量和 solver-indeterminate 质量。[指标入口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L187-L197)、[导出入口](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L1198-L1245)

验收：估计量保持记录加权，重采样单位是完整日志，不悄悄换成“各日志均值的等权平均”；重叠窗口不冒充独立样本；共同总体上的重建参考一致。

### S9 按预先条件保留或否定主张

在独立日志、配对 seeds 和 codec checkpoint 复核中执行下一节的判定。输入是锁定的 S8 报告，输出只能是获得有限支持、未获支持或不确定，不能自动产出通过证书。验收不满足时保留负结果，不增加模块、改主指标或转向安全宣传挽救主张。

## 六 最小证伪设计与终止条件

“最小”指支持本主张不可缺少的证据集合，不是最便宜的单个图表。需同时保留三种观测条件、三个训练 head、独立校准条件动作、native 配对投影，以及 seed/codec 与 solver 稳定性检查。

**主比较：** `Δ_q = E_B[ADE(output-only frozen-D,Y)] − E_B[ADE(raw,Y)]`，总体是预先固定的公共有效记录。预测为完整观测 `Δ_q<0`，减少观测后 `Δ_q>0`。原 joint 模型只作复核。

**机制区分：** 在控制 `V_c/R_c` 后，高 `G_c` 应显示更大的独立测试 `ADE(p_c,Y)−ADE(b_c,Y)`；先平均 latent 再解码的 `s_c` 不应复现同样的选择性恢复。再检验 N2 增加的同目标 `u_c/v_c` 对照，避免把平方目标选错动作解释成 ADE 所需动作不可达。原始输入上的 raw 投影及 output-only-versus-raw 对比必须给出相符的观测依赖性。

**放弃中心正向结论的条件：**

- 未出现预先预测的 ADE 优势符号反转；
- 合理的 output-only 调参消除了反转，或现象只存在于单个调优配置；
- `G_c` 在 `V_c/R_c` 之外不能对应选择性 ADE 恢复，或 sham 复现了被宣称特异的恢复；
- 更强的反演求解消除了效应，或结论依赖未收敛投影；
- 结果仅出现于人工条件单元，无法在原始输入和配对投影中复现。

**仅撤回机制解释的条件：** 若排除解释仅由平方均值动作选择支撑，而非 ADE 目标匹配对照，则撤回“ADE 所需动作被排除”的解释；这项不足本身不自动否定已满足原有证据要求的实证优势反转结论。

无可用公共总体、权重来源不清或精度不足时，结论是不确定/不可执行，不是证实正向主张，也不必误报理论失败。不引入任意数值成功门槛，不通过无限调参救回结果。

## 七 资源与执行前提

**用户预算、GPU、数据许可和可用权重都未知。** 需要授权的 NuPlan 日志、来源可核验的兼容 codec/scene checkpoints，或后续明确授权训练它们。当前没有访问数据、权重、私人服务器或外部模型 API。

原候选的工程占位估计为：在数据和 codec 已可用时，条件动作/投影 pilot 约 **0.25–2 GPU-days**；包含完整 head、观测、seed/codec、solver 与调参的初步计划约 **12–40 GPU-days**，以单张 80GB 级设备为计量参照。这不是基准测试、硬件承诺或用户预算。**当前版本加入 ADE 匹配对照后尚未重估；不能断言仍落在原区间。**

执行前须登记 `N_logs/N_records`、分组占用、seed 数 `S`、codec 数 `C`、搜索数 `J`，并在获准后测量实际吞吐。训练成本按各 `q×head×seed×codec×trial` 的实际 run-hours 求和；投影成本必须包括 `n_c+R+2` 的单元起点、`R+2` 的 native 起点、两种优化族、步长试验和稳定性阶梯。受限 ADE 每次目标计算还需遍历该单元的校准样本，另加无限制几何中位数求解、缓存、CPU 与存储。

拟议实验不需要付费外部模型/API，相关调用预算为零；这不代表硬件、数据或人力成本为零。若真实预算只能支持 pilot，就交付明确标注的不完整证据，不能删除必要验证后仍称完成了全套证伪。

## 八 未解决风险与版本边界

- 条件单元可能偏向常见场景，稀有机动的样本不足不能靠更多重叠窗口弥补；人为粗化与原始输入是否一致仍待验证。
- 同一原始场景只有一条记录未来，分组估计不恢复其全部可能未来；条件均值或中位数也不保证物理有效或安全。
- decoder 反演和 ADE 拟合的数值可靠性未知；有限收敛检查不能证明整个 decoder 范围不可达。
- 掩码、坐标时间约定、数据独立性、checkpoint 来源和运行兼容性尚未实测。源码风险不等于已证实某次历史训练发生泄漏。
- 新颖性检索覆盖有限；新增目标匹配对照与本次修订后的证伪段落尚未接受独立复审。这里交付可审阅的方案，而非 experiment-ready 或论文录用判断。

本版对应 `work/final_candidate.json`；一次修订的目标与处置见 `work/revision_record.json`。T1–T5 限定解释、数据角色、native 起点、共享损失/选择和成本计数；N1 补入公开祖先；N2 显式强化目标匹配。原证伪段落在结构化记录中逐字保留后追加义务，原 `compute_budget` 逐字未改。框架依据为 [ResearchStudio 固定版本](https://github.com/microsoft/ResearchStudio/tree/063f10088af49909e1a4a7ea8d29efe19633f34e) 的 Idea Spark 提示文本应用，不冒称官方执行结果，也不比较用户的其他研究项目。
