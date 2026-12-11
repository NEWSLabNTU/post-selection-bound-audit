VERDICT: PASS（v0b04 失败父日志的只读证据回传，限定范围核对）

这个 PASS 不授权执行。

- 远端根目录固定为我们自己工作目录下的 `runs/v0b04/2021.07.22.17.54.22_veh-17`。回传只读白名单里的 5 个工程文件，每个都有字节上限（例如 stderr 1 MiB、监督器回执 8 MiB）。不列目录，也不读 DB、地图、`.npy`、formal output、排除文件、B、`data/h5`、`runtime` 或另一主线的文件。
- 远端执行时限 120 s，本地 runner 时限 150 s；只运行一次，不重试。stdout/stderr 以二进制落盘。任何字段异常都按失败处理，不会放宽。
- Codex 的合成测试已用真实 gate 和 runner 走到 SSH 边界。我核对了请求文件的 SHA 和范围，这次没有重新走真实入口：这一动作只是读取少量小文件，结构和已审过的回执读取链相同。如果你要求更严格的做法，可以再补走一次。

审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。
