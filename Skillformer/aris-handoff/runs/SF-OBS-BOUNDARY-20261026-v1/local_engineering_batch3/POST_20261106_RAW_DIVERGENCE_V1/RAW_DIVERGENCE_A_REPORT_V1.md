# Raw 发散诊断 A · 交 Claude 复审

派发 SHA-256 为 `6847a60dd4c94de7ea9f4ded612cb205500b4af4dab0e73ba056b75c5ead7058`。请核对步数估计、CPU 复现的因果边界以及 E2 v7 的最小改动，并记录审查者、模型家族、会话是否 fresh 和 blocking / non-blocking 项。

## 步数估计

服务器 19:21 的 GPU 检查和约 21:15 的退出情况来自用户手动只读查看，供诊断参考。上次本地 SSH 在 19:41 返回 255，无服务器封套，两套时间证据各自保留。用户看到的退出时间不能充当精确的失败事件时间。

采用本机 RTX 4050 的 raw 合成测量，训练为 0.676254 s/步，验证为 0.155524 s/批。每次 V0 有 `ceil(78,437/32)=2,452` 批，约 381.34 s。每 960 步训练加一次验证约 1,030.55 s。把 114 分钟都视为循环时间，六轮后剩约 657 s，中心估计约 **6,720 步**。以训练和验证耗时同时乘 0.8、1.0、1.2 作敏感性检查，分别约 8,131、6,720、5,609 步。因此 **5,600–8,150** 是这组情景下的粗区间。数据载入、首轮 FLOPs、共享 GPU 争用、设备差异及退出后才查看都会移动估计，无法据此确认失败步号。

OneCycle 默认 `pct_start=0.3`，峰值 lr 对应约第 5,760 次更新。中心估计在峰值后，敏感区间跨过峰值，时间关系不足以定位原因。

## 静态排查与合成 CPU 复现

`formal_s6_train_v2.py` 先检查标量 loss，再 backward，然后以 `error_if_nonfinite=True` 计算并裁剪总范数，之后才执行 AdamW。用户提供的异常若来自这处，意味着该步通过了有限 loss 检查，总范数为 NaN 或 Inf。它本身无法区分某个梯度元素非有限和有限元素归约时溢出。生产循环只有成功时才会写训练产物和 provenance。

静态代码给空 lane 的 attention 临时留一个可见位置，池化后把空 lane 改回零。全空时间 attention 行也临时解 mask，block 后恢复有效域。部分中间张量有意用负无穷表示屏蔽。Fourier 路径在正弦余弦之外还将原始坐标送入 MLP，所以极端有限坐标仍可能使频率乘法或归一化溢出。

测试使用已 pin 的 raw `SceneModel.loss`，本机 WSL torch 2.7.1+cu128 的 CPU 路径，batch 1，seed 1001，合成输入，`detect_anomaly(check_nan=True)`。梯度栏同时检查所有已产生的梯度元素与 clip 总范数。大 Fourier、零方差分别对位置编码和 LayerNorm 的实际入口注入合成张量。完全相等用 eval 模式固定 dropout，预测作为 detached target 再调用真实 loss。

| 合成场景 | loss | 梯度元素 / 总范数 | 算子观察 |
|---|---:|---|---|
| 基线 | 0.767789 | 有限 / 有限 | 预期 attention 负无穷掩码 |
| 一个 agent 全时间 mask | 0.767823 | 有限 / 有限 | 预期 attention 负无穷掩码 |
| 一帧所有 neighbor 无效 | 0.767619 | 有限 / 有限 | 预期 attention 负无穷掩码 |
| 所有 lane 为空 | 0.901934 | 有限 / 有限 | 预期 attention 和池化负无穷掩码 |
| 部分 lane 为空 | 0.776025 | 有限 / 有限 | 预期 attention 和池化负无穷掩码 |
| 坐标 ±10¹² | 0.869032 | 有限 / 有限 | 未见 NaN 或正无穷计算输出 |
| 坐标 ±10⁻³⁵ | 0.773678 | 有限 / 有限 | 未见 NaN 或正无穷计算输出 |
| target 与 prediction 完全相等 | 0 | 有限 / 有限 | 未见非有限；Smooth L1 在误差零的梯度为零，分段切换阈值为绝对误差 β=1 |
| Fourier 输入 10²⁵ | NaN | 按原有限 loss 门禁停止 | Fourier MLP 的 `aten.native_layer_norm.default` 首次产出 NaN |
| LayerNorm 输入方差为 0 | 0.818718 | 有限 / 有限 | 未见 NaN 或正无穷计算输出 |
| 补充应力，坐标 ±10³⁸ | NaN | 按原有限 loss 门禁停止 | Fourier 频率缩放 `aten.mul.Tensor` 首次产出正负无穷 |

训练模式各例首个原始非有限值为 state attention 的 `aten.masked_fill_.Scalar`，对应有意的 −Inf key-padding mask。记录另列首个 NaN 或 +Inf。第一次采样把掩码记成异常，第二次在两个 mask 用例中捕获到 `empty_like` 的未初始化缓冲区；第三次只复测这两例并跳过未初始化分配输出，未见计算产生 NaN 或 +Inf，loss 和梯度结果一致。历史输出原样保留。

主结果 `test-evidence/RAW_CPU_ANOMALY_V2.json` 的 SHA-256 为 `69f477ed30de69e0b3097d61a68b5287002acd473e431d13bf7b3bba46e35af2`。两个 mask 复测 `test-evidence/RAW_CPU_ANOMALY_V3.json` 的 SHA-256 为 `375a2a262c0374c997fb35b2dabe2018583b825a707ff5368c3d7db6c6a8aab4`。

这些合成例说明极端 FP32 输入存在确定性前向失败路径，但它们在 loss 门禁先失败，和用户看到的有限 loss 后裁剪失败不同。常规 mask、lane、零误差和零方差例未复现该故障。优化中间态、GPU 路径、数据异常或范数归约仍待诊断，没有确定根因。

## E2 服务器告警措辞

新建 `a4_action_remote_v7.py`，仅在原句后、原可选尾缀前增加用户转述的建议句作为精确可选部分。runner、gate、common v7 只切换版本引用，diff 在 `A_CHAIN_DIFFS_V1/`。原 exit 0、配对行数、源码回显、尾缀和原字节保存规则继续适用。

remote v7 SHA-256 为 `e66da71f2d7339c3ace1492008676401f21c28d0daacbdfcaef9474d5e450d93`，runner 为 `f55e95d1fbd0eb274acc7de542364794fe69dde498298d9413c4e83a1be6b498`，gate 为 `5cc80ce458e355684ffebb343c63b5082614484e18974075abdadb2a0cf3d17c`，common 为 `5981421c41bb6de50eea29da75ef29c9070d62723c6af8f86185993d9d40b335`。

在真实 v7 child 检查上，以派发提供的告警正文、原后缀、源码行构造两行 fixture。原文未给出完整的服务器 Python 文件路径，fixture 使用符合既有正则的本地构造路径前缀。正例和 Claude 上一轮八项用例均通过预期，另验证改建议句、带完整告警但 child exit 2 都拒绝。结果见 `test-evidence/E2_SERVER_WARNING_V1/SUMMARY.json`，SHA-256 `de271df617a62cfd21f099ab0a0f01b391edb03cb10c1f7ada21a72955ed1231`。

本交付只含本地诊断及新版工具。真实 policy SHA-256 为 `3906a2b9139df5087bcfedb8b5f81a04d422ea17edede6e4d21a3e05c9364bf7`，失败证据与 hold 保留，U 未冻结。
