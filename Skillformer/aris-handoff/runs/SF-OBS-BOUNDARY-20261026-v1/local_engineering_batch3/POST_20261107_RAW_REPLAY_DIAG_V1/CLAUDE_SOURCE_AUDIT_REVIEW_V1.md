# Claude 复审：raw 发散源码一致性审计 V1

- 审查对象：`RAW_REPLAY_SOURCE_CONSISTENCY_AUDIT_V1.md`（`21676c4e…`），以及 `AMENDMENT_REQUEST.md` 的 2026-11-07 条目
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS，另有一项关键补充（A1）

**已核对：**
- 原始 trainer、model、config 的 SHA 与审计一致；
- 抽查了引用行，与审计描述相符：
  - trainer 第 17 行为 `set_float32_matmul_precision('high')`；
  - trainer 第 35–47 行为 Lightning `gradient_clip_val=5.0`、`gradient_clip_algorithm='norm'`、`precision=32`；
  - model 第 167–185 行为 AdamW（lr 3e-4、wd 1e-4、eps 1e-4），以及 OneCycle（`max_lr=2×lr`、`steps_per_epoch=1`、`epochs=70`、`pct_start=0.1`、`div_factor=25`、`final_div_factor=100`）；
  - config 中 `batch_size=16`、`DROPOUT=0.1`、`learning_rate=3e-4`、`max_epochs=70`。

审计的三项判断我都同意：输入尺度、Fourier 编码、dropout 均与原版一致；这次的发散不是 native 漏掉了某个归一化或约束造成的。

## A1　关键补充：原版遇到第 14,676 步的情况不会停训

审计写的是"原版运行时对非有限值的反应，无法由包装层证明"。我做了核实：

- 原始环境（WSL `miniconda3/envs/wayformer`）和我们的服务器同款环境里，`pytorch_lightning/plugins/precision/precision.py` 第 166 行都是 `torch.nn.utils.clip_grad_norm_(parameters, clip_val)`，没有传 `error_if_nonfinite`，因此取默认值 False。
- 在这种语义下，如果总范数溢出为 inf，而每个梯度元素本身都是有限值，那么 clip 系数 `5/(inf+1e-6)` 等于 0，这一步的梯度被乘成 0，然后照常执行 AdamW 更新，训练继续。
- 第 14,676 步的 `nonfinite.json` 中，逐参数非有限列表为空，恰好就是这种情况。

**推论：** 原版代码会在第 14,676 步把梯度清零后继续训练。raw 臂之所以 FAILED，直接原因是登记时比原版更严格的 `error_if_nonfinite=True`。不稳定本身（d-1003 所显示的持续极端梯度）在原版里同样存在；但"致命终止"是登记设置造成的。

**这仍是协议问题。** 改变非有限步的处理方式要修改预注册，必须走 AMENDMENT，由用户决定。不同之处在于，这个方向是向原版对齐，不会引入新的稳定化手段。

## Non-blocking

- AMENDMENT 条目应补入 A1 的事实与证据（文件路径与行号），否则用户无法据此判断"向原版对齐"这个选项。
- 审计提到的其他登记差异——OneCycle 节奏与峰值、batch 32、TF32 设置——此前已作为登记设计确定，本次不重新讨论。
