# AMENDMENT 备选 B · 按原版 epoch 推进 OneCycle

**状态：仅供审查。** 原版配置 `max_lr=2×base_lr`、`steps_per_epoch=1`、`epochs=config.max_epochs`、`pct_start=0.1`、`div_factor=25`、`final_div_factor=100`。返回裸 scheduler 列表，按 Lightning 的默认 epoch 间隔推进。原版捕获配置为 batch 16、70 epoch，训练 DataLoader 丢弃不足一个 batch 的尾部。正式 native 采用连续 shuffle 并保留跨 D0 边界的余数。这里对齐调度的时间尺度、峰值、形状和 70 个 epoch tick，保留 native 的 batch 32 和采样顺序，所以不是逐步重现原训练。 [原版 scheduler](../../../../../audit/source-text/current-wayformer-wayformer.py#L167) · [原版配置](../../../../../audit/source-text/batch1_approved_source/config/wayformer.1.json#L22) · [原版 DataLoader](../../../history_audit/run02/scan/exports/train_wf.py#L68) · [native batch 顺序](../../../../../tools/formal_s6_train_v2.py#L23)

**拟改预注册。** 替换 `/unresolved/training_updates_optimizer_scheduler_precision/decision/scheduler` 为：所有 A4 native 和 S6 native 臂使用 `OneCycleLR(max_lr=2*base_lr,steps_per_epoch=1,epochs=70,pct_start=0.1,div_factor=25,final_div_factor=100,anneal_strategy='cos')`。每次优化器更新后，若累计消费的 D0 记录数跨过一个完整的 D0 pass，就推进一次，跨界更新仍用推进前的 LR。第 k 个 tick 在更新 `ceil(k*N_D0/32)` 后发生。批准的更新数决定训练何时结束，不强制补齐 70 个 tick。计划若会越过第 70 个 tick 则先拒绝定稿，交用户重新决定，不能偷偷重启周期。grid 的三个标称学习率明确定义为 base_lr，更新顺序、batch、seed、V0 评估频率与非有限元素 fail-stop 沿用。 [现行 OneCycle 与网格](../../../../../config/preregistration.json#L344)

在冻结 D0=60,830 条和 H=19,200 的情况下，pilot 完成 10 个 tick，只走到 70-tick 周期前段。不能用 H 反推约 10 个 tick 后再机械套 `pct_start=0.1`，那会让首段终点为 0，并可能触发零宽相位。固定原版 70 tick 把这个风险和未跑完整周期明确暴露，不能把原来 v2/v4 的 V0 曲线用于新 U。保留现行 U 判据，拟议新调度下的配对 A4 校准、授权、成本和失败规则都须重新审查。 [原版配置](../../../../../audit/source-text/batch1_approved_source/config/wayformer.1.json#L27) · [现行 U 判据](../../POST_20261106_A4_PARAM_DECISION_V1/CLAUDE_A4_PARAMETER_DELEGATED_DECISION_V2.md#L22)

**公平性与工作量。** 各臂同一 D0、同一 tick 规则和候选 base_lr。lr 1e-3 格保留，峰值变为 2e-3。更长 warmup 可能改变尖峰时点，峰值翻倍也可能增加发散风险，不能把方案视为降低 LR。工程量中到高：实现 tick 和预算边界、逐步 LR oracle、跨 epoch 的余数与失败位置测试，重绑 gates 并另行批准新校准；证据需确认完整的更新、验证和资源时间账。

