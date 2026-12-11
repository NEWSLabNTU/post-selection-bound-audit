# Claude 复审：A4 正式 raw 重跑 · upload 最终批准文本 V1

- 审查对象：`UPLOAD_APPROVAL_REQUEST_FINAL_V1.md`（`d6547088…`）、最终计划 `UPLOAD_FINAL_V1.json`（`5c532db8…`）、绑定证据（`94f968d6…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

VERDICT: PASS

## 已复核

1. **单字段差分。** 我把最终计划和已审草案（`0115ee2d…`）逐键比较，只有 `status` 从 `DRAFT` 变为 `READY_FOR_SEPARATE_USER_APPROVAL`。39 个 payload 文件的 SHA 全部一致，限额为 120 s / 60 s / 2 MiB，写入根为 `a4_raw_bundle_20261107_v1`。
2. **绑定。**
   - 两份预注册写入审计：准备审计 `2d48dfb6…`，提交审计 `4eef9b04…`。
   - gate v14 `c106a1b8…`、runner v14 `59dfb5e9…`，均与已审交付 manifest 中的 SHA 一致。
   - 真实 policy 为 `b9a11b97…`，真实预注册为 `b321a1e4…`。
3. **执行方式。**
   - runner 只调用一次，且只对这一条命令申请 `require_escalated`；
   - 先全锁 init 再 open，结束后先 close，再验收、登记；
   - R1 确认之后，才把共存字段设为 false；
   - 不重试、不清理、不自动重连，hold 保持。
4. **N18 和 N19 的定稿规则。**
   - N18：readback 的动作时长单独改为 300 s，其余限额不变。
   - N19：最晚 open 时间按 `local_hard` 36,575 s 加上审批余量 M 推算，取两种算法中较早的上界，并写入批准文本。这是 fail-closed 的处理。
   - 这两份最终计划要在 upload 登记 PASS 之后才定稿，并各自另行复审。
5. **我的计数错误。** 上一份复审的分类表写的是"29 项与重放包逐字节相同"，正确数字是 **28** 项（28 + 5 + 2 + 4 = 39）。Codex 指出得对，特此更正。结论不受影响。
