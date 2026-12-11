# AMENDMENT 备选 C · 稳定的总范数裁剪

**状态：仅供审查。** 可独立评审的候选是保留 loss 和逐元素非有限 fail-stop，仅把元素全有限后的范数累计改为 FP64。第 9,560 步的元素失败不能被这个分支直接挽救。该 run 有 1,087 个此前清零事件，因此减少“有限元素、FP32 聚合范数溢出”的清零更新可能改变后续优化轨迹，需要新证据。定点重放未复现故障，CUDA 精度健康校验未通过，不能把精度、dropout 或 roadgraph 饱和当成已证实的因果解释。 [失败事实](../CLAUDE_RAW_RERUN_FAILURE_NOTE_V1.md#L13) · [重放诊断](../CLAUDE_RAW_REPLAY_DIAGNOSIS_V1.md#L31)

**拟改预注册。** 替换 `/unresolved/training_updates_optimizer_scheduler_precision/decision/nonfinite_step_handling`：保留 `nonfinite_loss=FAIL_STOP` 和 `nonfinite_gradient_element=FAIL_STOP_BEFORE_CLIP`；`rule_id=STABLE_FP64_TOTAL_NORM_CLIP_V1`；对有梯度的 FP32 张量逐张量求 FP64 L2 范数，再以 FP64 求向量 L2 范数。FP64 范数非有限则 fail-stop，不更新。否则用 `min(1,5/(norm+1e-6))` 缩放原 FP32 梯度，再按原顺序推进 optimizer 和 scheduler。移除以 FP32 总范数 +inf 触发的清零分支，改为记录稳定范数和裁剪系数的有界诊断统计。向 `decision/precision` 明确补充“前向、反向、梯度和优化器状态仍 FP32，裁剪的范数归约使用 FP64”。范围对所有登记范数裁剪为 5.0 的 A4 native 和 S6 网格臂一致。U 判据不改，需新方案下双方取得有效校准证据；旧失败仍计入成本。 [现行非有限步规则](../../../../../config/preregistration.json#L382) · [trainer v4 分支](../formal_s6_train_v4.py#L17)

**原版一致性。** 原版使用 Lightning 的 L2 clip=5.0，调用默认 `torch.nn.utils.clip_grad_norm_`，捕获代码没有显式 FP64 总范数累计。此候选保留阈值但改变数值规则和溢出处理，属于协议修订。冻结 Fourier、改变输入尺度或关闭 dropout 也会改变与原版的对齐，未纳入此候选。 [原版裁剪](../../../history_audit/run02/scan/exports/train_wf.py#L35) · [Lightning 原路径核对](../CLAUDE_SOURCE_AUDIT_REVIEW_V1.md) · [原版输入和模型一致性审计](../RAW_REPLAY_SOURCE_CONSISTENCY_AUDIT_V1.md)

**公平性与工作量。** 同一规则覆盖所有头、q、seed、codec 和 LR，不筛除 lr 1e-3 格。它可能减少聚合溢出，无法保证 1e-3 的元素和 loss 有限。工程量中到高：为正常梯度、有限元素但旧总范数溢出、真实 NaN/inf、零/空梯度编写 FP64 oracle 和 CPU/GPU 一致性测试，复核显存、吞吐与 AMP/TF32 约束，再单独申请配对校准。只有测得训练成本后才可复核正式预算。

