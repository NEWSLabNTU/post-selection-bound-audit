# v0b04 失败父日志固定工程证据只读回传请求 v2

状态：`PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`

V2 只修复 V1 的共存证据口径：gate/runner 使用固定 SHA 的 `generic_coexistence_evidence_v1.py` 五项字段，并核对决定 JSON 同目录下的 `OTHER_MAINLINE_REPLY_V1.md`。其余读取范围、上限、预检、单次运行和停止规则不变。V1 原样保留且不得执行。

## 1. 固定读取范围

仅为查明 v0b04 第 19 个父日志 `2021.07.22.17.54.22_veh-17` 的工程失败原因，读取本线固定远端根：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/v0b04/2021.07.22.17.54.22_veh-17`

白名单和完整读取上限：

- `stderr.bin`：1,048,576 B
- `stdout.bin`：1,048,576 B
- `supervisor_receipt.json`：8,388,608 B
- `gnu_time.txt`：65,536 B
- `supervisor_exit_code.txt`：64 B

每个文件读取前必须确认存在、普通文件、非符号链接且不超限。不列目录，不截断，不读取 DB、地图、`.npy`、其他数组、formal output、排除文件、B、mini、`data/h5`、`runtime` 或另一主线文件；不运行 loader、不使用 GPU、服务器零写入。

## 2. 固定实现

- shell script v1 SHA：`8cd52e121322f346a23f643d8fb6f75f0b78fc173fb91e6c5ef638e5205795e4`
- gate v2 SHA：`cccc21cc99536d9da634b75389bb19108d8d4c82a8d7b5cf9ef3bfe772a341a8`
- runner v2 SHA：`3b2298b92d22dd2b0941d0e8693bf4dd3355d14072ae5e2a7e72489351ac8093`
- generic coexistence evidence v1 SHA：`c51cd450bf5b1386b23bb060ef62d7f42a248addcd10a1c43615d5a25fee1d75`
- 原始字节 SSH transport SHA：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

## 3. 共存证据与未来批准

本文件不授权执行。Claude PASS 后仍须用户单独批准、建立新的 occupancy window，并填写 evidence v1 五项：

- `coexistence_decision_path`
- `coexistence_decision_sha256`
- `coexistence_other_mainline_job_name`
- `coexistence_user_decision_verbatim`
- `coexistence_other_mainline_reply_sha256`

`running=true` 时，gate 和 runner 都调用固定 SHA 的 `validate_approval_fields`，并额外读取决定 JSON 同目录下的 `OTHER_MAINLINE_REPLY_V1.md`，要求其实际 SHA 等于决定和 approval 绑定值。`running=false` 时五项必须全部为 JSON null。

gate 只允许一次尝试，只打开 `runner_action_execution_authorized`、`server_connection_authorized`、`failure_evidence_read_authorized`；其余授权开关保持 false。用户还须确认有效 hold、VPN、本机唤醒及至少20分钟安静窗口。

## 4. 预检、执行和停止规则

任何目标文件读取前只采样一次原四项门槛：`load1 <= 24`、`MemAvailable >= 8 GiB`、I/O PSI `some avg10 <= 10`、`full avg10 <= 5`。字段缺失、格式错误或超限即失败，不读取、不重试、不放宽。

远端仍为 nice19、clean env、bash stdin 原始字节、120秒上限；本机 runner 150秒。stdout/stderr 二进制落入唯一记录目录。执行前用不带参数的 `rasdial` 独立检查 VPN，不以 SSH/22端口检查。

只对以下命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\v0b04_failure_evidence_readback_runner_v2.py'
```

runner 只运行一次。返回或提权被拒后先 close、确认全部开关false及 `execution_forbidden=true`，再读证据。失败、断线、超时或未知时不重试、不清理、不自动重连，hold保留。

## 5. 验收

- SHA 绑定全部匹配；SSH/远端退出码均0且远端stderr为空；
- 恰好一次预检、5个白名单文件及完成标记，无额外文件；
- 每个文件完整base64解码，远端/本地大小和SHA一致；
- 报告列出文件大小/SHA、四项预检和SSH起止时间；
- 只作工程失败原因摘要，不作科学分析，不授权修复、重跑、下一批或其他读取。

正常结束且证据核对无误后才可按用户决定释放hold；其他情况保留hold。
