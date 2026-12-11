【请在一个新的 Codex 会话中发送以下全部内容；不要与"第 2 步准备材料复审"共用同一个会话】

## 给 Codex 的说明

- 请由 GPT-6-astra 回答，推理强度尽量高（xhigh 或 max）。回复开头请写明实际使用的模型名称和推理强度。
- 这是一次独立咨询，目的是听到你自己的判断。请只依据下面"咨询正文"给出的信息作答。
- 如果需要核对正文中引用的登记原文，可以只读 `aris-handoff/config/preregistration.json`（SHA-256 `0fa062897fdfd933505f752da2fa477f4b3a55de3ed55aba5c1ad6bb6ae71524`）。
- 不要阅读仓库里的其他文件，特别是 `POST_20261109_STEP2_PREP_V1/` 目录下的草案和设计文档、`AMENDMENT_REQUEST.md` 中 2026-11-09 的条目，以及任何 `CONSULT_*` 目录。这些是作者自己的倾向或其他模型的回答，读了会影响你的独立判断。
- 不要修改任何文件，不要运行训练，不要连接服务器。
- 咨询正文与同时发给另一个模型的文本逐字相同（SHA-256 `5e1c7b01b3f300a87a6443893d89fc56263c3af5da03288f2a8973b85efdc9c5`），两边的回答会并列给用户比较。

---

## 咨询正文

# 咨询：诊断批次之后、正式训练网格之前的待决事项

你被请来就一个机器学习实验的几项待决事项提供独立建议。下面先给出研究背景、已登记的规则原文和截至目前的事实，最后列出问题。请根据你自己的判断回答，可以提出这里没有提到的做法，也可以指出问题本身提得不对或信息不足。

## 一、研究背景

这是一个开环自车轨迹预测研究（nuPlan 数据），合同 ID `SF-OBS-BOUNDARY-20261026-v1`。合同第 2 节的研究问题（原文）：

> 在同一个冻结轨迹 codec、同一未来轨迹总体和一致训练预算下，减少可见场景信息，是否使冻结 decoder 输出接口相对 raw waypoint 单输出模型的 ADE 优势发生符号反转？

- **三种观测条件 q：** full、ego_map、ego_only。
- **三种 head：**
  - raw_waypoint：直接回归 30×2 轨迹点；
  - output_only_frozen_D：回归 8 维 latent，经冻结的 codec decoder 解码；
  - joint_original：复现原版的联合损失，作为复现臂。
- **数据角色：** D0 训练，V0 验证与选择，A 和 B 为后续评估角色。B 是确证性测试集，目前尚未打开。
- **确证性检验（原文）：**
  - "intersection-union: Delta_full two-sided 95% interval entirely below 0 AND Delta_ego_only interval entirely above 0"
  - "indeterminate: everything else, including intervals crossing 0, seed disagreement, non-finite predictions above 1%, or failed required jobs"

## 二、已登记的规则（预注册原文，英文）

- **学习率网格：** `"learning_rates": {"raw_waypoint": [0.0001, 0.0003, 0.001], "output_only_frozen_D": [0.0001, 0.0003, 0.001], "joint_original": [0.0003]}`
- **等预算：** "both main arms run the same number of trials (3 learning rates x 3 seeds) with the same update count U; every trial, failed or not, counts against the budget"
- **学习率选择：** "for each (q, head, codec) choose the learning rate with the lowest mean V0 record-weighted ADE over the three seeds; all seeds use that learning rate in the primary analysis"
- **敏感性规则 2：**
  - pairs："each output_only learning-rate run (its own best V0 checkpoint) paired with the V0-selected raw run, scored on B; inference only, never selection"
  - rule_2a："if any output_only learning rate gives a Delta_ego_only point estimate <= 0, C1 cannot be limited_support; if that interval lies entirely below 0, C1 is not_supported"
  - rule_2b："the reversal pattern (Delta_full < 0 and Delta_ego_only > 0 point estimates) must hold for at least 2 learning rates of the grid actually run"
- **预算回退顺序：** "drop codec-2" → "shrink both main-arm grids to [3e-4, 1e-3]" → "otherwise do not start and ask the user for more budget; never reduce seeds or cut U below convergence"；时机："every fallback step is applied only before any confirmatory training starts"
- **codec 设计：**
  - "codec-1: primary; all three heads, all q, all seeds and learning rates"
  - "codec-2: robustness replication (different training seed); output_only_frozen_D only, 3 q x 3 seeds, at the learning rate selected for codec-1 on V0; raw runs reused"
- **种子：** [1001, 1002, 1003]，"the same seed is used by all heads of a q and codec"
- **优化：** AdamW weight_decay 1e-4、eps 1e-4；"OneCycleLR with max_lr equal to the grid learning rate"；gradient clip 5.0；fp32；batch 32。
- **非有限处理（摘要）：** loss 非有限、梯度元素非有限都直接停止该 run（FAIL_STOP）。只有在梯度元素全部有限、而 FP32 总范数溢出时，才改用 FP64 计算范数并缩放到 5。
- **验证与失败：** "V0 evaluation every U/20 updates; checkpoint with the lowest V0 record-weighted ADE (earliest on ties); after every scheduled evaluation the curve to date and that checkpoint are persisted atomically; a run that later fails keeps its last committed prefix as CALIBRATION_PREFIX_ONLY, which is never promoted to a training product and never enters formal learning-rate selection or B scoring; every failed trial still counts against the budget"
- **U 规则：** "identical for all arms; H = 19,200 calibration updates with V0 every 960; candidates t_k = 960k for k in {4, 8, 12, 16, 20}; t_k qualifies only if both A4 calibration runs have a certified complete V0 prefix through t_k and each improves V0 ADE by less than 1% from update 0.75 t_k to t_k, i.e. (ADE(0.75 t_k) - ADE(t_k)) / ADE(0.75 t_k) < 0.01; U is the smallest qualifying t_k within the stage-2 budget; no interpolation, extrapolation, or failure step as U; a negative improvement satisfies the rule but is disclosed and is not evidence of convergence; any later failure is disclosed; if no t_k qualifies, U is undetermined"
- **算力规则：** "After calibration, report estimated full-grid wall-clock days from measured runtimes, with shared-use effects and assumptions; obtain one user confirmation of the estimate/scale before the grid. No total GPU-hour cap. Every batch and every server operation still requires separate explicit approval."
- **重试：** "1, infrastructure failures only (OOM, disconnect), never because of results"

## 三、用户已作的相关决定（原话）

- 2026-11-03，关于规模："按目前的路线来吧，不做任何缩减，已保证实验结果和结论的支撑力"。即保留 codec-2 和完整的三点网格，不启用预算回退。
- 2026-11-08，诊断批次中最终选中候选的 seed 1001 raw 与 seed 1001 output_only 两条运行，事先登记为 A4 校准运行，用于按 U 规则确定 U。
- 共享 GPU：与另一个长期训练任务共卡；底线是绝不中断别人的进程；每启动一条之前要求空闲显存不少于"上限 8,192 MiB + 2,048 MiB"。

## 四、截至目前的事实

1. **早先的三次失败**（q=full、raw、seed 1001、峰值 lr 3e-4、19,200 步，同一登记配置的不同实现版本）：
   - R1：第 14,676 步总范数溢出；
   - R2：从第 8,455 步起，98% 的步因溢出而梯度清零，第 9,560 步出现非有限梯度元素；
   - R3：恢复原版初始化并改用 FP64 缩放之后，第 5,934 步出现非有限梯度元素。
2. **稳定化诊断批次**（2026-11-08 修订，第 1 步）。候选定义原文：
   - **B（对照）：** 当前登记定义，峰值 3e-4。
   - **L：** "只把 OneCycle 的 `max_lr` 改为 1e-4。H、pct_start、β1 循环、初始化、dropout、eps、weight decay 和裁剪全部不变"。
   - **Q：** "峰值仍为 3e-4。只对 6 个主场景 encoder 自注意力加固定的 QK 归一化：对每个头的 Q 和 K 做非 affine 的 RMS 归一化……保留标准的 1/√d_h 缩放，不加可学习温度，先归一化再施加 mask。不改 roadgraph、decoder、Fourier 或 dropout"。实现中的 eps 为 1e-6。
   - **范围：** q=full，raw 与 output_only，种子 1001–1003，每条 19,200 步，共 18 条。
   - **事先冻结的门槛（第 3.4 节原文摘要）：**
     - 数值门：跑完 19,200 步，全部有限，零清零、零溢出回退，所有种子和两臂都必须满足；
     - 学习门：末尾 5 个 V0 点的中位数优于第 0 步；第 3,840 步之后，连续两个 V0 点超过此前最佳的 3 倍记为不通过；
     - 选择：不按 head 差值来选；"L 和 Q 都通过时，选改动更少的 L；都不通过：停止，向用户报告，不自动增加候选"；
     - 措辞："3 个种子全部通过，只能称为'通过预定的工程筛选'"。
3. **诊断批次目前的结果（未经 readback 正式验收，来自运行中的只读监控）：**

   | run | 结果 | 最佳 V0 ADE（米，步） |
   |---|---|---|
   | B raw 1001 | 第 10,570 步非有限梯度 | 0.454（7,680） |
   | B raw 1002 | 第 7,517 步非有限梯度 | 0.377（6,720） |
   | B raw 1003 | 第 7,739 步非有限梯度 | 0.515（5,760） |
   | B output_only 1001 | 第 7,973 步非有限梯度 | 0.405（5,760） |
   | B output_only 1002 | 第 9,574 步非有限梯度 | 0.387（7,680） |
   | B output_only 1003 | 运行中 | — |
   | L 和 Q 共 12 条 | 尚未开始 | — |

   - 非有限梯度出现在：roadgraph 编码器第 0 层自注意力（in_proj、out_proj）及其前馈层和归一化层、roadgraph.projection、projection2，以及主 encoder 第 0 块的自注意力。
   - B raw 1001 失败前：注意力 logit 的最大绝对值约为 44，最小注意力熵约为 7e-8。
   - 早先一次运行中观察到的 4.4e4 logit 属于 roadgraph。
4. **诊断覆盖范围：** 只有 q=full 的 raw 与 output_only。joint_original，以及 ego_map、ego_only 的任何 head，在任何学习率下都还没有稳定性证据。joint_original 从未运行过。
5. **计算条件：**
   - 单张共享 RTX 5090；其他用户长期占用显存和算力。
   - 我们的一条 run 在拿到 GPU 时约 0.17–0.33 s/步，加载约 5–15 分钟，跑满 19,200 步约 1–1.5 小时；等待别人释放显存的时间无法预测。
   - 同时最多能放 2–3 条。
   - 每条 run 的服务器存储预留约 480 MiB，其中包括诊断记录器的上限。
   - 诊断批次的单批上限是用户为该批次定的：时间窗 72 小时、存储 10 GiB。
6. **正式网格规模（按登记设计）：**
   - 主两臂：3 q × 2 head × 3 LR × 3 种子 = 54 条；
   - joint_original：3 q × 1 LR × 3 种子 = 9 条；
   - codec-2 output_only：3 q × 3 种子 = 9 条；
   - 共 72 条，另加 codec-2 训练一次。
7. **诊断记录器（训练器 v6）：**
   - 每步记录 loss、实际 lr、β1 和 batch 的记录 ID；每 100 步以及异常时记录注意力、梯度和 Adam 统计；每 960 步存一次滚动完整状态，失败时再存一次。
   - 测试证明，开不开记录器，同一 seed 的训练轨迹逐位一致。
   - 一条失败于约 7,500 步的 run，记录文件约 3 MB 加 7.5 MB，快照各约 89 MB。
   - A4 校准运行开着记录器。

## 五、问题

批次中 L 和 Q 的结果还没有出来。以下问题请按"假如选出的是 L"和"假如选出的是 Q"分别考虑（适用时）。

1. 正式网格中主两臂（raw_waypoint、output_only_frozen_D）的学习率网格应如何确定？joint_original 的单点学习率呢？
2. 诊断没有覆盖 joint_original、ego_map 和 ego_only。在正式网格开跑之前，这一点应当怎样处理？
3. 登记的学习率选择规则（三个种子的 V0 平均）与"失败前缀不进入正式学习率选择"放在一起时，如果某个 (q, head, codec, LR) 有一个或多个种子失败，学习率选择应当怎样进行？
4. 正式网格的 run 是否继续使用诊断记录器？记录文件和快照应当怎样保存、是否需要取回本地？
5. 72 条 run 加一次 codec-2 训练，在上述计算条件下应当怎样组织（分批、顺序、并行、上限）？
6. 如果 L 和 Q 都没有通过第 3.4 节的门槛，你认为下一步应当是什么？
7. 你认为在正式网格开始之前，还有哪些需要决定或检查、而上面没有提到的事项？

对每一项，请给出你的建议、理由、风险，以及它对结论可解释性（特别是确证性检验和敏感性规则 2a/2b）的影响。凡是需要改变已登记规则的建议，请明确标出。
