# 三个轻量服务器动作的执行请求 v5（未批准，不可执行）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / POLICY_ENTRY_NOT_YET_ADDED`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 范围

| 动作 | 做什么 | 写服务器 | 读数据 | 本机上限 | 远端上限 |
|---|---|---|---|---|---|
| `tool-upload` | 一条 SSH 送一个脚本：新建 `tools/scaleout_v2`，写入 worker v11、supervisor v9、回执 v3、握手探针 v2，逐个核对 SHA，mode 400 | 只写这个新目录 | 否 | 120 秒 | `timeout -k 5 60` |
| `clock-measure` | 一条 SSH 只运行 `date -u +%s.%N`，本机单调时钟夹住 | 否 | 否 | 30 秒 | 无（`date` 本身立即结束） |
| `handshake-probe` | 启动探针，走一次真实的 READY 和 GO | 否 | 否 | 150 秒 | `timeout -k 5 120` |

三个动作都不打开 DB、GPKG、数组或标签，命令里都没有另一主线的路径，也不访问它的 `data/h5` 或 `runtime`。

## 2. 开始前的条件

全部满足才开 gate：

1. **占用约定。** 另一主线已明确确认：在收到科研线的释放通知之前，不启动 preflight 或 launch。时间到了也不自动释放。用户把原话交给执行者，写入批准记录 `user_approval_verbatim`。规则见 `ISOLATION_BASIS_V5.md` 第 2 节。
2. 另一主线当前没有服务器动作。它的 preflight 或 launch 工具运行约 30–33 分钟，全程都算在运行中。
3. 原定的下一次 preflight 或 launch 至少 20 分钟以后才开始。
4. VPN 已连接。

**确认之后 4 分钟内必须启动 runner；超过就重新确认。**

远端命令最晚可能在 ssh.exe 被杀的那一刻才开始，然后走满自己的上限，所以这些命令最坏结束时间（从确认算起）是：

| 动作 | 确认到启动 | 本机上限 | 杀进程等待 | 远端上限 | 合计 |
|---|---:|---:|---:|---:|---:|
| `tool-upload` | 240 | 120 | 10 | 65 | 435 秒 |
| `handshake-probe` | 240 | 150 | 10 | 125 | 525 秒 |
| `clock-measure` | 240 | 30 | 10 | — | 280 秒 |

这个表只约束我们启动的命令，不约束外层 sshd。sshd 由占用约定兜底。

## 3. 批准后的流程

1. 用户确认第 2 节的条件，并批准该动作的第 n 次。
2. 用 gate v7 `open`。gate 只打开该动作的硬编码开关。`handshake-probe` 要求 `tool-upload` 已 PASS。open 的 audit 写完之后 policy 才变更。
3. 只运行一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_light_runner_v4.py' '<action>'
```

4. 返回后先用 gate v7 `close` 上锁，再读证据。
5. 按第 5 节判断是否可以释放，告诉用户。
6. 验收并写复审回复后，用 gate v7 `record-result` 登记。未登记不能开下一次。PASS 后该动作不能再开。

## 4. 验收

每个动作都保存 `*.command.json`（实际 argv）、`*.stdout.bin`、`*.stderr.bin`、`*.outcome.json`（退出码、传输错误、起止时间）和 `SUMMARY.json`。验收必须看这些证据，不能只看 `*_PASS_PENDING_ACCEPTANCE`。

- `tool-upload`：returncode 0，无 transport error，stdin 完整送出，stderr 空；服务器回读证明每个文件的 SHA、mode 400、单硬链接。
- `clock-measure`：returncode 0，stderr 空，输出格式正确，往返不超过 10 秒。写出 `clock_measurement.json`，driver 的 `validate_clock_measurement` 能接受；offset 不慢于 −300 秒且满足误差预算，否则不能用于批次。
- `handshake-probe`：探针 stdout 以固定 worker SHA 的 READY 行开头，收到 GO，stderr 空，结果 `go_accepted=true`、`data_opened=false`、`files_written=false`，READY 到 GO 少于 10 秒。

## 5. 释放和停止

**可以释放：** runner 已返回，gate 已 close，ssh 退出码不是 255，`transport_error` 为空，没有超时被杀，上传的 stdin 完整送出。远端脚本自身失败但连接正常结束，动作算失败，仍可释放。

**不释放：** ssh 退出码 255、传输错误、超时被杀、连接断开、VPN 掉线、本机睡眠或关机、runner 没有正常返回、证据不完整。执行者立刻告诉用户，不自动连接服务器。如何解除见 `ISOLATION_BASIS_V5.md` 第 2 节。

**动作失败时：** 预检超限、目录已存在、SSH 失败、SHA 或 mode 不符、超时，都保留证据并停止，不重试，不清理，不放宽。`tool-upload` 失败后目录可能已存在，第二次尝试会被脚本拒绝；是否换目录重来由用户决定。

本请求不授权批次控制文件上传、提取、loader、GPU 或科学分析。
