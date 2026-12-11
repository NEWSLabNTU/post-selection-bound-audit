# T7 共存时钟条目初始化与批准信息 v1

状态：`INITIALIZED_FULLY_LOCKED / NOT_APPROVED / NOT_EXECUTED`。

## 1. Claude 复审 165

- 判定：`PASS`，0 blocking，8 non-blocking。
- 回复 SHA-256：
  `8ed08426e141aae14fe9f42f4ba432ba1b1c030420faecb7a642bd774a67cb2a`。
- reviewer 自报 Claude Opus 5.5 / Anthropic，相对 Codex 作者记 cross-family；**会话不是
  fresh**。同一会话提出过共存方案、本轮范围和先前不准确的 token 表述，已披露。
- reviewer 重跑 Windows 测试、额外 approval 负例和 WSL 合成 CUDA token 链；未连接服务器、
  读取真实/mini/数组、T7 状态或修改 policy。
- trace：`.aris/traces/experiment-bridge/2026-10-27_run02/165-t7-coexistence-gates-claude-cross-model-review.*`。

## 2. 真实 policy 初始化结果

固定输入：

| 项 | SHA-256 |
|---|---|
| 初始化前真实 policy | `13ca123c9cff482109459da5e381218961468627ac2c5a1bd93b238ddfe54bfd` |
| `CLOCK_POLICY_INIT_V3.json` | `1cc74c3fa563bd1ef745c71b00be2f061c17fe049f2ea25c454662271a30b197` |
| `update_scaleout_clock_gate_v2.py` | `267e905579d6ead7864013ac5524b23806d111731180090c89bc37a91d5c1e96` |

gate v2 的 `init` 只新增
`scaleout_clock_remeasure_v2_t7_coexistence_20261101`，结果：

- 初始化后真实 policy SHA-256：
  `75e0ea5e7ace54505317254d9df1a3ceb5cd220c3495247caa611ebe77768935`；
- `execution_forbidden=true`；
- `active_action=null`；
- `attempts_started=0`，`result_status=NOT_STARTED`；
- `clock_measure_authorized=false`；
- `runner_action_execution_authorized=false`；
- `server_connection_authorized=false`；
- 非目标的 61 个条目相等；没有服务器连接。

初始化 audit SHA-256：
`aef962436fc6beef539b40d53577f06f519d58fd1cdacb780336bf4ad2f2d494`。

旧条目 `scaleout_clock_remeasure_v1_20261101` 仍为
`execution_forbidden=true`、`active_action=null`、attempts 0，三个开关全 false；按用户决定不再
使用。

## 3. 真实条目 policy 副本到 SSH 边界

测试使用初始化后的真实 policy 字节副本、真实 gate v2 和真实 runner v3。只替换
`subprocess.Popen`，捕获到：

- 固定 Windows `ssh.exe`；
- `shell=False`；
- 远端命令恰为 `/usr/bin/date -u +%s.%N`。

副本随后由真实 gate close，目标条目恢复全锁；旧条目也保持全锁。真实 policy 在测试前后均为
`75e0ea5e…8935`，没有创建 SSH 进程。

第 1 次测试因深层 evidence 路径超过 Windows 路径能力，在写本地 command 证据前失败；原样
保留，不能算边界 PASS。v2 仅把 runner record 放入工作区根下的自动清理短临时目录，第 2 次
PASS：

| 项 | SHA-256 |
|---|---|
| 测试 v1 | `ad3023bb391cf1dab087118bbb4a6a21a830cce756b8d3b11b773ada4287b370` |
| 短路径启动 v2 | `765f435324ffc6a30152dc1b0ba2480076e4ec9cbcccaacf71f6968e7e2bdb60` |
| attempt 2 `test_result.json` | `bf1a5cfa484bb8ad9b86a2e9916e493e2f4a8a576cae53c6d6df5dcb52d63613` |
| attempt 2 stdout | `66871b8a2c7c3f8067860f9660f097acd65d055561eb825d4e4b68c12485ee9e` |
| attempt 2 stderr（空） | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| attempt 2 exit-code（0） | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |

## 4. 下一步批准必须绑定的信息

固定对象：

| 项 | 值 |
|---|---|
| policy SHA-256 | `75e0ea5e7ace54505317254d9df1a3ceb5cd220c3495247caa611ebe77768935` |
| policy entry | `scaleout_clock_remeasure_v2_t7_coexistence_20261101` |
| approval schema | `skillformer_scaleout_clock_remeasure_user_approval_v2_t7_coexistence` |
| request SHA-256 | `1c1d9a30986fc5ca8cee02359f36de81788088c46ac493490a580062c7e7121e` |
| runner SHA-256 | `2cb8c8ec6a4d5750437d8d05de60793253803f8d8f02930d92a35ac23f47ab33` |
| gate SHA-256 | `267e905579d6ead7864013ac5524b23806d111731180090c89bc37a91d5c1e96` |
| clock tool SHA-256 | `c671beef189a070a87a94aa1d6e6020a382a3b941da7160e154868904f5b5286` |
| driver formula source SHA-256 | `49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d` |
| Claude review status | `PASS` |
| Claude review response SHA-256 | `8ed08426e141aae14fe9f42f4ba432ba1b1c030420faecb7a642bd774a67cb2a` |

固定 runner 命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v3.py' 'clock-measure'
```

未来用户批准还须逐字确认：

1. 一个符合 `[A-Za-z0-9][A-Za-z0-9._-]{0,79}` 的占用窗口编号；占用由用户担保且尚未释放；
2. VPN 已连接、本机保持唤醒；
3. `other_mainline_server_action_running_user_confirmed=false` 时，两个 T7 共存字段必须为 null；
4. true 路径应准确写成“T7 已启动且未确认结束”，并逐字绑定既定共存决定与回复 SHA；该路径的
   “下一次 preflight/launch 至少 20 分钟”仅指 T7 之外的新动作；
5. 请求 v4 的三个禁入时刻继续有效；Claude 建议批准时把“前后”落实为每个时刻前后至少
   5 分钟，不能只依赖请求中的 50 秒硬下限；
6. 只对上面唯一 runner 命令申请 `sandbox_permissions=require_escalated`；gate open/close 不
   提权；runner 返回或提权拒绝后必须先 close 再读证据；
7. 单次执行、无重试、无清理、无自动重连；本次初始化本身不授权测量。

`SERVER_CLOCK_REMEASURE_REQUEST_V4.md` 在本轮前后 SHA 均为
`1c1d9a30986fc5ca8cee02359f36de81788088c46ac493490a580062c7e7121e`，未修改、未另存新版。

批次 gate v9 的真实条目本轮没有初始化；它仍等待真实 bundle。
