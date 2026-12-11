# CANDIDATE_NOT_INTEGRATED：审计输入契约适配层复核修正版 v0.2

## 版本结论

旧 v0.1 已被独立复核发现接口错误：`action_state` 错放在公共 window inventory，迫使所有策略/seed 共享动作状态。旧实现 SHA256 `6c151ca94634b31e7e7bc2a1f49317660a69f55a6e0d8f7008b4a74265c47d34`、旧测试 SHA256 `04f2dd489ac22f8586e9da38778a521592697083bd2801cdcdacf3f28102550b` 及 **12 passed** 仅保留为历史，**不得视为最终通过**。旧 Library 报告 `libfile_d153710dac8081918a5485578acb398f` 同样已被本报告取代。

修正版：

- `audit_input_contract.py` SHA256 `f3db5f34bf3b6e4e5442bd91544c62510c31435fee090d98d8fe6ac6de77ba06`
- `test_audit_input_contract.py` SHA256 `76c17182d061c233843861e7dce27b13dc1ccf4fe451e3145a8d959efd7cce98`
- 底层未修改的 `stat_inference.py` SHA256 `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`

## 修正

- 公共 inventory 只保存监督资格与 `legal_action_count`；每个 `(policy, seed, window)` 的状态改由结果行的三个 `action_state_seed_*` 字段分别携带。
- legal count 为 0 时，三个 seed 都必须是 `structural_noop` 且 S0/Bstar/逐seed loss 全部精确一致；有 legal action 时每 seed 可独立为 `action` 或 `voluntary_abstain`，后者对应 seed loss 必须等于 S0。
- 拒绝任何负 ADE loss；policy loss 大于 S0 所形成的负 U 保留。
- 复合 ID 内部编码改用已规范化的五字符串 key：`[lower(model), str(city), str(day), str(recording), str(window)]` 的紧凑 JSON 数组。
- 跨策略 S0 一致性改为结果解析时的单次字典累积，移除逐 window 扫描所有结果的 O(W×R) 实现。

## 实际测试

`python -m unittest -v test_audit_input_contract.py`：**14 passed / 0 failed / 0 skipped**，exit code 0，0.003 s。

新增/强化反例确认：

- 同一窗口策略 A 执行动作、策略 B 全部弃权合法；同一策略三个 seed 中一个弃权、两个动作合法，真实底层聚合器仍按三 seed loss 平均。
- 结构 no-op 的 seed loss 误差即使可在均值上抵消仍拒绝。
- 负 loss 拒绝，而负 gain `U=-1` 保留。
- 旧有共同人口、缺策略行、A/A/C、复合 ID、乱序、空 recording、空日 NA 和 recording 等权夹具继续通过。

## 边界

本层仍不接入 H/oracle 数值或 Spearman；只能验证调用方声明的资格、动作状态与 loss 编码，不能证明真实上游动作枚举或标签边界正确。未联网，未访问 DB/模型/confirmation/sealed 数据，未修改底层或冻结文件，未接入转换任务。
