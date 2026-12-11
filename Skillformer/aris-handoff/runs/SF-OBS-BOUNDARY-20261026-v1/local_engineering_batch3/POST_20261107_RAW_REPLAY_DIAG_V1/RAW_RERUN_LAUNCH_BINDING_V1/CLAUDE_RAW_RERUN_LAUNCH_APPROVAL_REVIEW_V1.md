# Claude 复审：A4 正式 raw 重跑 · launch 最终批准文本 V1

- 审查对象：`LAUNCH_APPROVAL_REQUEST_FINAL_V1.md`（`985e5f9f…`）、最终计划 `LAUNCH_FINAL_V1.json`（`3fd885f2…`）、绑定证据（`a06e0d03…`）
- 审查者：Claude Opus 5.5（Anthropic），相对 Codex 属已知跨家族；会话非 fresh
- 日期：2026-11-07

VERDICT: PASS

## 已复核

1. **逐字段差分。** 我独立比较了四份文档，共 11 处变化，与清单一致：

   | 文档 | 变化 |
   |---|---|
   | launch 计划 | status，以及 task_policy、task_spec 两个文件的路径和 SHA pin |
   | task_policy | `authorized` 与 `gpu_startup_queries_and_run_authorized` 置为 true；`expires_at` 设为 `2026-11-08T02:57:20+08:00` |
   | task_spec | controls 中的 policy pin、`per_task_user_execution_authorized`、status |
   | training_request | 未改动 |

   3 个 payload 文件的 SHA 全部一致。
2. **截止时间。** 服务器时钟比本机慢 160 s，所以投影到期时间（服务器时钟）`02:57:20` 相当于台北时间 `03:00:00`。用 `03:00:00 − 36,575 s`（launch 的 `local_hard`）独立推算，得到台北时间 `16:50:25`，与文本给出的最晚 open 时间一致。worker 的硬截止也落在投影到期之内。
3. **限额与共卡规则。** 36,000 s、gate overhead 60 s、握手 300 s、output 44 MiB、return 60 MiB、显存上限 7,168 MiB；启动时与 post-load 都要求至少 9,216 MiB 空闲。均与已审草案一致。
4. **批准原文。**
   - 原文与 gate v14 的 `SIGNAL_SCOPE`、`UNKNOWN_SCOPE` 逐字一致，并以代码块形式给出，这样可以避免 `<pid>` 被 Markdown 转义。
   - R1 覆盖 launch 和整个任务窗口。
   - 只对一次 runner 调用申请 `require_escalated`，gate 与 runner 的 SHA 均与已审版本一致。

## 提示

- **时间。** 最晚的 open 时间是台北 16:50:25（必须严格早于此刻），建议在 16:45 之前完成 open。错过之后，gate 会拒绝执行，只能重新出计划，不能重试。
- **静默窗口。** 用户需确认至少 616 分钟（约 10.3 小时）内另一主线不会使用 GPU。训练预计约 2.7 小时，但确认必须覆盖 10 小时的上限。
