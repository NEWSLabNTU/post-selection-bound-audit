# CL660 发送前审查：PACKET_MTR_DETERMINISM_r3.md

写于 2026-11-27，执行方（Claude Code 会话），依 `DISPATCH_CL660_PRESEND_REVIEW_AND_FABLE_CALL_r2.md`（sha256 1d63373c…）。
审查对象：`PACKET_MTR_DETERMINISM_r3.md` sha256 d3ed241032056680f663ff7e145a2ca54f85c47295e41bbb9eb539c3b5c65e53（审查前后各核一次，未改字节）。
范围：派发要求的两件事：倾向或引导，以及五个问题所需而缺的事实。本文不谈我对五个问题的看法。

VERDICT: REVISE

## 0 怎么查的

- 摘录忠实度：脚本 `records\check_excerpts_cl660.py`（sha256 466897e0…，运行前后相同）逐行比对第 6 节的摘录与源文件。结果：17 个源文件摘要前缀全部相同，170 行摘录全部与原文相同，没有截断（`records\check_excerpts_cl660_out.txt`）。所以问题不在摘录的字，在正文怎样转述摘录，以及缺了什么。
- 通读正文；按第 6 节点名逐个打开源文件，并打开 UniTraj `models/mtr` 下的文件核对代码事实。
- 四个只读子代理各自独立审查：两个看倾向，两个看缺漏。下面每条 MATERIAL 都由我本人在源文件上复核过；注明“子代理报告”的条目没有逐行复核。子代理的工具调用范围见 `records\agent_scope_cl660_out.txt`。

等级：**MATERIAL** 表示很可能改变回答，或回答者照包答不了；**MINOR** 表示应改，但单独不足以改变回答。

## 1 倾向与转述超出摘录

**S1 MATERIAL：F03 被当成 Wayformer 训练的双启动检查。**
- 原句（第 2 节）："The Wayformer plan carries the same test on stand-in labels before the real fit (F03)." 以及 "This rule is enforced in the AutoBot training entry (F02) and written into the Wayformer plan (F03)."
- 源文件：F03 L365 是计划 L355 起那一段“盲终拟合中断与重启”里负责人的第五个条件，管的是 P_diff 盲终拟合，比的是“输出摘要逐位相同”，不是 Wayformer 训练的检查点。
- 推向：让“两次训练检查点逐位相同”看起来是两个模型都已采用的标准，于是 MTR 像唯一的例外。这抬高了问题 1、2 的分量，并推向“逐位相同不可放松”。

**S2 MATERIAL：负责人的规则被换成了给执行方的转述，F01 的验收条款被截掉。**
- 原句：第 2 节标题 "The reproducibility rule now in force"，以及 "The requirement as we state it to executors: two independent launches of the same configuration give bit-identical checkpoints (F12)."
- F01 标为 "(verbatim, item 1)"，却只摘了 L9。同一条的其余部分在源文件 `RULINGS_2026-10-30_1403_entrypoint_rules.md` 里：
  - L8：不要求为了验收重跑两遍完整 100 epoch。
  - L10–14：验收用预先固定的小规模训练段，两次独立启动；比样本身份与顺序、初始状态、未经格式化舍入的逐步损失，以及指定检查点的模型、优化器、调度器与随机状态。
  - L16：不能用整个 checkpoint 文件的字节 SHA；通过后只宣称“该绑定环境与测试范围内复现”。
  - L18–20 第 2 条：dev 最优集合是 epoch 1–100 的检查点；主检查点是主链最后一个 epoch。
- 推向：现行规则看起来比负责人裁定的更严、更宽（整段训练的整个检查点逐位相同，而不是固定小段、限定范围）。于是 MTR 像是违反了一条它字面上未必面对的规则。
- 这也是缺漏：问题 2、5 问“用什么可检查的条件替代”“训练前测什么”，负责人已裁定的分段验收条件与之直接相关，回答者看不到。
- 同类：F03 L318 已登记 Wayformer 评估前向的容差门（重复前向轨迹 ≤1e−5 m、分差 ≤1e−6、Top-1 相同；置换 ≤1e−3 m）。它只出现在中文摘录里，正文没有转述；第 4 节只问评估前向是否 "agree bit for bit"。

**S3 MATERIAL：CL417 的比对被写成已完成的先例，用途没写。**
- 原句（第 2 节）："...each of its 100 per-epoch checkpoints was compared bit for bit with the earlier run of the same arm; ... no development-set score of either arm was computed before all 100 comparisons had passed."
- 源文件：F10 的 S1、S2、S5（L30–34）在 L26 标题“三 审查方补充（待用户确认；未确认前不写进任何派发作为规则）”之下。L10 是负责人定的条件，不是结果记录。包里列出的文件没有一份显示 100 次比较做了、并且通过了。
- "after a change to the entry that adds recording of the initial parameters" 没有摘录支持。
- 比较是 `deep_compare` 加登记的 `VOLATILE_PATHS`（F10 L22：运行名、运行 ID、分支 ID、检查点名、续训来源本来就跳过），不是原始字节比对；正文只提了那一条允许的路径。
- 推向：暗示逐位相同在 AutoBot 上已经常规做到，MTR 就显得反常。
- 也是缺漏：F14 的出处要求写明“用来证明什么”。F10 L30 写的用途是检出记录代码是否改变了训练，正文没写；问题 1 问的正是哪些检查失去保护。

**S4 MATERIAL：第 4 节末尾放了一条先前的结论。**
- 原句："An earlier code survey concluded that MTR training cannot reach bit-identical checkpoints with the present operator. That conclusion is an inference from the kernels in F06 and F07."
- 它紧挨在问题之前，没有摘录，也没有对照。它推向“不可能逐位复现”，并通过 "with the present operator" 推向改算子。
- 交接文件（F13/F14 的出处）L24 要求问询包不写倾向。这条虽然是第三方的结论，放在这个位置起锚定作用。
- 若要保留，应改成中性的未测项，例如“浮点 atomicAdd 的累加次序在目标卡上是否改变结果，未测”。

**S5 MINOR：标题与“下游”预设 MTR 训练会被验收。**
- 原句："accepting MTR training when a custom CUDA attention operator sits on the gradient path"；第 5 行 "rules on how MTR training is accepted"。
- 推向：只问用什么规则验收，排除了“改实现”或“不按现状训”的方向。

**S6 MINOR：问题 2、3 的预设。**
- 问题 2 的 "sufficient as a replacement for 'bit-identical checkpoints'" 预设需要替代。问题 3 的 "without changing the forward values" 排除了会改变前向末位的方案。
- 五个问题与交接文件 L27–31 逐条对应，是上游定下的。改不改由负责人或主会话决定；这里只记录它们的方向。

**S7 MINOR：F13 的条件句被改成了提议，并漏了共卡。**
- 原句："The owner proposes 40 epochs per seed on a server with A100 cards (F13)."
- 原话是条件句（“MTR如果只像Beyond Accuracy那样每个种子只训练40个epoch的话，可以在142……”），还提到可能与 Wayformer 共卡。共卡与 F01 要绑定的硬件环境有关。

**S8 MINOR：第 1 节的几处陈述没有出处。**
- "(Park et al., NeurIPS 2026)"、"Table 2 of that paper also lists 40 epochs"、"the commit our AutoBot training loads"：都没有摘录。F18 没有源路径与脚本行号，与其他摘录不同。
- "For Wayformer the registered checkpoint is the final epoch (F03)"：F03 L3 写明该计划是“第二份冻结候选稿”，还没有冻结。

## 2 五个问题所需而缺的事实（本可从列出的文件读到）

**G1 MATERIAL（问题 5、1）：评估前向会读真值。**
- `MTR.py` L58 在每次前向（包括 eval）都调用 `self.motion_decoder.get_loss()`；解码器把 `center_gt_trajs`、`center_gt_trajs_mask`、`obj_trajs_future_state/mask` 存进 forward_ret_dict（L832–836）。
- F15 摘了 L52–55，没摘 L58。问题 5 要求“读到任何评估标签之前”定下来，回答者会以为评估前向可以不碰标签。

**G2 MATERIAL（问题 1、5）：主指标的 Top-1 取自 NMS 之后。**
- eval 时 `MTR.py` L840–843 调用 `generate_final_prediction`，经 `motion_utils.batch_nms`（L28 argsort，L46 起 argmax 循环，覆盖阈值 NMS_DIST_THRESH 2.5 m，见 MTR.yaml L38），从 64 个意图查询收到 6 个模式（MTR.yaml L23）。
- 正文把 argsort 只列成“路径上的算子”，没把它和读数联系起来。回答者判断微小数值差异怎样传到 Top-1 ADE 时需要这条。

**G3 MATERIAL（问题 4、2）：严格模式看不见这两个自编算子。**
- 两个算子都是 `torch.autograd.Function` 子类（`ops/attention/attention_utils_v2.py` L19、L109；`ops/knn/knn_utils.py` L20、L55）。C++ 封装只检查 CUDA 与连续性（`attention_func_v2.cpp` L6–18、L33–40），没有调用 PyTorch 的非确定性告警。
- 正文只说 "It is not a PyTorch built-in operator"，没说出后果：F02 的开关对它既不报错也不告警。这与 F01 的“报错停止”直接相关。

**G4 MATERIAL（问题 3、2、5）：解码器局部注意力的规模，以及键表来自 topk。**
- 地图交叉注意力用 MultiheadAttentionLocal（`MTR.py` L615 `use_local_attn=True`）。键表是 base 256 加 waypoint 128 条折线（MTR.yaml L30–31）。
- `base_map_idxs` 被同一中心对象的全部查询共用（L540 `repeat(1, num_query, 1)`）。dynamic 部分由上一层预测航点的距离取 topk（L546–550），再 sort 去重（L561–566）。
- 所以一个键会收到多个查询的 atomicAdd；训练中微小的数值差异还可能改变某个查询看到哪些键，是离散跳变。
- 正文只说 "part of the decoder"；F17 列了 topk 与 sort，但没写它们的作用。回答者估计问题 3 的代价、问题 2 与 5 的差异传播时需要这条。

**G5 MINOR（问题 3）：查询侧梯度也靠原子加累积。**
- 权重核 `shared_grad_query_features` 由本块 local_size 个线程 atomicAdd（v2 权重核 L178、L199–201）；值核 `shared_grad_attn_weight` 由 hdim 个线程 atomicAdd（v2 值核 L184、L204–206）。
- 摘录里可见，但正文只描述了跨查询的 grad_key 与 grad_value。确定化方案要覆盖四个输出，不是两个。

**G6 MINOR（问题 4）：算子清单不全（子代理报告，部分已复核）。**
- 整数下标取值，反向会按下标累加：`MTR.py` L262、L689；`loss_utils.py` L37–39。
- BatchNorm1d 不止在折线编码器里，`build_mlps` 默认带 BN，解码器头也用（`MTR_utils.py` L32–36；`MTR.py` L329–347、L390–406）。
- KNN 核的代码事实：每点一个线程、顺序循环加堆、无原子操作、反向返回 None（`ops/knn/src/knn_gpu.cu`、`knn_utils.py`）。包里只说它未检查。
- 两个算子只收 float32（`attention_func_v2.cpp` 用 `data<float>()`），与 F08 的 `set_float32_matmul_precision('medium')` 及 F01 的精度绑定有关。
- F17 标题写 ".py/.cu/.cpp"，但 `build_excerpts_cl660.py` 实际还扫了 `.h`（`endswith((".py", ".cu", ".cpp", ".h"))`），files=30 包含了 .h。

**G7 MINOR（问题 3）：配置层面的事实没写。**
- `MTR.py` L104 中 `USE_LOCAL_ATTN` 的代码默认是 False，只有 MTR.yaml L19 设成 True。
- v1 核的前向本身也用 atomicAdd（`attention_value_computation_kernel.cu` L59）。
- 回答者看不到这些既有选项及其后果。

**G8 MINOR（问题 2、5）：MTR.yaml 里未摘的训练设置。**
- grad_clip_norm 1000.0、AdamW、lambdaLR、lr_decay 0.5、lr_clip 1e-6、weight_decay 0.01（L44–50）。
- eval_batch_size 512，与训练的 256 不同（L52），与 F03 L318 那类批次翻转检查有关。

## 3 无法从列出文件读到、但包里应写明“未知”的事实

- 142 的 GPU 型号与驱动，两个扩展的编译方式与 nvcc 选项。包里写 "built by the repository's setup script"，但 `models/mtr` 下没有构建脚本，这句无法核实。
- MTR 的训练策略与卡数（DDP 还是单卡、是否共卡），以及训练精度（fp32、TF32 还是 bf16）。包里没说未定。
- 我们的管线从 MTR 输出取 Top-1 的方式（NMS 第 0 名，还是自取 argmax）。没写。
- MTR 在 A100 上每个 epoch 的耗时。问题 3 估代价要用；包里只隐含“未跑”。
- 142 上的 PyTorch 版本：包里已写明未读，这条不缺。

## 4 建议（不改 r3；由写包方另存新文件名后重审）

1. 删掉或改写 S1、S3 两句，使转述与 F03、F10 的原文一致。补出 F10 L26 的“待用户确认”状态与 L30 写的用途。
2. 把 F01 扩到整条第 1 项与第 2 项（L8–20）。第 2 节如实区分“负责人裁定”和“给执行方的转述”。正文写出 F03 L318 的容差门。
3. 删掉第 4 节末尾那条先前结论，或改成中性的未测项。
4. 补 G1–G4 的代码事实，各带由脚本读出的摘录。G5–G8 酌情补。第 3 节所列未知项逐条写明“未知”。
5. 标题、F13 的条件句、第 1 节无出处的陈述，按 S5、S7、S8 修正。问题 2、3 的措辞要不要动，交负责人或主会话决定。
