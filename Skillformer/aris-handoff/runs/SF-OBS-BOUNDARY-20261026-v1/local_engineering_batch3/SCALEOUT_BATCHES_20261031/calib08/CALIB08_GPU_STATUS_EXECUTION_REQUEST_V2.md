# calib08 只读 GPU 状态执行请求 v2

状态：`CROSS_MODEL_REVIEW_PASS / NOT_APPROVED / DO_NOT_EXECUTE`

合同：`SF-OBS-BOUNDARY-20261026-v1`。本请求与 calib08 上传/提取请求分开批准，
但若执行，必须位于同一次尚未释放的 calib08 占用窗口内。它不读取 DB、地图、数组、
其他用户进程明细，也不在服务器写文件；只返回 GPU 汇总字段和四项资源预检。

## 1. 固定文件

- 脚本：`gpu_status_readonly_v1.sh`
  - SHA-256：`f98701025dc22b2cc0c04c68ea14f776e35ec6f38b7aec9e36aee3610894ab1d`
- 本机执行器：`aris-handoff/tools/calib08_gpu_status_runner_v1.py`
  - SHA-256：`d1181d70c4795cb4bb45ed1a7585ac325a404aa0003d193cf1bd70535278ed57`
- policy gate：`aris-handoff/tools/update_calib08_gpu_status_gate_v1.py`
  - SHA-256：`99d392c1cad867f5537d337b1abf17311661e5bb8f2ba4a2ecebac28e9974a7b`
- Claude cross-family 复审回复：`CLAUDE_GPU_STATUS_REVIEW_RESPONSE_20261101.md`
  - SHA-256：`ca1d86c8c0b5cef147c43dfea357e3b234e21c46fc61137f890ce2ef9e3405e8`
  - 判定：`PASS`，0 blocking；审查者为 Claude Opus 5.5 / Anthropic，会话不是 fresh。

上述文件与本请求的 v1 已获跨模型复审 PASS；v2 只加入复审绑定并统一 `-I -B`。真实 policy 只能初始化完全上锁的 `calib08_gpu_status` 条目；初始化不开放任何开关，不连接服务器。GPU 汇总只反映一个时刻，且不读取进程明细，因此不能证明“没有其他计算进程”，不能替代正式 GPU 任务启动前的空闲判定。

## 2. 用户批准时必须重申

1. 本动作只运行一次，且与 calib08 control-upload/batch-extract 分开批准；
2. 另一主线当前没有服务器动作，下一次 preflight/launch 至少在 20 分钟以后；
3. calib08 的用户担保占用仍有效且尚未释放；
4. VPN 已连接，本机保持唤醒；
5. 批准原文、复审回复 SHA、本请求 SHA、runner/script/gate SHA 全部写入 approval JSON。

## 3. 固定执行方式

gate `open` 后，只对下面这一条命令请求
`sandbox_permissions=require_escalated`，理由写明“仅用于用户单独批准的 calib08 只读
GPU 状态查询”；open/close 不提权：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\calib08_gpu_status_runner_v1.py'
```

执行器用 `shell=False`，把脚本原始字节送入固定 OpenSSH 的 stdin。服务器端固定为
`nice -n 19 -> timeout 60 s -> env -i -> bash -s`。脚本先读取并校验：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

任何一项不满足，`nvidia-smi` 不启动。通过后只调用：

```text
/usr/bin/nvidia-smi --query-gpu=index,name,memory.total,memory.used,memory.free,utilization.gpu,utilization.memory,temperature.gpu,power.draw --format=csv,noheader,nounits
```

不调用 `--query-compute-apps`、`pmon`、`ps`、`lsof` 或 `/proc/<pid>`，因此不读取其他
用户的进程明细。

## 4. 证据和验收

本机唯一目录 `calib08/GPU_STATUS_ATTEMPT1` 保存 `stdout.bin`、`stderr.bin`、
`exit_code.txt` 和 `SUMMARY.json`。无论 runner 返回什么，先用 gate `close` 重新上锁，
再解读证据；另由执行者写执行方式记录，注明是否发出/看到/获批宿主提权，不确定写
“无法确定”。

`SUMMARY.status=GPU_STATUS_READ_PASS` 只是一项证据，不能单独决定验收。工程 PASS 必须同时满足：

- runner 退出 0，`SUMMARY.status=GPU_STATUS_READ_PASS`；
- stderr 完全为空；
- stdout 恰有一行四项预检、字段标题和至少一行 GPU 汇总；
- `server_write_performed=false`、`process_detail_query_performed=false`、
  `ssh_connections=1`、`retry_performed=false`；
- policy 已重新上锁，三个开关全为 false，`execution_forbidden=true`。

失败、超时、断线、预检超限、输出格式不符或状态不明：保留证据，不重试、不清理，
继续保持 calib08 占用并报告用户。GPU 状态 PASS 也不批准提取、训练或任何 GPU 任务。

