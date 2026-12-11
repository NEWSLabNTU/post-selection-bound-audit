# Claude 复审：A4 正式 raw · readback ATTEMPT2 V1

- 审查对象：
  - `READBACK_ATTEMPT2_APPROVAL_REQUEST_FINAL_V1.md`（`b15f1375…`）
  - 最终计划（`cc3bdf6b…`）
  - 驱动 `a4_readback_attempt2_v2.py`（`d31955cc…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

VERDICT: PASS

## 已复核

1. **计划差异。** 相对 ATTEMPT1 的最终计划（`615b018b…`），只新增三项：`attempt_number=2`、`prior_attempt_acceptance`（`8e9eab38…`）、驱动 SHA。限额保持 300 s、60 s、64 MiB，没有其他改动。
2. **驱动 v2 与已审 v1 的差异。** 只有三类机械替换：
   - 依赖从 v13 换成 v14；
   - ENTRY、计划、验收、marker、launch SHA 改为本任务的值；
   - 前次失败的核验条件从"传输超时"改为"已登记的 UNRESOLVED 读回"，要求 READBACK_PASS、exit 0、outcome 为 UNRESOLVED、未做 reconcile、hold 未释放，并用 v14 复验回执。

   另外，审批原文中必须包含 ATTEMPT1 计划的 SHA 和 marker。reconcile 去掉了 `RUNNING_BY_READBACK` 的分支，这一情形改为直接拒绝释放，属于 fail-closed，比原来更保守。远端载荷仍由 v14 的 `config_for`、`payload_for`、`command` 生成。
3. **本地复跑。** 用本机 Python 3.9.13 运行 `test_a4_readback_attempt2_v2.py`，exit 0。各拒绝用例均按预期拒绝；真实 policy 在运行前后不变。
4. **批准原文。** 三句范围声明与 v14 常量逐字一致；R1 覆盖 readback 窗口；绑定了失败事实记录 `6ede56b8…`。

## 执行时机

readback 必须等 watchdog 退出后进行。watchdog 的硬截止约为台北时间 01:55，所以最早在 02:00 之后。执行前，用户须用只读 `ps` 确认我们的 python 进程（包括 watchdog）已全部退出。如果过早执行，会再得到 UNRESOLVED，白白消耗这一次尝试。时钟记录到 11 月 8 日 15:29 前都有效。
