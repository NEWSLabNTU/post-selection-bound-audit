# d0b08 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_d0b08 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'd0b08' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 open、close 和验收均未提权。此前无参数 `rasdial` VPN 检查使用独立的提权请求和独立记录。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- runner returncode `0`，最终输出为 `{"accepted":40,"reason":null,"status":"COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED","unclosed_running_parent":null}`；没有重试、清理或自动重连。
- gate open 记录时间为 `2026-11-03T08:49:32.909530+08:00`；runner 返回后先 close，close 记录时间为 `2026-11-03T10:46:59.870785+08:00`。close 后 policy SHA 为 `b4c77b6803b32452f5660ca592c7486bdd9a83f8ded8e2a947970255b64792c5`，授权开关全关，随后才读取 attempt 证据。
- 40 条父日志 SSH 的本机时间范围为 `2026-11-03T08:50:39.456264+08:00` 至 `2026-11-03T10:46:42.978742+08:00`。逐条精确时间见 `LOCAL_ACCEPTANCE_V2/D0B08_SSH_GATE_TIMING_REPORT_V1.json`。
- 按固定时钟记录 offset `-242 s` 本地换算，服务器时钟范围为 `2026-11-03T08:46:37.456264+08:00` 至 `2026-11-03T10:42:40.978742+08:00`；这是固定偏移换算，不是新增服务器读取。
- runner 使用固定 Windows OpenSSH、`shell=false`；本记录不写入私钥路径。未执行 GPU 查询，GPU 当时是否空闲未知；每个 extraction argv 都含且只含一个空值 `CUDA_VISIBLE_DEVICES=`，本批未使用 GPU。

## 本地验收输入更正

- `LOCAL_ACCEPTANCE_V1` 和首次 validator 拒绝原样保留。首次拒绝原因为：验收输入沿用了 d0b05 基准计划中的旧 deferred 状态，与权威 pre-ledger revision 184 不一致。
- `LOCAL_ACCEPTANCE_V2` 仅把 deferred 集合和状态投影到固定 SHA 的 revision 184，并排除该账本中已 `ENGINEERING_ACCEPTED` 的父日志；运行证据、计划父日志、门槛、提取结果和账本均未修改。
- 固定 validator v4 对 V2 输入退出码 `0`。这不是服务器动作，也不是数据重跑。

