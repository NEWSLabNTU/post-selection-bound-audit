# calib08 证据抽查（Claude，cross-family）

结论：Codex 的工程 PASS 与本机证据相符，没有发现异常。这是工程核对，不是科学结论，也不授权任何后续动作。

范围：首个真实 A 批次，父日志 `2021.05.24.16.02.47_veh-35`。

## 我自己核对过的

| 项 | 结果 |
|---|---|
| plan、时钟记录、`batch_summary.json`、`parent_receipt.json` 的 SHA | 与报告一致 |
| worker 输出 | 以固定 worker v11 的 READY 行开头，其后与 `worker_result.json` 逐字节相同；其中的 base64 回执与 `parent_receipt.json` 逐字节相同；外层 stderr 为 0 B |
| 批次状态 | `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，`reason=null`，`unclosed_running_parent=null`，无重试，无清理，一条 SSH |
| 记录数 | 回执 892 条记录、83 条排除；我从固定时间线（SHA 相符）的 origin 和 last_frame 重算网格为 975，892+83=975 |
| 资源 | rchar 7,821,925,732+836,843 B，物理读 1,842,110,464+8,192 B，输出 151,863,700 B，RSS 1,337,792 KiB，墙钟 1:56.39。回执中的上限与 `limits.json` 一致 |
| 门禁样本 | 两次都通过 hard 和 conservative。load1 15.48、12.20，I/O PSI 接近 0。样本时间加上 −240 s 的时钟偏差后，与本机 SSH 和 GO 的时刻对得上 |
| A 边界 | `target_validity_source=UNCHECKED_A_INPUT_ONLY`；回执里 `targets` 出现 0 次，登记的数值产物都在 `inputs/` 下 |
| A 账本 | revision 0→1→2 的前后 SHA 连续，每步只改目标父日志，最终 44 个 `NOT_STARTED`、1 个 `ENGINEERING_ACCEPTED`；revision 2 含回执 SHA `7cc77897…01ac` |
| policy | 当前 SHA `72163d2f…03aa`；calib08、GPU、calib04 三个条目都是 `execution_forbidden=true`，没有打开的开关 |

## 要记下的三点

都不阻塞。

1. **`A_future_read` 不在回执里。** 请求第 8 节写的是“回执明确 `A_future_read=false`”，字面上没有做到。实际保证是 `formal_parent_receipt_v3.py:255`：签发前要求 summary 里该字段为 False，否则拒绝签发；回执再用 `summary_sha256` 绑定 summary。Codex 在报告里已如实写明。保证是足够的，以后的请求建议写成“回执工具在签发前强制”。
2. **“不存在 `targets/`”是由代码路径和回执推出的。** 本批没有枚举服务器目录。依据是提取器的 role A 分支、新输出根的约束，以及回执中没有任何 targets 条目。Codex 也如实写明了。
3. **记录数比估算多 8（892 对约 884）。** 这和前面的 +5、+9 方向相同，都是实际比估算略多。原因还不清楚，这里不做推断。

## 这次首次真实验证了什么

driver v11 的 role A 循环、worker v11 调真实 A 提取路径、A 账本首次转换，都走通了。这只覆盖 driver v11 和 worker v11，不覆盖 v12 工具链。新工具的 B1 阻塞仍然存在。

单点结果不能说明后续父日志的耗时和缓存情况：本次 116 s，比 180–300 s 的规划带快，可能和缓存有关。

## 实际读取和没有做的

- **读取：** calib08 目录下的报告、释放记录、执行方式记录、批准文本、回执、worker 结果、批次摘要、limits，A 账本，固定时间线，真实 policy（只读）。
- **没有做：** 没有连接服务器，没有打开数组和排除文件内容，没有运行过滤器、K、A4、loader 或 GPU 查询。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic。执行者是 Codex，所以是 cross-family。会话不是 fresh。
