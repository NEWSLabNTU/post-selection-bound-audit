# 时钟条目真实 policy 初始化与 SSH 边界报告

状态：`REAL_ENTRY_INITIALIZED_FULLY_LOCKED / LOCAL_BOUNDARY_PASS / NO_SERVER_ACTION`。

## 1. Claude 重审 164

Claude Opus 5.5（Anthropic cross-family，会话不是 fresh）判定 PASS、0 blocking；回复 SHA
`e45754752d054e48f2ac3f7f003df7386f7c31e35fbd81b578c47cd40117c705`，已归档为 trace
164。Claude 重跑正式测试 13 次，其中 11 次全 PASS、2 次只在合成 −240 秒正例失败：假
进程瞬时返回，而 Windows 墙钟分辨率较粗，使验证时的年龄偶尔略小于 0。Claude 判定这
是测试偶发问题，不影响有真实 RTT 的运行。本轮按用户决定不修改测试，测试 SHA 仍为
`f5e0adbb3e3926836a7dced80629a00a27a38134e6d9bf6ebf5a1215dbabc3b5`。

## 2. 真实 policy 初始化

使用固定 `CLOCK_POLICY_INIT_V2.json`（SHA
`b877800b08250142c993ac33dae3c4a17d0c5ab9be4d938241476052e6d88833`）和真实 gate v1 的
`init` 模式，只新增 `scaleout_clock_remeasure_v1_20261101`：

- policy before：`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`；
- policy after：`13ca123c9cff482109459da5e381218961468627ac2c5a1bd93b238ddfe54bfd`；
- init audit SHA：`1d57e0f5493f118c8b2d55e32077a058f152949a58967841ecbf4b37db77f89d`；
- 其他 60 个条目完全相等；`server_connection_performed=false`；
- 三个授权开关均为 false，`execution_forbidden=true`、`active_action=null`、
  `attempts_started=0`、`result_status=NOT_STARTED`、`active_approval=null`。

初始化没有打开权限，也不是时钟执行批准。

## 3. 真实条目的 policy 副本到 SSH 边界

证据目录：`CLOCK_REAL_ENTRY_POLICY_COPY_TO_SSH_BOUNDARY_V1/`。以初始化后的真实 policy
逐字节副本作为输入，使用真实 gate v1 和真实 runner v2；approval 明确标为合成本地边界
测试。唯一替换是 runner 的 `subprocess.Popen`，替身在进程创建前抛出边界信号。

结果：

- 成功 init 后条目无需再次初始化，真实 gate 在副本上 open；
- runner v2 通过 policy、SHA、占用字段和运行时核验，精确到达一次
  `C:\Windows\System32\OpenSSH\ssh.exe` 的 Popen 边界；
- `shell=False`，远端命令精确为 `/usr/bin/date -u +%s.%N`；
- Popen 替身没有创建 SSH 进程，`server_connection_performed=false`；
- 副本随后由真实 gate close 并重新全锁；真实 policy 在边界测试前后保持
  `13ca123c…4bfd`。

`BOUNDARY_RESULT.json` SHA：
`a81f7000802e9e9c1cc6f5f2ded548a0d61ba43d67f23a1ea3dda9a2fe600312`；open/close audit SHA：
`1c4c1eafbce483ecb91ad2a608d8ceb6ac7e62947e196b682477035239bbcf76` /
`c210c8d44c71a183ed64b83b435fad78340d954bd62c72b5cf6ffc53c5e638b1`；exit code 0。

## 4. 供 Claude 起草批准文本的固定信息

冻结绑定：

| 项 | SHA-256 |
|---|---|
| 当前真实 policy | `13ca123c9cff482109459da5e381218961468627ac2c5a1bd93b238ddfe54bfd` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V3.md` | `e043dd4addd665ebc6032a311d04b8a6a7ad3580ac56ddb17dea6e84283b2ec1` |
| `scaleout_clock_runner_v2.py` | `7f6c1fbeb373bc91de52844f81e6c707495ead5dae55bd6005d6253664bea932` |
| `update_scaleout_clock_gate_v1.py` | `a4aee7bf8f152988da46a635164678c14ce3438b20e84ae09d2d2a177d7bc902` |
| `server_clock_measure_v2.py` | `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286` |
| `formal_scaleout_driver_v11.py` | `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` |
| Claude 重审回复 | `e45754752d054e48f2ac3f7f003df7386f7c31e35fbd81b578c47cd40117c705` |

未来唯一 runner 命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v2.py' 'clock-measure'
```

批准文本/approval JSON 尚未生成。用户批准时须逐字确认并固定：

1. 一个新的、非空 `occupancy_window_id`；该占用由用户担保且尚未释放；
2. 另一主线当前没有服务器动作，下一次 preflight/launch 至少 20 分钟以后；
3. 从启动前到验收和释放判断期间，不给另一主线新的服务器批准行，时间到不自动释放；
4. VPN 已连接，本机保持唤醒；
5. 批准记录完成后 4 分钟内启动；只执行上述 runner 一次，只对它请求
   `sandbox_permissions=require_escalated`；不重试、不清理、不自动重连；
6. 复审状态 PASS，并在 approval JSON 中绑定上表完整 SHA。复审回复 SHA 只写入 approval
   JSON；冻结的请求 v3 不得修改或另存新版；
7. 本次只读远端 `date`，不包括 bundle、批次、数据、GPU、训练或其他服务器动作；失败、
   断线或状态不明时停止并继续占用；
8. 时钟公式固定为 `offset - ceil(round_trip) - 30 >= -300`，余量可能只有约 30 秒；记录
   必须覆盖整批 24 小时有效期，建议在首批启动前 17 小时内测量。

## 5. 冻结文件核对

请求 v3 SHA 仍为 `e043dd4a…2ec1`；正式测试 SHA 仍为 `f5e0adbb…c3b5`。两者均未修改，
没有另存请求新版。真实 entry 当前完全上锁；本轮没有连接服务器、读取真实数据/mini/
数组、查询 GPU、安装或启动实验。
