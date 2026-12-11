# Codex 代码复审第二次（`RESPONSE_TEXT.md` `0af72e05…`）：VERDICT BLOCK，2 项，Claude 已核实

- **复审者：** Codex（OpenAI GPT 家族），已知跨家族复审，非 fresh。作者不改变判定。
- **上一轮关闭情况：** B1、B3、B4、B6 已关闭；B2 和 B5 各剩一处。
- **ARIS 规则：** 修复一次后重审仍为 BLOCK，**就此停下，由用户决定**。本文件只记录核实结果，不做修改。

## B2　CUDA 上，第一次正常更新会被更新后检查误判为故障（属实）

核实依据：

- 在服务器同款 PyTorch 2.7.1 中，`torch/optim/adam.py` 的 `Adam._init_group` 对非 capturable、非 fused 的 AdamW 创建 `state["step"] = torch.tensor(0.0)`，放在 **CPU** 上；两个 moment 张量则放在参数所在的设备上。
- `check_after_update` 用 `torch.stack` 把所有张量的 `isfinite().all()` 合在一起。本地探针 `torch.stack([CPU bool, meta bool])` 报错：`RuntimeError: Tensor on device meta is not on the expected device cpu!`。

在 GPU 上的后果：B/L/Q 的每一条运行都会在第一次 optimizer step 之后中止，而且与是否开诊断无关。这条路径在 CPU 测试中无法暴露，因为所有张量都在同一设备上。

**修复方向**（尚未实施，等用户决定）：

- 按设备分组归约有限性标志，或者先对每个张量 `.item()`，再在 Python 里合并结果；
- 增加一个用例：模型设备上的参数与 moment 和 CPU 上的 `step` 共存时健康通过，任一设备上出现坏值都会被报告。

**同类排查：** 我逐一检查了 v6 中其余把多个张量合在一起的位置：
- `preclip` 和 `gradient_stats` 中的 `torch.stack`：张量都是参数梯度或范数，位于同一设备；
- `parameter_update_stats` 中的 `torch.cat`：张量是各参数的 √v̂，位于同一设备；
- 注意力统计：全部在输入所在的设备上。

只有 `check_after_update` 混用了设备。

## B5　门槛的输入校验没有同时约束两道门（属实）

本地复现：完整、有限的 20 点曲线，第 0 步 V0 分别为 `None`、`NaN`、`inf` 时，三次结果都是 `numerical_gate=True`、`learning_gate=False`、`pass=False`。`diagnostic_gates(2.5, [], 0, 0, 0, 0, True)` 抛出 `IndexError`。

原因有两处：数值门没有把第 0 步 V0 的有效性计算在内；horizon 无效时预期网格为空列表，空曲线与之相等，因此被判为合格。

**修复方向：** 先统一校验 horizon、第 0 步 V0 和曲线，任何一项不合格，两道门都不通过并写明原因；测试对每个反例分别断言两道门和总判定。

## 非阻断项

`entropy_over_valid_keys` 存的是负熵的分位数。数值可以离线换算，也不进入门槛。建议改为输出正熵，并另列低尾分位。

## 对后续流程的含义

B2 暴露的是 GPU 上才会出现的问题，CPU 测试覆盖不到。不论怎样修，诊断批次开跑之前都应先在 GPU 上做一次短的 sanity 运行（ARIS `SANITY_FIRST=true`），例如每个变体跑几十步。
