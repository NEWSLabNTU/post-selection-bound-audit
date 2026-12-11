结论：PASS

上轮的阻塞已关闭：runner v2 写出的记录，真实 driver 原样接受。Blocking 为 0。正式测试有一项偶发失败，我查清楚了，是测试自身的问题，不影响真实运行，见 Non-blocking 第 1 条。

这个 PASS 只表示可以由用户决定是否初始化完全上锁的新条目。它不授权时钟重测、首批 bundle、批次、服务器、GPU、训练或任何其他实验动作。

请求 SHA `38f3e394…e290` 和第 1 节所列文件的 SHA 全部相符。

## Blocking：0

## Non-blocking

1. **正式测试的 -240 正例偶发失败。** `test_runner_record_with_minus_240_offset_passes_real_driver` 我重跑了 13 次，失败 2 次，都报 `clock offset measurement is stale or in the future`。
   - **原因：** 测试的假进程瞬间返回，随后立刻取 `datetime.now`。Windows 系统时钟分辨率较粗，这时 `now` 可能还没走过 `midpoint`，算出的年龄略小于 0。
   - **为什么不影响真实运行：** `midpoint` 是 `local_before + round_trip/2`，真实 RTT 约 1 秒，验证发生在返回之后，首批还会晚得多。我的探针在验证前等待 0.1 秒，4 轮场景里所有写出记录的轮次都被接受。
   - **证据：** Codex 留存的 9/9 证据的 SHA 相符，是真实结果。但测试不是每次都稳定，所以 9/9 不能理解成每次都会过。
   - **建议：** 下次改这个测试时，验证前等一小段时间，或把 `now` 往后推 1 秒。这不需要再开一轮审查，也不影响工具 SHA。
2. **请求 v3 冻结后不能改。** runner v2 固定读这个文件，init v2 固定它的 SHA。复审回复的 SHA 只写进 approval JSON。文件字节一变，runner 就会拒绝。
3. **余量仍然很小。** 探针显示：慢 268 秒时左边是 -299，通过；慢 272 秒时是 -303，失败。上次测得约 -240，余量约 30 秒。

## 分项结论

| # | 项 | 结论 |
|---|---|---|
| 1 | 记录恰好七字段 | 成立。diff 显示 `driver_formula` 不再写进 `result`，只进 SUMMARY 顶层。探针确认记录的字段集合与 `CLOCK_MEASUREMENT_KEYS` 相同，也与 `summary.result` 相等 |
| 2 | 原样交给真实 driver | 成立。测试直接 import driver v11，用记录原字节的 SHA 调 `validate_clock_measurement`。我的探针用 driver v11 和 driver v12 内部的 v11 各试一次，都接受，offset -241 和 -269 |
| 3 | 公式失败时关闭 | 成立。慢 272 秒和 400 秒时：状态 `CLOCK_MEASURE_FAILED_NO_RETRY`，只启动一次，没有记录文件，SUMMARY 留有 `passes=false` 的公式证据 |
| 4 | 负例 | 成立。已释放、未担保、窗口编号为空、错误请求 SHA、19 分钟窗口、多一个 true 开关，这 6 项在 13 次运行里都通过，都在 SSH 前拒绝 |
| 5 | init v2 | 成立。绑定 runner v2、请求 v3、gate、clock tool、driver，SHA 与当前文件一致。在副本上 init，只新增这一个条目。用旧 init v1 时，gate 打开就拒绝，policy 不变 |
| 6 | 24 小时和 17 小时 | 成立。请求写明 driver 在每个父日志前都复查年龄，并给出建议窗口：24 小时减去 6 小时 24 分，再留出余量，17 小时是合理的 |
| 7 | 首批缺项 v2 | 成立。新增第 4 项：真实 bundle、真实 gate、runner v2、真实 `run_batch`，只替换 worker SSH 的 `Popen`。写明了不能替换 plan validator 和时钟验证，也写明了尚未实现 |
| 8 | 旧文件和边界 | 成立。runner v1、请求 v2、init v1、测试 v1 的 SHA 都没变。真实 policy 仍是 `c2b58187…218f4a`，不含新时钟条目。旧 light runner 没变 |

## 实际运行和读取了什么

**运行：**

- `test_scaleout_clock_policy_to_ssh_boundary_v2.py` 共 13 次（Windows，`-I -B`，固定解释器 3.9.13）：11 次全部通过，2 次在上述一项失败。
- 我自己写的探针：真实 gate、runner v2 和 policy 副本，合成 `date` 输出（慢 240、268、272、400 秒），再交给真实 driver；另试一次旧 init。
- 临时目录都已删除，包括测试创建的 `CLOCK_LOCAL_TEST_TEMP`。真实 policy 跑完后复核未变。

**读取：** 重审请求，runner v2 与 v1 的 diff，请求 v3 与 v2 的 diff，缺项清单 v2 与 v1 的 diff，init v2，修复报告，测试 v2，证据目录 V3。

**没有做：** 没有连接服务器，没有运行真正的 SSH，没有读真实数据或数组，没有查 GPU，没有改 policy，没有初始化条目，也没有写批准文本。除这份回复外没有写项目文件。

## 审查者身份

Claude Opus 5.5（`claude-opus-5-5`），Anthropic。作者是 Codex，所以是 cross-family。**会话不是 fresh。** 上轮 BLOCK 和修复范围都是这个会话提出的。

这个结论不授权任何服务器动作或实验。
