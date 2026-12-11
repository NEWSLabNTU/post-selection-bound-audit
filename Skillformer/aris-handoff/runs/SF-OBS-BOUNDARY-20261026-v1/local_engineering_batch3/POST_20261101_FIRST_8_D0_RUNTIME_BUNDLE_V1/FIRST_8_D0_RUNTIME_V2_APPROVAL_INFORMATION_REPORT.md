# 首批 8 个 D0 runtime v2：初始化结果与批准信息

状态：`REAL_ENTRY_INITIALIZED_AND_LOCKED / LOCAL_BOUNDARY_PASS / UNAPPROVED / DO_NOT_EXECUTE`。

本轮只做本地 policy 初始化和 policy 副本测试。没有连接服务器、打开真实 gate、读取真实数据或
mini、读取 T7 的 `terminal.json`／`ps`／目录、查询 GPU，或修改真实 plan、控制文件和 D0 账本。

## 1. Claude 复审 167

- 结论：`PASS`，0 blocking，5 项 non-blocking。
- canonical 回复 SHA-256：
  `4b25d28ceae06676f288bc1f5064816a89c2aef4c4f3bb032e1952f48df8a0fe`。
- reviewer：Claude Opus 5.5 / Anthropic，cross-family；会话不是 fresh，且该会话指定过本次时间安排。
- 已归档 trace 167；该 PASS 只允许用户决定初始化全锁条目，不授权任何服务器动作。

## 2. 真实 policy 初始化

使用固定 gate v9 SHA-256
`79ec1f7b9cba5387e760796b029852617069b9e138bf0ebc4940c29e7dbc71ae` 和
`FIRST_8_D0_RUNTIME_POLICY_INIT_V2.json` SHA-256
`c02f5a9612c5e57b428fba40f69e22adfce63a153fbcc2ed1c6a9eec86f3e4dd`，以 `init` 模式新增：

```text
scaleout_batch_full_d0_batch01_runtime_v2
```

policy SHA-256：

```text
before  f06bfcd671a2048504b08564871655938a6aa22814ee003dbd0a6528a2bed307
after   1f07d5816753927f8f15156bd3a3066a6634911d07784000898dd8cb33195c46
```

init audit SHA-256：
`c92960c2f8cf56c21350f7780d0a1f433bf641c1c8058e21aee8f4a24107bb42`。audit 证明其他 62 个
policy 条目相等、没有服务器连接。新条目 `execution_forbidden=true`、`active_action=null`，全部
授权开关 false；`control-upload` 和 `batch-extract` 都是 attempts 0、`NOT_STARTED`，没有 active
approval。21:05 前没有打开真实 gate。

固定文件初始化前后未变：

- 执行请求 v2：`bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`；
- plan：`5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`；
- manifest：`4a4d1353558c7aad9a2ae08f84fabab253bf8bc643ce27cb1a3ca0fd7fe284a6`；
- control-upload script：`218ea8c9beebb991b3bc00efa737736df9bec8ae8b0a563b517334bcfbcb75c4`；
- D0 ledger revision 8：`b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`。

## 3. 初始化后真实条目副本的 SSH 边界测试

最终测试入口 `test_real_first8_initialized_entry_to_ssh_boundary_v8.py` SHA-256
`617d22e3602cdd73872420a2b7ed76689ff03d3906d88d632ee6a8ff645c62ea`；Windows Python 3.9
`-I -B` 运行退出 0。结果 SHA-256
`55bd2aea82f32766b81ac31118fb487a4647d321ba21850afc3e84fbf80b9f52`，状态 PASS。

测试从初始化后的真实 policy 字节创建独立副本；真实 gate 的 open/close 只作用于副本。它确认：

1. 全锁真实条目的所有固定绑定与 init 一致；
2. 未改字节的真实 plan 和真实时钟记录通过真实 driver `validate_plan`，cutoff 为 21:32；
3. control-upload 的真实 runner 到达 `ssh.exe`、`shell=False` 的 SSH 创建边界；
4. batch-extract 的真实 gate v9、runner v2、driver v12 到达首个 worker SSH 创建边界；
5. 8/8 `worker_argv → worker_request(path,SHA) → extraction_argv` 中
   `CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；
6. 没有实际创建 SSH；真实 policy、plan 和权威 ledger 前后不变。

为防测试改动权威账本，worker 边界分支只在 policy 副本中把 approved plan SHA 同步到一个
派生 test plan；该 test plan 相对真实 plan 只把 ledger path/SHA 指向账本副本。真实 plan 已在
此替换之前按原 SHA 单独通过 validator。

v5–v7 的失败证据保留：依次为派生 plan binding 未同步、JSON 排序破坏 action registry 顺序、
Windows 临时证据路径过长；均是测试夹具问题，均未连接服务器或改变真实状态。v8 只保留顺序并
缩短临时根后 PASS。

## 4. 未来批准必须绑定的信息

共同固定值：

- policy SHA-256：`1f07d5816753927f8f15156bd3a3066a6634911d07784000898dd8cb33195c46`；
- request SHA-256：`bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`；
- runner v2 SHA-256：`e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`；
- plan SHA-256：`5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`；
- Claude PASS SHA-256：`4b25d28ceae06676f288bc1f5064816a89c2aef4c4f3bb032e1952f48df8a0fe`；
- action attempts：`control-upload=1`，上传验收并登记 PASS 后才可 `batch-extract=1`；
- approval schema：`skillformer_scaleout_batch_user_approval_v2_t7_coexistence`。

用户批准时还必须按当时事实明确：

1. occupancy window id、窗口尚未释放、用户不给另一主线新的批准行且时间到不自动释放；
2. T7／另一主线状态二选一：
   - 没有另一主线服务器动作：`other_mainline_server_action_running_user_confirmed=false`，两项 T7
     coexistence 字段为 null；或
   - 既有 T7 正在运行：填 true，并绑定用户既有共存决定原文与另一主线回复 SHA
     `a70a32f1bb99aedfbf26bf891551d74d59b68e9387f410bd078474a507ad0b5c`；
3. T7 外下一次新动作距离 control-upload 至少 20 分钟、距离 batch-extract 至少 60 分钟；
4. VPN 已连接、本机保持唤醒；失败／断线／状态不明继续占用；
5. 只对两条 runner 命令分别申请 `sandbox_permissions=require_escalated`，分别写执行方式记录；
6. 不重试、不清理、不自动重连、不放宽门槛；上传不 PASS 就不运行提取。

时间条件必须逐字进入批准：**21:05 前不得打开真实 gate；只允许在 21:05–21:20 启动；若
21:20 前没有有效批准，本 bundle 失效，不运行也不自行改时间。** SSH 不得覆盖
20:55–21:05 或 22:25–22:35。driver 新父日志启动 cutoff 为 21:32。

两条固定命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v2' 'control-upload'
```

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v2' 'batch-extract'
```

Claude 的 non-blocking 风险必须保留在知情判断中：预计约 7 个而非保证 8 个完成；31 分 02 秒
不含上传和验收；上传 load1 超过 24 会用掉本次机会并停止；这是 v12 服务器链和真实提取器 v5
在该链上的第一次真实运行。本报告不构成批准。
