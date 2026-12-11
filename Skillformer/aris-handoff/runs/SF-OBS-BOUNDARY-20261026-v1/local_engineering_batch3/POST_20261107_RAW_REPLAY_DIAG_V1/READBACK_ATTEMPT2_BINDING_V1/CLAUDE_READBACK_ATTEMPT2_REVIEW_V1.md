# Claude 复审：Raw 定点重放 readback ATTEMPT2

- 审查对象：
  - `REPLAY_READBACK_ATTEMPT2_APPROVAL_REQUEST_FINAL_V1.md`（`abe1c572…`）
  - 最终计划（`1adae458…`）
  - 本地驱动 `a4_readback_attempt2_v1.py`（`3c677190…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 已复核

1. **绑定。** 以下文件的 SHA 均与磁盘一致：
   - ATTEMPT1 最终计划 `6dfe96ed…`
   - ATTEMPT1 失败验收 `efaedef7…`
   - 驱动 `3c677190…`
   - 测试 `3ac81c86…`
   - 真实 policy `593f0911…`
2. **计划变更。** 驱动的 `load_plan` 要求最终计划与 ATTEMPT1 计划的规范字节完全一致，只允许追加三项：`attempt_number=2`、`prior_attempt_acceptance`、驱动 SHA。这与逐字段清单一致。范围、限额、target 和 marker 都没有改动。
3. **驱动代码（全文审读）。**
   - **前置失败核对。** `check_attempt1` 逐项核对：exit 255、无回执、0 字节、stdout 为空、stderr SHA 固定，以及 ATTEMPT1 的行已锁定且状态为 `READBACK_FAILED`。
   - **远端载荷不变。** 通过 v13 原有的 `config_for`、`payload_for`、`command`、`validate` 生成，远端 readback 代码路径保持只读。
   - **只连一次。** SSH 只调用一次 `transport_once`；ATTEMPT2 的记录目录以独占方式创建。在 policy 副本上运行时，必须注入 Popen。
   - **审批核对。** `approval_cutoff` 先校验原文中含 `ATTEMPT2`、计划 SHA 和失败验收 SHA，再复用 v13 的范围与时效检查。v13 的 `validate_approval` 对 attempt 只做数值比较，不检查原文，所以这里转换成 1 是安全的。
   - **occupancy 释放。** reconcile 要求两个条件：认证过的终态，以及落在 `RELEASE_OUTCOMES` 中；`RUNNING_BY_READBACK` 时保留 occupancy。hold 一律不释放。
4. **本地复跑。** 我用本机 Python 3.9 运行 `test_a4_readback_attempt2_v1.py`，exit 0：
   - 输出的 `SUMMARY.json` 与 Codex 证据逐字节一致（`71251aa9…`）；
   - 拒绝用例全部按预期拒绝：第二次调用、未注入 Popen、ATTEMPT1 状态不符、审批绑定不符；
   - 真实 policy 前后 SHA 不变。

## Non-blocking

- **N10　缺少 release 正向用例。** 测试覆盖了超时和未解析两种情况，但没有覆盖"认证过的终态 + 扫描结果全为 0 → reconcile 释放 occupancy"这条正向路径。这条路径失败时是 fail-closed：occupancy 保持 `LAUNCHED`，但回传的文件已经落到本地。后续可以在本地补测后，经另行批准再做 reconcile。这不影响本次读取诊断数据。
