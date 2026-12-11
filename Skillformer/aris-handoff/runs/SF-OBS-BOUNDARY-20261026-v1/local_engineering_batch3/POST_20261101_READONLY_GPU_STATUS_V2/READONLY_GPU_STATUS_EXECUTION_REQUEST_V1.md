# 通用只读 GPU 状态执行请求 v1

状态：`PENDING_CROSS_MODEL_REREVIEW / NOT_APPROVED / DO_NOT_EXECUTE`

合同：`SF-OBS-BOUNDARY-20261026-v1`。本请求不绑定 calib08 或任何特定父日志/批次。
它只能在用户已经批准、由用户担保且**尚未释放**的一次服务器占用窗口内使用，并且
GPU 状态动作本身仍须用户单独逐字批准。复审 PASS、已有占用窗口或 policy 初始化均不
替代这次单独批准。

## 1. 固定文件

- 只读脚本：`gpu_status_readonly_v2.sh`
  - SHA-256：`61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c`
- 本机 runner：`aris-handoff/tools/readonly_gpu_status_runner_v2.py`
  - SHA-256：`31b9d0fc52994fac2dc808a67a4f015c661ce5452375044266a64b87eb57ac13`
- policy gate：`aris-handoff/tools/update_readonly_gpu_status_gate_v2.py`
  - SHA-256：`444b351d4835d9d9277a1d17b6115c2813d9251fe4af5ac9bf7d55583d337041`
- policy 条目名：`readonly_gpu_status_v2`；schema：
  `skillformer_readonly_gpu_status_action_v2`。

本请求文件冻结后，其完整 SHA 必须同时写入 init JSON 的
`approved_request_document_sha256`、policy 条目的同名字段和每次 approval JSON 的
`request_document_sha256`。runner 读取的 `REQUEST` 正是本文件；三处不完全一致即在 SSH
前拒绝。本请求在 cross-model 重审 PASS 前不得初始化真实 policy 条目；初始化也只能写入
完全上锁的新条目，不能打开任何开关。

## 2. 每次单独批准必须固定的占用事实

approval JSON 必须使用 schema `skillformer_readonly_gpu_status_user_approval_v2`，且包含：

1. 用户批准原文和 `attempt_number=1`；
2. 用户为当前占用窗口指定的非空 `occupancy_window_id`；
3. `occupancy_hold_user_guaranteed=true`；
4. `occupancy_released_user_confirmed=false`；
5. 另一主线当前没有服务器动作，并确认下一次 preflight/launch 至少在 20 分钟以后；
6. 本请求、runner、script 和复审回复的完整 SHA，以及 `review_status=PASS`。

任一事实缺失、占用已经释放、请求与 policy 不一致或动作已经消费，gate/runner 都拒绝。
旧 calib08 GPU v2 批准不能复用。

## 3. 固定执行方式

在真实 policy 已按本请求 SHA 初始化并保持全锁、用户为当前未释放占用窗口单独批准后，
先用 gate `open`。只对下面这一条 runner 命令请求
`sandbox_permissions=require_escalated`；init/open/close 不提权：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\readonly_gpu_status_runner_v2.py'
```

runner 用 `shell=False`，将脚本原始字节送入固定 OpenSSH stdin。服务器端固定为
`nice -n 19 -> timeout 60 s -> env -i -> bash -s`。四项预检保持不变：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

预检通过后只运行：

```text
/usr/bin/nvidia-smi --query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu,utilization.memory,temperature.gpu,power.draw --format=csv,noheader,nounits
```

不查询 compute-apps、`pmon`、`ps`、`lsof` 或 `/proc/<pid>`；不写服务器文件，不读 DB、
地图、数组、`data/h5` 或 `runtime`。

## 4. 证据、关闭和验收

唯一证据目录为本地
`POST_20261101_READONLY_GPU_STATUS_V2/GPU_STATUS_ATTEMPT1`。无论 runner 返回什么，均先
用 gate `close` 重新上锁，再解释证据。工程 PASS 必须逐项满足：

- runner exit 0，summary schema 为 `skillformer_readonly_gpu_status_summary_v2`，状态为
  `GPU_STATUS_READ_PASS`；
- stderr 完全为空，stdout 恰含一行预检、字段标题和至少一行 GPU 汇总；
- summary 的 `occupancy_window_id` 与批准一致，hold 为 true、released 为 false；
- `server_write_performed=false`、`process_detail_query_performed=false`、
  `ssh_connections=1`、`retry_performed=false`；
- policy 重新全锁，三个动作开关均为 false、`execution_forbidden=true`。

失败、超时、断线、预检超限、输出不符或状态不明：保留证据，不重试、不清理、不自动
连接。GPU 汇总只是一个时刻的只读工程信息，不能证明“没有其他计算进程”，也不批准 GPU
任务、提取、训练或任何后续服务器动作。是否释放占用仍由对应批次的释放规则和用户决定。
