唯一总判定：PASS

这个包仍然只是**可交用户决定的候选，不是生产已解锁**。这个 PASS 不采用 12 MiB，不解锁 calib04，不授权首个 D0 导入、全量批次、服务器、GPU 或训练。生产工具还没有接入新公式。

请求里的文件 SHA 已核对，相符（验收器 v2 及其测试、设计 v2、plan v2、账本设计 v2）。

## 上轮阻塞

**B1 已关闭。** `validate_full_batch_acceptance_v2.py` 现在核对了通用请求 v4 第 4 节的运行证据：batch summary（状态、未收尾父日志、重试和清理）、worker 的 READY 行和 canonical 结果、stderr、回执内嵌一致性、握手时间与截止线、最后两个门禁样本、control-upload 的连接和回读、plan 和时钟绑定、记录数加排除数等于提取器网格、限额比例、GNU 退出码和墙钟。可预期的失败都返回 2，不写报告。

**这次我用真实记录验证过，不只看合成夹具。** 我把 v2 的子检查跑在已保存的 calib06、calib07 证据上：

| 检查 | calib06 | calib07 |
|---|---|---|
| `validate_plan_clock` | 通过 | 通过 |
| `validate_control_upload` | 通过 | 通过 |
| `parse_worker_stdout` | 通过 | 通过 |
| `validate_gate_samples` | 通过 | 通过（load1 20.89、22.44 在门槛内） |
| `timeline_grid_index` | 524，与 436 + 88 相等 | 1,140，与 1,022 + 118 相等 |
| `validate_limits_and_receipt` | 通过 | 通过 |
| 握手时间与截止线 | 差约 0.004 秒 | 差约 0.001 秒 |

没有跑到的只有 `validate()` 的整体流程，因为真实的全量 plan spec 还不存在。

## 其他必查问题

- **网格计算：** 与 `anchors()` 的 `range(origin, last+1, 5s)` 一致，也防止 spec 随意填写（`extractor_grid` 必须等于重算值）。非计划记录只看 `recording_id`，不校验也不保留。真实文件每个约 0.7 MiB，在 8 MiB 上限内。
- **网格的一个假设：** 这里用的是探针原点，提取器用的是实际帧原点。我用已存时间线查了 307 个 D0/V0 父日志：没有一个的跨度余数小于 60 ms，也没有第一段不足 2 秒的。所以因为原点差 50 ms 而误拒的情况，按这个粗算不会发生。如果某个父日志开头的历史检查失败，原点仍可能偏移更多；那会被拒绝，属于失败关闭，要回来问用户。
- **complete 和 partial：** 严格区分。partial 只接受 `STOPPED_AT_START_CUTOFF` 且已接受的是计划前缀；失败或未收尾都拒绝；报告写明要从 post-ledger 新建 plan，不重试不清理。
- **释放：** 明确不判断，输出 `NOT_JUDGED_BY_THIS_VALIDATOR`。
- **首个 D0：** plan v2 拒绝调度，并要求 deferred 的原因完全一致；v1 的覆盖检查保证它不能被漏掉。
- **设计 v2：** 删除了“D0/V0 等 A”的前提，12 MiB 写明暂不采用。

## BLOCKING

无。

## NON-BLOCKING

- **N1：在 `-I` 下无法启动（第一次真实使用前必须修）。** `validate_full_batch_acceptance_v2.py:21` 和 `formal_full_batch_ledger_plan_v2.py` 都用普通 import 引入同目录的 v1，文件里也没有路径处理。`-I` 不把脚本目录放进 `sys.path`，所以按项目惯用的 `python -I -B` 启动会报 `ModuleNotFoundError`。测试用的是 `-B`，抓不到。这和复审 143 的 R1 是同一个问题。它会明确报错，不会给出错误结果。这是静态推理，我没有在 `-I` 下实际启动它。
- **N2：首个 D0 的守卫依赖 spec 固定的是 plan v2。** 验收器只要求工具有 `validate_full_plan`，如果 spec 固定的是 plan v1，守卫就不起作用。在协作操作者的假设下问题不大，生成 plan 时用 v2 即可；后果也只是多跑一次提取。如果想更严格，让验收器也检查这个父日志。
- **N3：验收器只支持 D0/V0。** A 批次要另外的验收方式，记录数的关系也不同（复审 142 的 N2）。
- **N4：不可哈希的 `recording_id` 会抛 `TypeError`。** 这不算“跳过”，但属于失败关闭，真实文件里没有这种记录。
- **N5：rchar 上轮的提示仍然成立。** 12 MiB 由最小父日志决定，新上限很宽，以后实际起约束的是物理读和时间上限。calib07 墙钟 286.71 秒，负载更高时要留意。

## 范围和未验证内容

- 没有运行被审的测试；12/12 来自保存的摘要。
- **我运行了验收器 v2 的子函数和 K adapter 的函数，读了已保存的 calib06、calib07 记录和时间线元数据。这些是工程记录，不是数据集，但请求说“只读”，所以这里说明。** 时间线文件里也有 B 的记录：它们被解析进内存，我没有查看或输出，也没有校验。没有打开数组，没有连接服务器，也没有运行 loader。输出只进了我的临时目录。除这份回复外没有写项目文件。
- 没有审生产 driver、worker、supervisor 的接入，因为还没有接入。

## 审查者身份

模型 Claude Opus 5.5（`claude-opus-5-5`），Anthropic 家族。代码作者是 Codex，所以是 cross-family。**会话不是 fresh。** 这个会话提出了“验收写成脚本、核对改抽查”和“D0/V0 不等 A”，算过 rchar 的估算，也做了上一轮复审。
