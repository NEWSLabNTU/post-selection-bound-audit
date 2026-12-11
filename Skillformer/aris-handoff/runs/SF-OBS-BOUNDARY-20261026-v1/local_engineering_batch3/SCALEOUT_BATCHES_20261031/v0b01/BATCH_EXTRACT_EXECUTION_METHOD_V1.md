# v0b01 batch-extract 执行方式记录 v1

- 动作：`scaleout_batch_v0b01 / batch-extract / attempt 1`。
- 固定命令：`& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v4.py' 'v0b01' 'batch-extract'`。
- 仅上述 runner 命令使用 `sandbox_permissions=require_escalated`；本地 policy 的 open、close 和验收均未提权。此前无参数 `rasdial` VPN 检查使用独立提权请求和独立记录。
- 提权请求已发出并获准，固定 runner 实际启动一次；是否向用户显示了独立宿主确认界面：无法确定。
- runner returncode `1`，最终输出为 `{"accepted":30,"reason":"cooldown reaches the start cutoff","status":"STOPPED_AT_START_CUTOFF","unclosed_running_parent":null}`。这是计划规定的干净 cutoff 停止；没有重试、清理或自动重连。
- gate open 记录时间为 `2026-11-03T14:18:20.791479+08:00`；runner 返回后先 close，close 记录时间为 `2026-11-03T17:24:31.923526+08:00`。close 后 policy SHA 为 `7dc89d15e0e4546d70b353fc7f1c43d82abd93ed249a3fc9daa10c8b10eac3f4`，授权开关全关，随后才读取 attempt 证据。
- 30 条父日志 SSH 的本机时间范围为 `2026-11-03T14:19:28.199322+08:00` 至 `2026-11-03T17:24:22.912048+08:00`。逐条精确时间、等待秒数和全部门禁样本见 `LOCAL_ACCEPTANCE_PARTIAL_V1/V0B01_SSH_GATE_TIMING_REPORT_V1.json`。
- 按固定时钟 offset `-242 s` 本地换算，服务器时钟范围为 `2026-11-03T14:15:26.199322+08:00` 至 `2026-11-03T17:20:20.912048+08:00`；这是固定偏移换算，不是新增服务器读取。
- 30 条 worker SSH 严格串行；共保留 202 个门禁样本，85 个 `hard_pass=false`、109 个 `conservative_pass=false` 的等待样本均未丢弃。最长放行等待为约 `1,248.464 s`（`2021.06.01.18.47.18_veh-35`）。样本范围：load1 最大 `165.50`，MemAvailable 最小 `25,713,876 KiB`，I/O PSI some/full 最大 `42.77/20.97`；固定门槛没有放宽。
- runner 使用固定 Windows OpenSSH、`shell=false`；本记录不写入私钥路径。未执行 GPU 查询；每个 extraction argv 都含且只含一个空值 `CUDA_VISIBLE_DEVICES=`，本批未使用 GPU。
- approval/open/close audit SHA：`8f035a13532c8cf84617830c4c3b808ef4ab75bc33d102ef9ab25f369d6e19ab` / `08e69f117234e1275554871fe40e94491d374608dbd377e8befc51449c3292d2` / `ec9d760d9e62e8e59c20e13e0623a276be1c6cd79c51ca5857e079a5d69c7db8`。

## 本地验收

- 固定 validator v4 对 accepted prefix 的退出码为 `0`，状态为 `PARTIAL_BATCH_ACCEPTED_PREFIX_VALIDATED_LOCAL_ONLY`；结果 SHA `622256a9b6dd1475c4b75522aa40e88c060eba17a38e14344da18f5d26b7ce46`。
- 该状态不等于整批 PASS。按用户批准，batch-extract 不执行 `record-result`，`v0b01-hold` 保留，等待用户决定。
- 本地验收没有连接服务器、打开数值数组、运行 loader 或作科学分析。
