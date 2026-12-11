# T7 共存 gate／时钟请求／首批约束：本地准备与测试报告 v1

状态：`LOCAL_PREPARED / TESTED / PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / DO_NOT_EXECUTE`。

## 1. 本轮边界与结论

本轮只做本地版本化实现、请求草案和合成测试。没有连接服务器，没有读取真实数据、mini、
数组、T7 的 `terminal.json`、`ps` 或 T7 目录中的任何文件，也没有修改真实
`execution_policy.json`。真实 policy 在本轮前后 SHA-256 均为
`13ca123c9cff482109459da5e381218961468627ac2c5a1bd93b238ddfe54bfd`。

用户决定接受 SkillFormer 的 CPU 提取和时钟测量与既有 T7 重叠，并接受 T7 吞吐读数被
污染、内存争用无法排除。另一主线回复只作为用户给定的共存依据，不是本线重新核实的科学
结论；文件 SHA-256 已核为
`a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`。

新实现没有改变既有资源、读盘、rchar、输出、超时、I/O、load、内存、一次性尝试或结果
状态机。它只增加一条 fail-closed 的 T7 共存批准分支，并保留原来的“没有另一主线动作”
分支。

## 2. 新版本实现

### 2.1 全量批次 gate v9

`update_execution_policy_gate_v9.py` 固定加载 gate v8 的精确字节；v8 SHA 不符即拒绝。
approval schema 增加两个字段：

- `t7_coexistence_user_verbatim`；
- `t7_coexistence_reply_sha256`。

当 `other_mainline_server_action_running_user_confirmed=false` 时，两字段必须均为 `null`，其余
规则完全沿用 v8。当该字段为 `true` 时，必须同时逐字匹配用户共存决定和固定回复 SHA；任一
缺失或改变即拒绝。v8 的 20 分钟 control-upload、60 分钟 batch-extract 窗口、动作顺序、
授权开关集合、一次尝试、close 和 record-result 逻辑不变。

### 2.2 时钟 gate v2 与 runner v3

时钟 gate v2 固定加载 gate v1 的精确字节，仅作相同的 false/true 两分支扩展。时钟 runner
v3 固定加载 runner v2，并独立复核 approval 的共存字段、request/gate/runner 绑定；不能只依赖
gate 已经检查。新条目名称固定为
`scaleout_clock_remeasure_v2_t7_coexistence_20261101`。`CLOCK_POLICY_INIT_V3.json` 只是待审
初始化材料，未作用于真实 policy。

### 2.3 占用与三个禁入时刻

两份请求均写明：占用只表示用户不再给另一主线新的批准行；既有 T7 继续运行，并可能在其
已获批流程中自行开始训练。T7 之外出现新的另一主线动作，必须另行确认。

时钟 SSH、control-upload 和每个提取 worker SSH 均不得覆盖或跨越以下 Asia/Shanghai 时刻：

- `2026-11-01 20:30:00`；
- `2026-11-01 22:30:00`；
- `2026-11-02 09:00:00`。

时钟请求按 40 秒运行上限加 10 秒 kill wait 设启动隔离；首批草案因现有 driver 不会在上述
时刻自动暂停，要求完整批准运行窗按 `23,040 s` 极端串行上界放入相邻禁入时刻之间，否则
拆批。最终报告须给出起止时间，由用户转告另一主线。

### 2.4 `CUDA_VISIBLE_DEVICES=` 的真实位置

现有 driver 写出的 `worker_argv.json` 是外层
`ssh.exe -> formal_scaleout_remote_worker_v12.py` 调用，字节事实是它不直接含 CUDA token。
内层固定 SHA 的 `worker_request.json/extraction_argv` 才在 `/usr/bin/env -i` 与 Python 之间
恰好包含一次空值 token `CUDA_VISIBLE_DEVICES=`，remote worker v12 会先核 request SHA，再
逐项比较完整 argv。

因此首批验收项写成逐父日志核对完整绑定链：
`worker_argv -> worker_request(path,SHA) -> extraction_argv token count/value`。不得把内层字段
冒充外层文件；若 Claude 认为这仍不满足用户要求，应判 BLOCK，不能在记录中虚称通过。

## 3. 本地测试

测试解释器为
`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`，使用 `-I -B`。
测试使用真实新 gate、真实 clock runner v3、真实 batch runner v2、真实 driver v12、真实
remote worker v12 和真实 policy 的逐字节副本。网络创建点只替换 `subprocess.Popen`；没有
替换 gate、runner 或 driver，也没有产生 SSH 进程。

### 3.1 gate／runner 基础边界

- attempt 1：v1 测试 7 项已通过，随后因测试类提前删除共享临时根而有 6 项未运行；exit 1，
  只判测试生命周期失败。
- attempt 2：v2 只修共享临时根生命周期；13/13 PASS，exit 0，耗时 0.666 秒。覆盖时钟与
  control-upload 的 false/true 正例、共存文本/SHA/伪夹带/旧 20 分钟门槛负例，以及真实
  remote worker v12 的空 CUDA token 位置。

attempt 2 证据：stdout SHA
`df3529d5fd9f9ec3e49c01cc89f3860306080e858c139954082733aeb8fcdaf6`，stderr SHA
`55dd5a36aa38d5307f599ab12d70074be2c2529949445524d7ebb276c723b8ae`，exit-code SHA
`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

### 3.2 真实 batch-extract 到 worker SSH 边界

为避免用 control-upload 冒充提取，本包另加真实 `run_batch` 路径：

- attempt 3：`python -I` 没有脚本目录，测试模块导入失败；exit 1，未进入被测逻辑。
- attempt 4：已进入 gate/driver，但全局 `Popen` 首先截获 Python 的 Windows 平台识别探针
  (`shell=True`)，未到 worker SSH；exit 1。
- attempt 5：平台探针已预热，随后因深层临时路径超过 Windows 路径能力，在写 driver
  本地证据时失败；未到 worker SSH，exit 1。
- attempt 6：只将一次性临时根改为工作区根下的短路径；3/3 PASS，exit 0，耗时
  120.749 秒。false 与 true 两条路径均经过真实 gate、control PASS 状态转换、真实 runner
  v2、真实 driver v12 的固定 60 秒首父日志冷却，并到达 `ssh.exe`、`shell=False` 的 worker
  创建点；第三项确认 batch-extract 的 59 分钟窗口拒绝。测试结束后短临时根已删除。

attempt 6 证据：stdout SHA
`8c0db6d5652be8c64ea3e1d63def9b135f77f9bd2585d11ff2b13f0c7ee3c032`，stderr SHA
`985609618032145265fb0ec21ef68fa7acf2f9f7eeeb7f9c5ebed8b8bd79e2b7`，exit-code SHA
`9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa`。

该测试使用真实格式的合成 plan/evidence，不是尚未生成的首批真实 runtime bundle；它证明
控制流和边界，不授权真实数据读取，也不证明 8 个父日志计划可执行。

## 4. 固定 SHA

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/update_execution_policy_gate_v9.py` | `79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` |
| `aris-handoff/tools/update_scaleout_clock_gate_v2.py` | `267e905579d6ead7864013ac5524b23806d111731180090c89bc37a91d5c1e96` |
| `aris-handoff/tools/scaleout_clock_runner_v3.py` | `2cb8c8ec6a4d5750437d8d05de60793253803f8d8f02930d92a35ac23f47ab33` |
| `SERVER_CLOCK_REMEASURE_REQUEST_V4.md` | `1c1d9a30986fc5ca8cee02359f36de81788088c46ac493490a580062c7e7121e` |
| `CLOCK_POLICY_INIT_V3.json` | `1cc74c3fa563bd1ef745c71b00be2f061c17fe049f2ea25c454662271a30b197` |
| `FIRST_8_D0_T7_COEXISTENCE_EXECUTION_REQUEST_DRAFT_V1.md` | `b9b3dad8870460ce2d5f662cfc212f87dfe4b51d7b2376eee04606bf1b925bd9` |
| 基础测试 v1 | `5586cdccba672c618f44aabee3cc753a76cb3743cc7bb85ac5cb6f7746d81559` |
| 生命周期修复测试 v2 | `53df372b3a51552190d4fb32a64ac40de2506ea10387d0d62b7f9ce754ef00dd` |
| 提取边界主体测试 v3 | `73a52462e7d3569e7c23afcfdf498fbcf8396cd40562fc6c4f641354ee7dba43` |
| 隔离启动入口 v4 | `a2af1133ce932d1590519c6dc63d4803180b0dc2d8592e30a515408d8d53558c` |
| 平台探针入口 v5 | `e190e948dbd2f032558d75cc8feadf96af244500bb418dcb9b88e9f210840400` |
| 短临时根入口 v6 | `a2d4e80a4847f0787475d9587b0bce1322ea65ae0c355470a0b6363cf8c123e1` |

## 5. 未解锁事项

Claude PASS 前不初始化时钟新条目，不初始化任何首批条目，不生成真实 runtime bundle，不连接
服务器。即使 Claude PASS，仍须用户分别决定真实条目初始化、时钟批准与全量批次批准；本包
本身不构成任何执行授权。
