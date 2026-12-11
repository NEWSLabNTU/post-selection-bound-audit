# Claude 复审：Raw 定点重放 v2 readback 最终批准文本

- 审查对象：`REPLAY_READBACK_APPROVAL_REQUEST_FINAL_V2.md`（`09b7c4b8…`）、最终计划 `REPLAY_READBACK_FINAL_V2.json`（`6dfe96ed…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 已复核

1. **绑定。** 以下 SHA 均与磁盘一致：
   - launch 验收 `c2abd92f…`
   - launch 回执 `e372cbc0…`
   - 绑定草案 `c79f63e4…`
   - 最终 launch 计划 `52b206c2…`

   `target_plan` 实际指向已登记的最终 launch 计划，SHA 校验通过。
2. **与绑定草案的差异。** 我独立逐字段比对后，只有 4 处变化：`status`、`target_plan.path`、`target_plan.sha256`、`target_plan_sha256`。与清单一致，没有清单之外的变更。
3. **限额。** 动作时长 120 s，gate overhead 60 s，回传封套 16 MiB，均未改动。可选诊断文件限两份，合计 8 MiB，其中 `diag.json` 单独不超过 64 KiB。
4. **范围声明。** 批准文本中的两句，与 gate v13 的 `PROC_SCOPE` 以及 `raw_replay_scope_v2.RETURN_SCOPE` 逐字一致，`RETURN_SCOPE` 由 gate v13 第 481 行强制检查。
5. **occupancy 规则。** 只有同时满足两个条件才释放：认证过的终态，以及独立扫描结果为 match、unreadable、unknown 全部为 0。若读回时任务仍在运行（`RUNNING_BY_READBACK`），或结果未解析、传输失败，均保留 occupancy，并如实登记。hold 保持不变。

## 提示

- **截止时间。** 任务于 04:06:47Z 启动，worker 的 3600 s 上限对应最晚 05:07Z（台北 13:07）结束。复审完成时已过 13:30，理论上应已到终态。
- **读回结果的处理。** 不论读回的是 COMPLETE、NONFINITE、截断还是其他终态，都只作诊断证据：不重跑，不写入 U，也不解锁 output_only。
