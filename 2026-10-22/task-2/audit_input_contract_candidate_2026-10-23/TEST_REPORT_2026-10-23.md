# CANDIDATE_NOT_INTEGRATED：审计输入契约适配层测试报告

范围：仅人工假 ID/精确数值夹具；单 CPU；未联网，未访问 DB、模型、confirmation/sealed 清单，未修改冻结源文件，未接入运行中的转换任务。

## 实现关系

- 薄层 `audit_input_contract.py` 直接导入并调用既有 `stat_inference.aggregate_window_rows`；未复制聚合算法。
- 既有候选：SHA256 `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`。
- 适配层：SHA256 `6c151ca94634b31e7e7bc2a1f49317660a69f55a6e0d8f7008b4a74265c47d34`。
- 测试：SHA256 `04f2dd489ac22f8586e9da38778a521592697083bd2801cdcdacf3f28102550b`。

## 实际结果

`python -m unittest -v test_audit_input_contract.py`：**12 passed / 0 failed / 0 skipped**，exit code 0，0.028 s。

覆盖：

- 外部固定 day/window 清点完整性；缺清点证据为 `UNKNOWN_INCOMPLETE_INVENTORY`，不伪装 NA。
- 合格窗口缺结果、任一策略缺行、未知/重复复合 ID 均拒绝；共同人口不做多策略 inner join。
- 注册 seed 身份必须精确为 `20261006/07/08`，A/A/C、缺 seed、额外 seed、非有限 loss 均拒绝。
- 结构 no-op 要求逐 seed 与 S0/Bstar 精确一致；`9/10/11` 不得以平均抵消。合法动作上的 `policy_abstain` 要求 U=0，但 H 不受零约束、可大于 0。
- 同一窗口跨策略 S0 基线必须一致；负 U 合法。
- 完整复合身份防止不同 recording 的局部 `window_id` 冲突；输入乱序不改变输出。
- 日内仅有合格窗口的 recording 进入聚合：三窗口 recording 与单窗口 recording 等权；空 recording 不补零；全日无合格窗口为 NA。精确例确认日 1 的 `(2,4)->3` 与另一 recording `9` 得 6，日 2 结构 no-op 得 0，两日说明性均值为 3。

首轮复合 ID 测试发现底层候选只按 `(model, window_id)` 判重；适配层现将完整 `model/city/day/recording/window` 身份确定性编码为内部 window ID 后调用原聚合器。该修正只处理 ID 命名空间，不改变权重或数值算法。

## 边界

适配层只能验证调用方提供的清点与结果编码自洽，不能证明真实上游资格清点、合法动作枚举、候选构造或未来标签边界正确。没有新增容差、研究阈值、Spearman、重抽或 selector。状态仍为 `CANDIDATE_NOT_INTEGRATED`。
