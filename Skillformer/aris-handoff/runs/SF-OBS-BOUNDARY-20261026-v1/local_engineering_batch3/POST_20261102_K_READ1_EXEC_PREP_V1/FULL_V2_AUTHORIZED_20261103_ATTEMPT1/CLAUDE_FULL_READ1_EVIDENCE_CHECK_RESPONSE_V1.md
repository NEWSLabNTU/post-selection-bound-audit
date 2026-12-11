VERDICT: PASS（全量读取一的工程证据独立核对）

这是工程证据核对，不是科学结论，也不授权读取二、K、A4 或训练。

- **upload / read：** 两个 SUMMARY 都是 PASS，error 为 null，stderr 为 0 B。本地 UTC 05:32:58–05:33:29 和 05:34:45–05:52:31；服务器 UTC 05:28:56–05:29:26 和 05:30:43–05:48:24。两个条目都已登记 PASS 并全锁，policy 里没有处于打开状态的条目。
- **回传：** 用真实的 `runner_v4.validate_result` 重新判定，结果 PASS；本地 report 和回传内容逐字节相同。reader 用时 1,030.7 s，exit 0。
- **D2：** 307 个父日志，共 167,476 行，其中 25,238 行 anchor 为 null。时间线总行数 14,173,470，正好等于登记的 D0+V0 帧数。我用 checker v2 的 CLI 重跑，结果 MATCH，与存档的 `D2_CERTIFICATE_ACCEPTANCE.json` 逐字节相同。各父日志偏移在 1–50,019 µs 之间，最大的 anchor 偏移为 99,957 µs，低于 150 ms。
- **D4：** 352 个父日志，缺 `ego_pose` 的行数全部为 0。所以 K 冻结前要求做的真实缺行计数已经完成，结果是 0，不需要再问用户。

Non-blocking：全量读取约 17 分钟就完成了，比 4,500 s 的上限短很多。T8 结束后服务器负载很低，这个速度不代表以后。

审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。只读了本地证据、重跑了 checker，没有连接服务器。
