# SkillFormer 项目事实输入简报（中文、静态源码版）

**用途：** 仅为 ResearchStudio Idea Spark 提供项目事实输入；不是研究提案、文献比较、实验结果或已有其他工作的审查。

**固定来源：** [YatmingLuk/Real-Skillformer-Master @ `f963a8d0d3bbb6aedde789d05acf1799cce59702`](https://github.com/YatmingLuk/Real-Skillformer-Master/tree/f963a8d0d3bbb6aedde789d05acf1799cce59702)。检查日期 2026-10-24。只读取授权的有限源码快照；未读取其他项目、主线方案或评审。未运行仓库代码、未安装依赖、未访问数据集/缓存/权重/结果产物。本简报不复制本地个人路径、邮箱或完整源码。证据索引见 `work/code_evidence.json`。

**证据标记：**【代码事实】指固定版本中可静态定位的实现，不保证成功运行；【作者声称】指 README/注释观点，未经复现；【推断】指基于明确源码路径的审慎解释，而非测量结果。下述数值超参数均为源码默认值，不能替代真实训练配置和 checkpoint provenance。

## 1. 实际任务边界

【代码事实】本项目从 NuPlan 场景中的自车/周边参与者历史与当前道路环境，回归**单个连续 8 维 trajectory-VAE latent**，经冻结 VAE decoder 生成**一条未来自车局部坐标轨迹 `[30,2]`**。主模型没有多个候选模式、模式概率或推理时从高斯分布采样的实现。这里的 skill 是学习到的连续轨迹表示，不是已验证的离散行为词典。[Wayformer/wayformer.py:36–49](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L49)；[Wayformer/wayformer.py:83–92](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L83-L92)；[Wayformer/utils.py:498–574](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L498-L574)

【作者声称】README 将模型称为 “Single-mode Skill Regression”、direct skill-only supervision，并列出验证指标、按场景表现和潜变量语义。现实现的训练目标与其中部分描述不同，见第 6 节。不能把这些指标作为本次已获得的实验事实。[README.md:1–4](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L1-L4)；[README.md:53–58](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L53-L58)；[README.md:98–120](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L98-L120)；[README.md:125–162](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L125-L162)

## 2. 输入、时间轴与坐标

- **历史窗口：** 默认 `PAST_TIME_HORIZON=2` 秒、`NUM_PAST_POSES=20`；**预测窗口：** 默认未来 3 秒、30 点，名义 10Hz。调用历史 API 时请求过去 20 点；所读函数不显式追加当前帧。当前 iteration 的自车 pose 用于局部坐标锚点，交通灯状态取当前 iteration。精确端点时间应以 API 返回时间戳为准，不应仅凭注释声称 “20 past + 1 now”。[Wayformer/wayformer_config.py:100–144](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L100-L144)；[Wayformer/wayformer_config.py:161–167](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L161-L167)；[Wayformer/wayformer_config.py:194–212](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L194-L212)；[Wayformer/wf_dataset.py:100–125](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L100-L125)；[Wayformer/wf_dataset.py:171–213](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L171-L213)
- **`agents`：** 单样本形状 `[1+M,20,9]`，`M≤19`。第一项为 ego，后续为历史参与者；邻居按轨迹在当前 ego 原点下的**历史最小距离**排序，不是按未来风险排序。helper 先限制至最多 100 个 track，并按首末时间戳条件筛选，再由 dataset 截至 19 个。[Wayformer/utils.py:217–265](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L217-L265)；[Wayformer/wf_dataset.py:88–98](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L88-L98)；[Wayformer/wf_dataset.py:204–213](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L204-L213)
- **每步特征：** 邻居 9 维为 `(x,y,heading,speed_norm,track_id,pedestrian_flag,vehicle_flag,bicycle_flag,relative_time)`。ego 则为位置、航向、纵向速度/加速度、转向角、角速度、历史时间及预留位；它与邻居不是完全相同语义的 9 维。ego 专用分支读取前 8 维，而交互分支收到完整 `agents`（包括 ego）。[Wayformer/utils.py:162–214](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L162-L214)；[Wayformer/utils.py:663–681](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L663-L681)
- **`matrix`：** 主路径得到 `[R,20,32]` 道路折线段特征，`R≤60`，包含中心线、左右边界、交通灯等；RoadGraph 在折线内部做 attention、max pooling 和 32→256 投影。虽然配置/接口提到 route lanes、crosswalk，所读 helper 实际输出的折线循环针对 lane 与 lane connector，不能把所有配置名字当作已输入的独立 token 类型。[Wayformer/utils.py:82–115](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L82-L115)；[Wayformer/wf_dataset.py:126–169](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L126-L169)；[Wayformer/utils.py:316–338](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L316-L338)
- **`labels`：** 默认 `[30,3]`，未来自车 `(x,y,heading)`；主模型和 VAE 只监督 `[..., :2]`。它与 `agents/matrix` 同处当前 ego 锚定坐标系，平移后旋转 `-heading+π/2`。[Wayformer/wf_dataset.py:215–263](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L215-L263)；[Wayformer/utils.py:186–214](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L186-L214)；[Wayformer/wayformer.py:44–48](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L44-L48)；[Wayformer/wayformer.py:69–74](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L69-L74)

【推断】该旋转使当前自车朝向指向局部 `+y`。因此，不应不加校验地把 VAE 的 `y` 净位移命名为横向位移，见第 4 节。[Wayformer/wf_dataset.py:179–181](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L179-L181)；[Wayformer/utils.py:201–207](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L201-L207)；[train_VAE.py:233–238](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L233-L238)

## 3. 场景编码、latent 与轨迹解码张量

以下 `B` 是 batch，`R` 为道路数量，`A=1+M` 为传入 `agents` 数量，`S=R+A+1`；尾部额外 `1` 是专用 ego-history/state token。尺寸均按默认配置。

| 阶段 | 静态实现与主要张量 |
|---|---|
| 道路支路 | RoadGraph `[R,20,32]→[R,256]`，加道路位置编码，并沿 20 个历史时间位置复制。 |
| 交互支路 | 每个 agent 的9维历史线性投影为256维，加基于 `(x,y,heading)` 的 Fourier embedding；排列为 `[B,20,A,256]`。 |
| ego 支路 | 默认 `USE_HISTORY=False` 时调用 `StateAttnEncoder` 并沿时间复制；另一分支对8维历史投影并加位置编码。此次有限快照未含 `StateAttnEncoder` 的实现，不能据此证明其内部时序机制。 |
| EarlyFusion encoder | 拼接为 `[B,20,S,256]`；默认6个 temporal/spacial 交替 block（每个2-head、FFN512）；最后展平并 LayerNorm 得 `memory:[B,20S,256]`，mask `[B,20S]`。 |
| skill head | 单一可学习 query `[1,256]` 扩为 `[B,1,256]`；4层 TransformerDecoder 对 memory 做 attention；squeeze 成 `[B,256]`，Linear256→8，得到未标准化的 `z_pred:[B,8]`。 |
| VAE decoder | `Dφ(z_pred):[B,8]→[B,30,2]`，一场景仅一条轨迹；权重冻结。 |

编码与掩码证据：[Wayformer/utils.py:583–607](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L583-L607)；[Wayformer/utils.py:609–702](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L609-L702)；[Wayformer/utils.py:346–441](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L346-L441)；[Wayformer/wayformer_config.py:194–212](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L194-L212)。单 query/head/decode 证据：[Wayformer/wayformer.py:36–49](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L49)；[Wayformer/wayformer.py:83–92](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L83-L92)；[Wayformer/utils.py:498–574](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L498-L574)。冻结及初始化恢复证据：[Wayformer/utils.py:535–544](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L535-L544)；[Wayformer/utils.py:572–580](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L572-L580)；[Wayformer/wayformer.py:123–132](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L123-L132)。

## 4. VAE 本身：训练目标不等于 scene regressor 目标

【代码事实】预训练 VAE 与集成 `_TrajectoryVAE` 的默认 MLP 张量一致：

- `Y:[B,30,2] → flatten:[B,60] → 128 → 128 → 16`，拆为 `μ:[B,8]` 与 `logσ²:[B,8]`；中间层有 LayerNorm/ReLU。
- VAE 预训练前向采样 `z=μ+ε·exp(0.5logσ²)`；decoder 为 `8→128→128→60→[B,30,2]`。
- **scene 模型的监督目标只取 `μ_gt`，不是该随机 `z`，也不使用 `logσ²` 作为 scene loss 的目标。**

[train_VAE.py:279–366](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L279-L366)；[Wayformer/utils.py:443–495](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L443-L495)；[Wayformer/wayformer.py:36–49](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L49)；[Wayformer/wayformer.py:83–92](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L83-L92)

【代码事实】VAE 预训练目标为

`L_VAE = 10·MSE(D(z),Y) + 3·MSE(μ[:,:2],φ(Y)) + 0.2·L_J + 0.01·KL`。

`KL = -0.5/B · Σ(1 + logσ² − μ² − exp(logσ²))`。`L_J` 对随机选取的10个输出位置构造 decoder Jacobian；正交项屏蔽前两维，另对余下维度施加 sensitivity balance 和低敏感度惩罚。记录的 “best” 按训练 epoch 重建 loss 最小选择，所读训练函数未单独跑 holdout validation loop。[train_VAE.py:373–432](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L373-L432)；[train_VAE.py:515–554](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L515-L554)

`φ(Y)` 的真实运算是：①所有相邻采样点欧氏位移范数的均值；②`Y[-1,1]−Y[0,1]`；各自用所载轨迹集均值/标准差标准化，再裁剪至 `[-3,3]`。代码未将①除以 `Δt`，因此它是每步平均位移；②在本项目 `+y` 朝前约定下不能直接等同横向量。注释称它们 speed/lateral displacement 是作者命名，不能据此宣称维度已获得严格可解释物理语义。[train_VAE.py:207–238](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L207-L238)；[Wayformer/wf_dataset.py:179–181](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L179-L181)；[Wayformer/utils.py:201–207](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L201-L207)；[train_VAE.py:233–238](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L233-L238)

## 5. 训练未来监督与推理可用信息必须分开

**训练路径：**

`过去 agents + 当前锚定道路 matrix → Eθ → z_pred`；
`未来 ego labels[:,:,:2] → 冻结 VAE encoder → μ_gt`；
`z_pred → 冻结 VAE decoder → Y_pred`。

主模型实际目标为：

`L_skill = mean((z_pred−μ_gt)²)`；若 `use_z_norm=True`，则对二者都减相同 `z_mean` 并除 `max(z_std,1e−4)` 后取 MSE；
`L_traj = mean SmoothL1(Y_pred,Y_gt)`；
`L_total = L_skill + λ L_traj`，`λ=getattr(config,'traj_loss_weight',2.0)`。

配置 dataclass 的 `use_z_norm` 默认是 **False**；README 示例设为 True。`traj_loss_weight` 在该配置定义中未列出，因此这里只能确认代码 fallback=2.0，而不能确认某个外部训练实例曾用何值。[Wayformer/wayformer.py:21–29](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L21-L29)；[Wayformer/wayformer.py:51–81](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L51-L81)；[Wayformer/wayformer_config.py:100–144](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L100-L144)；[Wayformer/wayformer_config.py:161–167](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L161-L167)；[Wayformer/wayformer_config.py:194–212](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L194-L212)

**推理路径：** `predict_skill/regress_skill` 仅取 `agents` 与 `matrix`，再由 `predict` 调用固定 decoder；不调用 GT encoder、未来 `labels` 或未来邻车观测。训练映射虽同装 labels，不意味着预测分支消费 labels。[Wayformer/wayformer.py:36–49](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L36-L49)；[Wayformer/wayformer.py:83–92](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L83-L92)

【推断】权重冻结不等于禁止对 decoder 输入求导。主模型中的 `decoder.decode` 没有 `no_grad` 包裹，轨迹监督可通过固定 decoder 对 `z_pred`/场景编码器反传；此为计算图静态推断，未运行梯度测试。[Wayformer/wayformer.py:51–81](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L51-L81)；[Wayformer/utils.py:535–574](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L535-L574)

**数据划分注意项（不能跳成已证实泄漏结论）：** VAE 默认提取流程把 `train` 和 `val` 的未来轨迹汇入一个数组训练；dataset 的模式分支主要改变每类场景数，所读片段未显示显式互斥 token 划分。实际缓存、外部 filter 与 token 交集均未检查，故不能断言本次训练的确有重叠，也不能声称验证数据完全未用于表征预训练。[train_VAE.py:83–88](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L83-L88)；[train_VAE.py:125–174](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L125-L174)；[train_VAE.py:784–796](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L784-L796)；[Wayformer/wf_dataset.py:270–325](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wf_dataset.py#L270-L325)

## 6. README / 注释与实现的关键差异

| 项目 | 可以准确写入后续材料的表述 |
|---|---|
| “strictly skill-only，decode 只在预测/评估” | **与固定版本 forward 不符**：实际为 skill MSE + trajectory SmoothL1，训练调用 decode。应以实现描述当前基线，同时保留作者声称的来源区分。 |
| “normalized MSE” | 只有 `use_z_norm=True` 才成立；代码默认 False，README JSON 示例 True；真实训练配置未知。 |
| `train_skill_loss` / `val_skill_loss` 日志名 | 当前记录的是总联合 loss，不能用这个标签当作纯 skill loss 指标。 |
| README `minADE/minFDE` | 当前评估实现对单条输出计算 ADE/FDE，没有 best-of-K 的 min；miss 返回超阈值场景计数，聚合为 rate 的外部脚本未在此次范围核验。 |
| “10Hz closed-loop rolling” | 所读滚动脚本用记录 scenario 的每个 iteration 重建输入；未见预测反馈驱动下一时刻环境。准确称日志回放滚动预测，而不是已验证闭环驾驶系统。滚动间隔实际取 `scenario.database_interval × stride`。 |
| 8维 skill 对应独立驾驶行为、无latent collapse、版本提升 | 均为 README 作者报告/解释；未读权重、结果或重新实验，不能当作已验证能力。前两维 anchor 公式还需与坐标/单位核对。 |
| “冻结 decoder，但优化 decoder mapping” | 固定版本 scene 训练不更新 VAE 参数；若声称 decoder 权重改进，须另提供训练版本/权重来源，不能从本实现推出。 |

对应证据：[README.md:1–4](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L1-L4)；[README.md:53–58](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L53-L58)；[README.md:98–120](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L98-L120)；[README.md:125–162](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L125-L162)；[Wayformer/wayformer.py:21–29](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L21-L29)；[Wayformer/wayformer.py:51–81](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L51-L81)；[Wayformer/wayformer.py:140–165](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L140-L165)；[Wayformer/wayformer.py:187–197](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L187-L197)；[Wayformer/wayformer.py:257–282](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L257-L282)；[README.md:85–94](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/README.md#L85-L94)；[visualize_rolling_scene_video.py:263–309](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L263-L309)；[visualize_rolling_scene_video.py:1138–1164](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L1138-L1164)；[Wayformer/utils.py:535–544](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L535-L544)；[Wayformer/utils.py:572–580](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/utils.py#L572-L580)；[Wayformer/wayformer.py:123–132](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer.py#L123-L132)。

## 7. 已存在的分析模块：只记录代码能力，不记录成功结果

1. **滚动场景可视化。** 代码预留完整未来标签窗口，逐 iteration 重建 mapping；分别生成 GT posterior mean `μ_gt`、预测 `z_pred`、`D(μ_gt)`（标为 oracle/reconstruction）和 `D(z_pred)`。存在逐帧 latent 误差、oracle/prediction ADE/FDE、视频、时序图、CSV/NPZ 导出路径。`D(μ_gt)` 是使用真实未来的重建参考，不是部署可用预测器，也不是已证明的最优误差下界。未生成或检查这些产物。[visualize_rolling_scene_video.py:221–309](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L221-L309)；[visualize_rolling_scene_video.py:992–1045](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L992-L1045)；[visualize_rolling_scene_video.py:1198–1245](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/visualize_rolling_scene_video.py#L1198-L1245)
2. **候选选择偏差诊断。** `analysis/evaluate_candidate_bias.py` 的历史为2秒20帧，但使用**额外未来6秒60帧**构建离线 proximity reference，与主模型3秒预测 horizon 不同。未来距离相对**固定的当前 ego 原点**，不是与未来 ego 同时位置的碰撞距离。先保留未来观测覆盖率≥0.8的候选形成子集，`K=min(19,M_oracle)`；启发式 emerging set 满足未来最近距离<10m、历史最小距离−未来最小距离>1m、未来行程>5m。实现 Coverage@K、Overlap@K、Spearman、1000次随机参考和逐场景JSON。该诊断不在主模型推理路径内；不能称它证明了漏选率、交互因果关系或安全提升。[analysis/evaluate_candidate_bias.py:35–49](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/evaluate_candidate_bias.py#L35-L49)；[analysis/evaluate_candidate_bias.py:65–110](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/evaluate_candidate_bias.py#L65-L110)；[analysis/evaluate_candidate_bias.py:115–173](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/evaluate_candidate_bias.py#L115-L173)；[analysis/evaluate_candidate_bias.py:183–273](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/evaluate_candidate_bias.py#L183-L273)
3. **场景 token adapter。** `analysis/test_adapter.py` 包含按 token 查场景再调用 `data_processor(sc).build_mapping()` 的代码；打印 success 的源文本不等于测试已通过。[analysis/test_adapter.py:88–100](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/test_adapter.py#L88-L100)；[analysis/test_adapter.py:123–197](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/analysis/test_adapter.py#L123-L197)

## 8. 本次可确认的流程先后与未确认项

- **算法流程先后：** 从未来 ego 轨迹独立预训练 VAE → 冻结 VAE → 训练场景到 latent 的回归网络（当前为联合监督）→ 预测/离线评估/滚动可视化。
- **样本时间轴：** 过去约2秒输入 → 当前时刻 ego/map anchor → 未来3秒 ego 监督；独立候选诊断额外观察未来6秒。不能把诊断的未来观测挪作可部署输入。
- **训练计划（代码默认而非实际完成记录）：** VAE 训练函数默认400 epochs；主网络配置默认70 epochs；主训练按 `val_loss` 选 checkpoint，入口 seed 由当前时间派生。[train_wf.py:25–45](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L25-L45)；[train_wf.py:109–123](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_wf.py#L109-L123)；[Wayformer/wayformer_config.py:150–167](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/Wayformer/wayformer_config.py#L150-L167)；[train_VAE.py:439–449](https://github.com/YatmingLuk/Real-Skillformer-Master/blob/f963a8d0d3bbb6aedde789d05acf1799cce59702/train_VAE.py#L439-L449)。
- **历史时间线边界：** 本次只有固定提交源码，没有审查 commit 历史、实验日志、权重或运行记录，因此不宣称各版本何时完成、哪些实验成功、或代码与某个 checkpoint 完全相符。
- **未知项：** 实际训练/验证样本与互斥性，VAE/normalization统计的训练来源，checkpoint provenance，执行兼容性，精确数据时间戳端点，性能/鲁棒性/实时性/闭环安全性，latent语义稳定性。缺少证据不等于已发现失败。

**给下游的硬边界：** 可以把这些实现事实作为新想法的项目背景；不可把作者指标、源码函数存在、诊断输出格式或静态推断升级为本次已完成实验，也不可引入其他用户项目或已有主线比较。
