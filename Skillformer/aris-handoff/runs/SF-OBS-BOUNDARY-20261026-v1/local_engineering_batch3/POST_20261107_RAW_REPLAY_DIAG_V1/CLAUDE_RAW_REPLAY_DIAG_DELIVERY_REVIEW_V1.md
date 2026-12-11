# Claude 复审：Raw 定点重放诊断工具 v1 交付

- 审查对象：`RAW_REPLAY_DIAG_DELIVERY_REQUEST_V1.md`（`c3ee6139…`）、manifest（`4b661189…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：BLOCK（3 项 blocking）

**已核对：**
- manifest 中的 29 个文件 SHA 全部一致；
- 重放主循环（模式 a、b 的裁剪 → AdamW → scheduler 顺序）、OneCycle 重建、LR 核对、逐样本梯度的分解方式（native raw loss 为 `smooth_l1 mean`）；
- 截断优先级、输出上限、diagnostic-only 标志。

以上都与派发一致。问题集中在模式 (c) 和注意力观测两处。

## Blocking

### B1　fp64 对照路径在数值上无效（本机已实测）

native 的 `get_src_mask` 始终用 `torch.zeros` 生成 **float32** 加性 mask：取值 0 或 -1e5，属于正确的掩码语义。把模型转成 fp64 后，这个 mask 仍是 float32。torch 2.7.1 在 CPU 上遇到 fp64 query 配 float32 `attn_mask` 时，**不报错，但结果是错的**。

单独的 `nn.MultiheadAttention`（E=256，H=2，B=162，L=20）实测：

| 情形 | 相对误差 |
|---|---|
| fp64 + float32 全零 mask，对比 fp64 + fp64 mask | **2.99** |
| fp64 + float32 的 -1e5 padding mask，同上对比 | **2.61** |
| fp32 + float32 mask，对比 fp64 + fp64 mask | 4.7e-7 |

完整 native 模型（新初始化，全有效输入，eval，开启梯度）：fp32 与 fp64 的预测相对误差为 0.29。第一个误差超过 1e-3 的模块是 `encoder.blocks.0.tfm_layer.self_attn`，误差 0.286；它的输入只差 2.9e-7，logit 最大绝对值也只有 1.87。

结论：
- 登记的 fp32 训练路径本身一致，不受此问题影响。
- 但 (c) 中的 fp64 结果完全不能拿来判断精度问题。
- 交付证据 `WSL_CONDA_CPU_V2.json` 的 `native_precision` 一项其实已经显示 fp32/fp64 的 loss 相差 5.6%、范数相差 10%，却被记为 PASS。测试只记录了数值，没有断言。

**修复：**
1. fp64 诊断副本上，用 `register_forward_pre_hook(with_kwargs=True)` 把 `attn_mask` 转成 query 的 dtype（仅限 fp64 副本）。
2. fp32 路径的代码与数值都不得改动；需证明在 fp32 下挂上该 hook 与不挂时逐位一致。
3. 新增断言测试：在健康权重下，fp32 与 fp64（mask 已对齐）的 loss 和总梯度范数相对误差 ≤ 1e-5。测试对象包括单独的 MHA 和完整 native 模型。不满足时，(c) 在运行中写 `PRECISION_PATH_INVALID` 并跳过，不得输出对照结论。

复现脚本：`CLAUDE_REVIEW_EVIDENCE_V1/fp_probe.py`、`fp_probe2.py`、`fp_probe3.py`，均在 WSL 中用服务器同款 conda Python 3.9.25、torch 2.7.1+cu128、CPU 单线程运行，只用合成数据。

### B2　(c) 用的是第 14,400 步的权重，不是爆炸那一步的权重

现实现对 a 中范数最高的 5 步，都从 `snapshot["model"]`（健康的第 14,400 步权重）出发计算。这只能说明"这批数据在健康权重下怎样"，回答不了"爆炸那一步的状态下，fp32 是否失真"。

我的派发写的是"从第 14,400 步状态出发……计算若干关键步"，表述有歧义，这是我的责任。现明确要求：

1. 在模式 a 内联执行。每当 fp32 训练模式下的裁剪前范数 > 100，就在 optimizer 更新**之前**，对当前权重的 eval 副本分别计算 fp32 和 fp64 的 loss 与梯度范数（mask 已对齐）。
2. 最多计算 8 次：取最先出现的 7 次，另外**必须**包括 a 中第一个非有限步（若出现）。非有限步的 fp64 结果能直接区分两种情况：只是 fp32 溢出，还是真实的发散。
3. 副本与主模型的梯度互不影响，且不消耗 CPU/CUDA RNG。需测试证明：a 的 loss、参数、优化器状态与关闭 (c) 时逐位一致。
4. 原来"第 14,400 步权重 + 尖峰 batch"的对照可以保留，作为 c0（batch 单独作用的对照），不再充当精度结论。
5. 优先级改为 a(含 c) → b → d。

### B3　注意力 logit 可以观测，不得标为不可观测

我派发的原意是"确实无法 hook 时才写不可观测"。实际上可以用 `forward_pre_hook(with_kwargs=True)` 在 `no_grad` 下拿到 query/key 输入，用该模块的 `in_proj_weight`/`in_proj_bias` 重算每个 head 的 logit：先除以 √d，再加 `attn_mask`，并应用 `key_padding_mask`。然后记录 logit 最大绝对值（只统计未被 mask 的位置）和 softmax 最小 entropy。

这样做不使用 dropout、不消耗 RNG、不改输出。`fp_probe2.py` 已演示了这一做法。注意力 logit 增长是 Transformer 训练中段出现梯度尖峰的首要候选，必须观测。

覆盖范围：encoder 的全部 `tfm_layer.self_attn`（float mask）、roadgraph（`src_key_padding_mask`）、decoder 的 self/cross attention（`memory_key_padding_mask`）。需测试证明：挂 hook 后 loss 与参数逐位不变；重算的 logit 经 softmax 后，与 `need_weights=True` 在无 dropout 时的平均权重一致，误差 ≤ 1e-6。

## Non-blocking（本轮一并处理）

- **N1　复现判定的缺失值。** 若 a 在第 14,500 步之前就截断或出现非有限值，现实现会判为 `NOT_REPRODUCED`。应新增 `INCOMPLETE`，写明原因（截断/非有限）及步数；非有限值提前出现时另记 `DIVERGED_EARLIER`。
- **N2　d 的种子与 a 重复。** d 的种子 1001 与 a 相同。在 `diag.json` 中把 d-1001 明确标为"与 a 同种子的运行间非确定性对照"，并给出 a 与 d-1001 的逐步 loss 差。
- **N3　快照 SHA 的获取。** 不另设一次 SSH。并入 upload 动作：上传与校验完成后，对固定路径执行只读的 `stat`（大小、mtime）和 `sha256sum`，结果写入上传回执。upload 批准文本要新增这一句范围声明。launch 的请求、spec 等绑定全部由该回执机械派生，并按"允许的语义变更加机械派生的 pin，逐字段分类"列出变更清单。
- **N4　测试纪律。** 凡是数值对照项，测试必须带阈值断言，不能只记录数值。这一轮已经因此漏掉了 B1。
- **N5　嵌套张量快速路径。** 已知 eval 模式加 `no_grad` 时，TransformerEncoder 会走嵌套张量快速路径，hook 收到的是 nested tensor。所有观测 hook 要断言输入不是 nested；新增的 fp64/eval 计算必须在开启梯度的状态下进行。

## 不在本轮范围

- B1 只是诊断工具本身的缺陷，不说明登记的 fp32 训练有问题。
- 原 raw 发散的根因仍未确定，要等服务器重放结果出来再分类：实现缺陷，还是协议或超参数问题。
