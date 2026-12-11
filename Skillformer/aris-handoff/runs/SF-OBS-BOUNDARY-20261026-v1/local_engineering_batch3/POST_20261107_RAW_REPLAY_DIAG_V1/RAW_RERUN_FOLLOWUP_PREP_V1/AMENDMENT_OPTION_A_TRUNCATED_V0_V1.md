# AMENDMENT 备选 A · 保留失败前最佳 V0 checkpoint 和截断曲线

**状态：仅供审查。** 原版在验证时用 `ModelCheckpoint(monitor='val_loss', mode='min', save_top_k=1, save_last=True)` 保存当时的最佳和最近状态。这个配置支持保留失败前已经写出的验证产物，未配置在异常发生时额外保存。本方案沿用逐次验证后持久化的做法。指标继续使用当前登记的 V0 记录加权 ADE（米），原版的 `val_loss` 来自 `self(batch)`。 [原版训练入口](../../../history_audit/run02/scan/exports/train_wf.py#L25) · [原版验证指标](../../../../../audit/source-text/current-wayformer-wayformer.py#L154)

**拟改预注册。** 在 `/unresolved/training_updates_optimizer_scheduler_precision/decision/validation` 追加：每次完成计划内 V0 评估后，原子保留截至该点评估的原始曲线与最低 ADE checkpoint（同值取最早），绑定运行、更新、数据和代码 SHA。失败后只登记 `CALIBRATION_PREFIX_ONLY`，截断、失败原因与实际成本一并记录。失败的网格 trial 仍按现行规则记账，截断 checkpoint 不进入正式选择或 B 评分。

同一 `decision/updates_U` 拟替换为：沿用 H=19,200、每 960 步一次验证和候选 k∈{4,8,12,16,20}；仅在**两臂均有经认证且完整的评估前缀直到 t_k** 时检查候选。对两臂分别用未舍入原始 ADE 算 (ADE₀.₇₅ₖ−ADEₖ)/ADE₀.₇₅ₖ，均严格小于 1% 才合格。负改善按现行解释单列，分母非正、缺点或未认证则候选不可用。取预算内最小 t_k；无合格值就记录无 U，禁插值、外推或把失败步当作 U。必须披露后来发生的失败。这样改变了 V2 的“任一臂未完成全 H 则无合格 U”规则，允许将截断前共同可观测窗口作为校准证据。 [登记的 U 和验证规则](../../../../../config/preregistration.json#L382) · [现行 U 操作化 V2](../../POST_20261106_A4_PARAM_DECISION_V1/CLAUDE_A4_PARAMETER_DELEGATED_DECISION_V2.md#L22)

若要采用，`/execution_plan/A4_calibration_pilot` 还需明确两臂按同一前缀规则审查，并在 raw 终态认证、清场后，逐项批准 output_only 校准。现有 raw COMPLETE 门禁的改变须另交复审。本次 raw 在 9,560 步停止，原始 V0 前缀未持久化，不能据此倒推出 3,840 或 7,680 合格，也不把结果性失败当作获准重试。 [失败事实](../CLAUDE_RAW_RERUN_FAILURE_NOTE_V1.md#L13) · [重试登记](../../../../../config/preregistration.json#L643)

**公平性与工作量。** 两臂对称，正式 U、seed、候选格和选择指标继续共享。lr 1e-3 格保留；高 LR 失败仍可能令正式结论不确定，早期最优 checkpoint 不补齐失败格。工程量中等：验证事件持久化、checkpoint 原子写和读取验收、截断前缀 U 验收器，以及临界 1%、负改善、缺点、半写、失败后禁晋升等测试。真实前缀证据的获取须另行批准，失败记账保留。

