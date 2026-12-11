# T8 共存时钟测量执行方式记录 v1

- 条目：`scaleout_clock_remeasure_t8c1102a`
- 占用窗口：`t8-clock-20261102-evening`
- 执行器：`scaleout_clock_runner_v7.py`
- runner SHA-256：`6040f3c119a2f187b6b41ab50823053892c21ec0bf9978106a9e5427a1d6202b`
- 请求 SHA-256：`d61a3dfcc4de67790d8a939f7fe2d603291a089e064060cadf5807e6eea4e245`
- 审批记录完成：`2026-11-02T19:43:59.0221886+08:00`
- gate open：`2026-11-02T19:44:14.4705282+08:00`
- 本地 SSH 进程开始证据：`001_date.command.json` 创建于 `2026-11-02T19:44:27.5787954+08:00`
- 本地 SSH 进程结束证据：`SUMMARY.json` 创建于 `2026-11-02T19:44:43.0780122+08:00`
- runner 墙钟：宿主调用约 `16.98 s`；runner 内部计量 `15.5 s`
- gate close：`2026-11-02T19:44:49.1909160+08:00`
- 审批记录完成至 SSH 开始约 `28.56 s`，满足 4 分钟限制。

仅固定 runner 命令使用了 `sandbox_permissions=require_escalated`。open、close 和后续本地证据读取均未提权。runner 只启动一次 `ssh.exe`，`shell=false`，没有重试、清理或自动重连。

固定远端命令是 `/usr/bin/date -u +%s.%N`。SSH 在建立连接前超时，returncode `255`；stdout 为空，stderr 为：

```text
ssh: connect to host 10.4.42.243 port 22: Connection timed out
```

因此服务器端 `date` 没有成功执行，无法取得服务器开始或结束时间；没有服务器写入、GPU 操作、真实数据读取，也没有接触 T8 部署目录、写域或数据根。

runner 返回后先执行 close，再读取上述证据。close 后三个授权开关均为 false，`execution_forbidden=true`。
