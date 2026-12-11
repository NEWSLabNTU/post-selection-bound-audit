## 2026-11-07 — 稳定化方案：A + 恢复原版初始化 + 稳定范数裁剪，待复审与用户批准写入

状态：**用户已选方向，具体文本待批准**。本条不授权写入预注册，也不授权训练或任何服务器动作。

依据：
- 用户决定原文：[USER_STABILIZATION_DECISION_VERBATIM_20261107_V1.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/USER_STABILIZATION_DECISION_VERBATIM_20261107_V1.md)
- 外部跨家族审查：gpt-6-astra，effort max，[RESPONSE_TEXT.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/API_CONSULT_ATTEMPT2/RESPONSE_TEXT.md)
- Claude 对照：[CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_EXTERNAL_CONSULT_V1/CLAUDE_EXTERNAL_CONSULT_COMPARISON_V1.md)
- 实现与测试：[POST_20261107_STABILIZATION_V1](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/)

### 拟改动（预注册 `/unresolved/training_updates_optimizer_scheduler_precision/decision`）

预注册 diff 草案为 [PREREG_STABILIZATION_DIFF_DRAFT_V1.patch](runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/POST_20261107_STABILIZATION_V1/PREREG_STABILIZATION_DIFF_DRAFT_V1.patch)。改动前 SHA-256 为 `b321a1e4…`，按字节插入、保留 CRLF 后，候选为 `0fa06289…`。只有下列 4 个键变化，其余字段全部不变。

1. **`initialization`（新增）。** native 场景模型改用捕获原版 `WayformerPL.__init__` 中的 `init_weights`（`current-wayformer-wayformer.py` 第 102–123 行），对 backbone、decoder、regressor 做重新初始化；decoder 的 query 按 N(0, 0.01) 重新抽取；冻结 codec 不做任何重新初始化。重新初始化使用一条独立的随机流，由 paired seed 抽取一次的值作种子，所以不同 head 之间的 backbone、decoder、query 完全相同。
   - **这属于实现偏离的修正。** 原版这一步被 native 遗漏，此前的源码审计和 Claude 复审都没有发现，是外部审查指出的。
   - **按合同第 1 节，仍须作为协议修订。** 它改变了 native 的学习定义。
   - **CPU 实测：** Fourier 频率的标准差从 1.04 降到 0.25（理论值 0.244）；Linear 从 0.036 升到 0.088；MHA in_proj 从 0.044 升到 0.063。
2. **`nonfinite_step_handling`。** 由 `LIGHTNING_TOTAL_NORM_OVERFLOW_V1` 改为 `STABLE_FP64_TOTAL_NORM_FALLBACK_V1`。正常步与之前逐位一致；只有在梯度元素全部有限、而 FP32 总范数溢出时，才改用 FP64 计算范数，并缩放到范数 5，不再清零。
   - **这偏离了原版 Lightning。** 原版在这种情况下会把梯度清零；新规则保留梯度方向。
   - **裁剪的参数集合改为**优化器中持有梯度的参数，并断言冻结 codec 的梯度为 None。
3. **`validation`（A）。** 每次 V0 评估之后，以原子方式持久化截至当时的曲线和最佳 checkpoint。失败的运行只保留 `CALIBRATION_PREFIX_ONLY`：不晋升为训练产物，不进入正式选择或 B 评分，仍计入预算。
4. **`updates_U`（A）。** 候选 t_k = 960k，k ∈ {4, 8, 12, 16, 20}。只有当两臂都有经认证、直到 t_k 的完整前缀时，才检查改善是否小于 1%。不插值、不外推，也不用失败步作 U。

### 必须写明的科学限制

- **负改善。** 负改善同样满足"小于 1%"，但不代表已经收敛，必须披露。
- **前缀与正式轨迹不同。** 校准时取 H 的前缀，与正式运行用 `total_steps=U` 的 LR/β1 轨迹不同。"校准在 U 之前没有失败"不能证明正式运行稳定。
- **恢复初始化不保证稳定。** 原版 Linear 的初值比 PyTorch 默认值大约 2.4 倍，对稳定性的影响方向未知。
- **结论口径。** 结论只适用于"修订后的训练配方"，不能称为原登记配方或原训练入口的严格复现。

### 披露清单（依据外部审查 §3.4）

初始化规则；完整的 LR/β1 轨迹；范数归约的精度；每个 head、每个 q 的裁剪、重缩放和失败统计；实际更新步数与算力；全部旧失败及其计入的成本；修订时已经看到的结果；joint head 未使用 `use_z_norm`。另须披露：在 v2 中，各 head 的 batch 顺序就已经因 regressor 消耗的随机数不同而各不相同（v3 未改变这一点）。

### 尚未完成

- 部署链尚未改造：boundary、run、stage、gate 要识别新规则和前缀产物，readback 要回传前缀。
- 本实现由 Claude 编写，须先经跨家族复审（Codex 或 OpenAI API）。
- 实际写入预注册须经用户另行批准。

旧失败全部保留，并计入成本。
