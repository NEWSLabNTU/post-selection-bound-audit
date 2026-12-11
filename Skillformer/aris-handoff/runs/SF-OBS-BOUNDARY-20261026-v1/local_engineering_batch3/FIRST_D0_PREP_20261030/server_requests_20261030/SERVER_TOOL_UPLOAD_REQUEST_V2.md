# 服务器工具上传请求 v2（已修复传输；仅准备，尚未提交批准）

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：上传 stat v1、地图 v2、监督器 v4 到本线工作目录  
状态：`PREPARED_NOT_SUBMITTED / FRESH_REVIEW_REQUIRED / NOT AUTHORIZED / NOT EXECUTED`

本文件取代 v1 申请作为未来候选；`SERVER_TOOL_UPLOAD_REQUEST_V1.md` 原样保留，因其 `Get-Content -Raw | ssh` 传输会改变脚本字节，不得执行。

## 1. 传输修复与本机证据

固定执行器：

- `aris-handoff/tools/first_d0_server_request_runner_v2.py`
- SHA-256：`14964b6479bddcc1d54b89297bf26155a22dca94170888313c98ade6e88fb6f5`
- 方式：Python `subprocess.Popen`，`shell=False`；脚本以 `rb` 打开，原始字节逐块写入 SSH stdin；直接读取子进程 returncode；每一步 stdout/stderr 分别以二进制文件落盘。

实际解释器固定为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe
CPython 3.9.13
```

本机 WSL 证明报告 `RAW_TRANSPORT_PROOF_V1_20261030/REPORT.json` SHA-256 为 `5446466655987233b28319cf99e9b637fc003200f0b0ebeae6c1ac0eafbd479f`：238 B 脚本的文件、发送和接收 SHA 完全一致；exit 0 原样返回 0，exit 7 原样返回 7。

## 2. 冻结输入

| 文件 | SHA-256 |
|---|---|
| `aris-handoff/tools/stat_first_d0_shards_v1.py` | `ed99714ad643f5866a41b4e6ffe2692fcda7b9a0b90b80a619d188f815308f32` |
| `aris-handoff/tools/verify_server_parent_map_v2.py` | `c3a1c744f05646bb5dacea5f9e16c9f94408782b21651a5e0709822f81676294` |
| `aris-handoff/tools/proc_io_supervisor_v4.py` | `cb9c70905eebe0176c966a24aa8082629b906b53b275eeac4029a45c32bc279f` |
| `upload_preflight_prepare_v1.sh` | `2aa62c0caa2fe69653b0c54e8d840d2acf5593b39b64d1beb133ddadcab959c0` |
| `upload_finalize_readback_v1.sh` | `32d4e59f982f3cd476fecded356c3ffe153bd5d7a2b9825e2370511990dcec0a` |

三个既有 `.sh` 命令记录均未修改；本申请只替换本机传输层。

## 3. 唯一服务器写入范围

与 v1 相同，只允许：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/stat_first_d0_shards_v1.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/verify_server_parent_map_v2.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/proc_io_supervisor_v4.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/first_d0_gate_v1/UPLOAD_READBACK_V1.txt
```

传输中只允许三个 `*.partial` 和回执的 `.pending`。不得写数据集、另一主线、服务器 home 或本线工作根之外的路径；不覆盖、不删除、不自动重试。

## 4. 预检与 finalize 特例

prepare 和 finalize 各自检查：`load1 <= 24.0`、`MemAvailable >= 8,388,608 KiB`、I/O PSI `some avg60 <= 10.0`、`full avg60 <= 5.0`。缺失、不可解析或超限就返回非零。

若三个 partial 已上传，而 finalize 仅因本次预检超限未进入改名/回读阶段：

1. partial 原样保留；
2. 执行器把 finalize 的 stdout、stderr 和直接 returncode 留在本地，状态记为需要用户决定；
3. 立即停止，不清理、不重传、不自动重跑；
4. 是否在负载下降后单独重跑 finalize，必须由用户另作明确决定并给出新的确切命令/授权。

不得把“可能是预检超限”自动认作已证明；须以 finalize stdout 只出现预检输出、且没有上传回读 schema 为依据。

## 5. 确切命令

未来只有在 fresh 复审 PASS、本申请的最终 SHA 被用户明确批准、并在 policy 中单独打开 upload 后，才允许执行一次：

```text
"C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe" -I -B "D:\Codex\Skillformer\aris-handoff\tools\first_d0_server_request_runner_v2.py" upload
```

等价 argv：

```json
[
  "C:\\Users\\12254\\AppData\\Local\\Programs\\Python\\Python39\\python.exe",
  "-I",
  "-B",
  "D:\\Codex\\Skillformer\\aris-handoff\\tools\\first_d0_server_request_runner_v2.py",
  "upload"
]
```

执行器拒绝使用 PATH、PowerShell 管道或 shell；固定调用 Windows OpenSSH，并沿用 `deploy_server_v2.py` 的 SSH/SCP 安全选项和默认身份文件。私钥及其路径不进入文件、argv 或日志。

唯一新的本地执行记录目录为：

```text
D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\FIRST_D0_PREP_20261030\server_requests_20261030\UPLOAD_V2_ATTEMPT1
```

目录必须不存在；执行器不复用或覆盖。

## 6. 验收和边界

成功必须同时满足：prepare/三次 scp/finalize 的直接 returncode 全为 0；所有 payload 的发送字节数和 SHA 与本地文件一致；服务器回读三工具 SHA 与第 2 节一致；文件均为普通单硬链接、mode 400；`UPLOAD_READBACK_V1.txt` 新建并回读。任何缺项都不允许 stat。

本申请不授权 stat、地图复查、真实数据、mini、安装、GPU 或正式提取。当前 upload 与服务器连接 policy 均为 false，本文件尚未提交批准。
