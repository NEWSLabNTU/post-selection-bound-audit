# 三个轻量服务器动作的执行请求 v2（未批准，不可执行）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / POLICY_ENTRY_NOT_YET_ADDED`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 范围

| 动作 | 做什么 | 写服务器 | 读数据 | 上限 |
|---|---|---|---|---|
| `tool-upload` | 新建 `tools/scaleout_v2`，上传 worker v11、supervisor v7、回执 v3、握手探针 v2，逐个核对 SHA，mode 400 | 只写这个新目录 | 否 | 共用预算 780 秒 |
| `clock-measure` | 一次 SSH 只运行 `date -u +%s.%N`，本机单调时钟夹住 | 否 | 否 | 30 秒 |
| `handshake-probe` | 启动探针，走一次真实的 READY 和 GO | 否 | 否 | 150 秒 |

三个动作都不打开 DB、GPKG、数组或标签，命令里都没有另一主线的路径，也不访问它的 `data/h5` 或 `runtime`。窗口都是 20 分钟，算法见设计 v10 第 3 节。

## 2. 批准后的流程

1. 用户确认另一主线当前没有服务器动作，下一次 preflight 或 launch 至少 20 分钟以后，并批准该动作的第 n 次。
2. 确认之后 4 分钟内必须启动 runner；超过就重新确认。
3. 用 gate v7 `open`。gate 只打开该动作的硬编码开关。`handshake-probe` 要求 `tool-upload` 已 PASS。open 的 audit 写完之后 policy 才变更。
4. 只运行一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_light_runner_v2.py' '<action>'
```

5. 返回后先用 gate v7 `close` 上锁，再读证据。
6. 验收并写复审回复后，用 gate v7 `record-result` 登记。未登记不能开下一次。PASS 后该动作不能再开。

## 3. 验收

- `tool-upload`：每步 returncode 0，无 transport error；finalize 回读证明每个文件的 SHA、mode 400、单硬链接。
- `clock-measure`：returncode 0，stderr 空，输出格式正确，往返不超过 10 秒。写出 `clock_measurement.json`，driver 的 `validate_clock_measurement` 能接受；offset 不慢于 −300 秒且满足误差预算，否则不能用于批次。失败时保留 `ssh.stdout.bin`、`ssh.stderr.bin` 和 `ssh_outcome.json`。
- `handshake-probe`：探针 stdout 以固定 worker SHA 的 READY 行开头，收到 GO，stderr 空，结果 `go_accepted=true`、`data_opened=false`、`files_written=false`，READY 到 GO 少于 10 秒。

## 4. 停止

预检超限、目录已存在、SSH 或 SCP 失败、SHA 或 mode 不符、超时、上传预算用尽：保留证据并停止，不重试，不清理，不放宽。本请求不授权批次控制文件上传、提取、loader、GPU 或科学分析。
