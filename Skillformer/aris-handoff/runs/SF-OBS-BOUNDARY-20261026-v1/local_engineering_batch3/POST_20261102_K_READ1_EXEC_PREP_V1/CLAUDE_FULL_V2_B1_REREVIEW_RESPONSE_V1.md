VERDICT: PASS（B1 CLOSED）

这个 PASS 只针对 full_v2 执行链的交付。全量读取一的 upload 和 read 两个动作，仍要用户各自单独批准。真实 policy 当前为 `046f3c25…`，没有 full_v2 条目。

请求列出的新原件，SHA 全部相符。

## B1：CLOSED

- **映射规则：** `verify_read1_d2_certificate_v2.py` 以固定 SHA 加载 `formal_a_lidar_filter_v4.py`（`995c3f95…`），并断言 `TOLERANCE_US == 150000`。映射调用的是这个 filter 里已批准的 `_nearest_grid`，没有另写近似实现，也没有改 filter。
- **逐父日志检查：** 数量一致；映射到 certificate 网格的索引恰好是 `0..n-1` 的一一对应；偏移唯一且绝对值严格小于 150 ms；非 null anchor 与对应理想网格的差也严格小于 150 ms。映射出错的行会记下错误并继续判定，不提前以 exit 2 退出。输出包含逐行映射记录和逐父日志偏移，`rows_modified=false`。
- **链路：** v2→v3 的 diff 只有一处变化：import 和 SHA 绑定改指 v3 文件和 checker v2。runner 在 `validate_result` 和落盘时各调用一次 checker，gate 在 record-result 时再核一次，并且记录要和重算结果逐字节相同。plan 的 chain 已经重新绑定。spec、4,500 s、root、条目名、上传白名单、remote v1、门禁和 close 优先这些都没改。

## 实际运行

1. `powershell -File run_tests_B1_round1_v1.ps1`（固定 Python 3.9.13 `-I -B`）：真实报告正例、三个指定反例加一个“恰好 150 ms”反例、执行链 10/10 回归，**exit 0**。
2. **独立核对：** 我用自己此前另外生成的 sanity certificate，在真实试跑报告上跑 checker v2 的 CLI，结果 **exit 0，MATCH**。偏移为 182、49,926、49,743、49,944 µs，和我上一轮测到的一致。我的 certificate 和 Codex 的 `sanity_certificate_v1.json` 逐字节相同。
3. **全量规模：** 在 full_v2 certificate 的 307 个父日志、167,476 个网格上构造合成 D2：每个父日志加一个不同的常数偏移（小于一帧），anchor 再加 1.6 ms。checker v2 的 CLI 用时 1.5 s，**exit 0，MATCH**，输出 42.7 MB。这个输出只在本地落盘，不经 SSH 回传，128 MiB 的上限有余量。

## Non-blocking

1. builder、D1 adapter 和组装器按理想网格做键对齐的问题，已作为实现解释登记，本轮没有修，也不应视为已修复。这一项要在读取二和组装之前单独交付，并经我复审。
2. 全量的 `D2_CERTIFICATE_ACCEPTANCE.json` 约 40 MB，属于本地证据，归档时要注意占用空间。

## 审查者

Claude Opus 5.5（`claude-opus-5-5`），Anthropic，Claude 家族。作者是 Codex，属于 cross-family。会话不是 fresh，延续上一轮的同一会话。

**没有做：** 没有连接服务器，没有读 DB、数组或排除文件，没有改真实 policy，也没有初始化条目。临时文件已经删除。
