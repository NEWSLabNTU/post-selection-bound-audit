# d0b09 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_d0b09 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b09' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 open、close 和验收均未提权。此前无参数 `rasdial` VPN 检查使用独立提权请求和独立记录。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- runner returncode `0`，最终输出为 `{"accepted":41,"reason":null,"status":"COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED","unclosed_running_parent":null}`；没有重试、清理或自动重连。
- gate open 记录时间为 `2026-11-03T11:41:23.233067+08:00`；runner 返回后先 close，close 记录时间为 `2026-11-03T13:21:50.446208+08:00`。close 后 policy SHA 为 `8c093ec282af24fd6dedc57c8d113f76ee1b6a45af0357fa84197fde461f4d19`，授权开关全关，随后才读取 attempt 证据。
- 41 条父日志 SSH 的本机时间范围为 `2026-11-03T11:42:30.881754+08:00` 至 `2026-11-03T13:21:44.290746+08:00`。逐条精确时间见 `LOCAL_ACCEPTANCE_V1/D0B09_SSH_GATE_TIMING_REPORT_V1.json`。
- 按固定时钟记录 offset `-242 s` 本地换算，服务器时钟范围为 `2026-11-03T11:38:28.881754+08:00` 至 `2026-11-03T13:17:42.290746+08:00`；这是固定偏移换算，不是新增服务器读取。
- runner 使用固定 Windows OpenSSH、`shell=false`；本记录不写入私钥路径。未执行 GPU 查询，GPU 当时是否空闲未知；每个 extraction argv 都含且只含一个空值 `CUDA_VISIBLE_DEVICES=`，本批未使用 GPU。
- approval/open/close audit SHA：`82ca39c9d2d619ce77eb95fdb3bf57084927405b39f5427d2f053f660aa8ac8b` / `aca9f5e528db5ad957433f2fa50ef33cd59ade2a2f76184440231f373bf884e1` / `310475a27813ddab63a353a9215a9f557f63d799e8c2f5980d2c31e8ab5a6353`。

## 本地验收输入

- `LOCAL_ACCEPTANCE_V1` 仅由固定本机证据、固定 SHA 时间线和 D0 账本 revision 264/346 生成；没有连接服务器或打开数值数组。
- deferred 列表直接由固定 pre-run ledger revision 264 投影：仅保留历史首个 D0 `2021.05.14.00.01.18_veh-30`，状态 `NOT_STARTED`、原因 `legacy_first_d0_pending_receipt_import`。
- 固定 validator v4 退出码 `0`；这不是服务器动作，也不是数据重跑。
