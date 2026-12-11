# Claude 复审：Raw 定点重放 v2 launch 最终批准文本

- 审查对象：`REPLAY_LAUNCH_APPROVAL_REQUEST_FINAL_V2.md`（`c70bbe0e…`）、最终计划 `REPLAY_LAUNCH_FINAL_V2.json`（`52b206c2…`）、逐字段清单 `FIELD_DERIVATION_FINAL_V2.json`（`2d25c06e…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

## 结论：PASS（无 blocking）

## 已复核

1. **文件与 SHA。** 绑定表中各文件的 SHA 均与磁盘一致。最终计划的 3 个 payload 文件也通过 SHA 校验。
2. **与已审草案的差异。** 我独立逐字段比对了四份文档，结果与清单完全一致，没有清单之外的变更：
   - launch 计划：只有 3 个文件 pin 与 status 变化；
   - 训练请求：只有快照 SHA 及 `snapshot_upload` 证明这一组变化；
   - spec：两个 controls pin，外加授权位与 status；
   - 任务 policy：授权位、`expires_at` 和 request pin。

   清单中的 `target_plan` 一项属于 readback 草案。
3. **快照证明。** `snapshot_upload` 中的 size、mtime、SHA 与回执 SHA，与上传验收 `8731bc4d…` 一致。
4. **限额。** 3600 s、gate overhead 60 s、握手 300 s、输出 8 MiB、回传 2 MiB，均未改动。GPU cap 7168 MiB，启动前与 post-load 都要求至少 9216 MiB 空闲，沿用 v2 已审设置。
5. **到期时间。** gate v13 要求 `cutoff ≥ 15:00 > 服务器当前时间 + 动作时长`，worker 的 `check_budget` 也会在 15:00 强制停止。因此**最晚约在服务器时间 13:55 前完成 open**，否则 gate 会拒绝；按规定只能重新出计划，不能重试。
6. **批准文本。** 三句范围声明与 gate v13 中的 SCOPE、INTEGRITY_SCOPE、SIGNAL_SCOPE 逐字对应；R1 写入了 launch 及任务窗口；runner 命令要求 `require_escalated`，且只运行一次；hold 保持；readback 须另行批准。

## Non-blocking

- **N9　15:00 截止留给用户的时间偏紧。** 若用户在 13:30 之后才批准，加上 open 前的 VPN、时钟检查与 68 分钟静默窗口确认，可能来不及。错过截止时间，按规定重新出计划，不要临时改到期时间。
