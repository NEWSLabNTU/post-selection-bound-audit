# DRAFT / NOT FROZEN：日级聚合候选契约测试结果（2026-10-23）

状态：`ISOLATED_STATIC_FIXTURES / REAL_CANDIDATE_IMPORT / NO_SOURCE_MODIFICATION`。

## 被测对象

- 模块：`D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\stat_inference.py`
- SHA256：`f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df`
- 接口：`aggregate_window_rows`，由独立测试按绝对路径直接导入；没有复制或重写聚合算法。
- 测试：`D:\Codex\2026-10-22\task-2\test_real_candidate_aggregation_contracts.py`
- 测试 SHA256：`bfde648cd06e14d674ef3c2b837d7be306c256758e9bc1f622ad3dc328a4b3d0`

## 实际结果

命令：`python -m unittest -v test_real_candidate_aggregation_contracts.py`

- 共 **3 tests**，**3 passed / 0 failed / 0 skipped**，exit code `0`，报告运行时间 `0.000s`。
- `test_three_seed_losses_are_averaged_not_best_seed_selected`：夹具 seeds loss `(9,3,6)`、S0 loss `10`；正确期望 `U=10-mean=4`，并显式排除 best-seed 会得到的 `7`。通过。
- `test_window_to_recording_then_equal_recording_day_weight`：recording A 三窗口 gain `(1,3,5)` 得 recording mean `3`，recording B 单窗口 gain `9`；正确 day 值为 recording 等权 `(3+9)/2=6`，并显式排除窗口池化 `4.5`。通过。
- `test_structural_no_action_zero_is_observed_but_no_eligible_day_is_absent`：eligible 且 baseline/policy loss 相等时输出观测零收益；整日只有 `eligible=false` 时输出空列表，须由下游保持 NA/缺席而非补零。通过。

首次运行在收集阶段失败（0 tests executed）：独立测试用 `importlib` 加载带 `dataclass` 的模块时没有先将模块登记进 `sys.modules`。仅修正测试加载器后重跑；候选模块未修改。此事件不是候选聚合失败。

## 尚未实现或不可由该接口单独验证

- 该接口只有 `eligible` 与 loss 列，不能自行判断上游是否把“监督合格但无动作”正确编码为有限零收益，还是误写成 `eligible=false`。因此语义生产端仍为 `NOT_TESTED`。
- 该接口返回空列表表示无合格窗口，但不生成显式 NA vehicle-day 行；完整日期名单对齐及 NA 保留属于下游 `NOT_IMPLEMENTED/NOT_TESTABLE`。
- 测试不覆盖动作 ID/slot、signed-response、`G_direct`、`H_cv`、`R_swap`、H/U、Spearman、normalizer 或未来标签边界。

结论：现有聚合函数在可表达的三个冻结契约上通过精确夹具；这只支持聚合组件的有限 readiness，不构成新 B 线策略、统计注册或 confirmation 执行通过。
