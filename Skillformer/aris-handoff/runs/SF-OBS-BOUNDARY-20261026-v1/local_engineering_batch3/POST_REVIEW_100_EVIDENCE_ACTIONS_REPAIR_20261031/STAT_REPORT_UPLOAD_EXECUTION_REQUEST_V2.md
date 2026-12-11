# full-stat 已验收报告上传请求 v2（未批准，不可执行）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 唯一目的与边界

把第 3 次 full-stat 已验收的 stdout 原始字节上传到本线服务器目录；不重新运行 stat，不打开 DB、GPKG、数组、标签或另一主线的 `data/h5`、`runtime`。服务器只新建本线按尝试编号隔离的目录和一个 `.partial`，验明身份后原子改名。任何失败不重试、不清理。

本地源 `001_full_stat.stdout.bin` 固定为 1,093,148 B，SHA-256 `b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6`。

第 `n` 次的服务器目标：

- partial：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/evidence/full_stat_v3_attempt3_upload_attempt<n>/stat_report.json.partial`
- final：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/evidence/full_stat_v3_attempt3_upload_attempt<n>/stat_report.json`

## 2. 固定控制文件

- runner v2：`aris-handoff/tools/scaleout_evidence_runner_v2.py`，`9d5024494c4dee444940981ebb705902f1dc963da0f87e7a0e361a111b4f871f`
- gate v5：`update_execution_policy_gate_v5.py`，`d110eb0bba32c9f79f5cd071607ed303fc0f4c5258376766df38524792fc99d7`
- prepare v2：`stat_report_upload_prepare_v2.sh`，`6b4277659226debe33c558ab0d95a762d1dd7f00b6122558730004fbdff85558`
- finalize v2：`stat_report_upload_finalize_v2.sh`，`282c565a414fbb15828ae70219e2a9ccd2bab84473fea2bd7d3744194d8b2e90`
- 冻结 raw-stdin transport v3：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

两个 shell 脚本均以原始字节送入远端 `bash -s`；Windows 侧所有进程 `shell=False`。prepare、finalize 各自重新检查：`load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`；字段缺失或格式不符同样停止。

## 3. 未来批准后的确切流程

1. 用户明确确认另一主线当前没有服务器动作、下一次 preflight/launch 至少 20 分钟以后，并绑定本请求、runner、脚本、cross-family PASS 回复和正整数尝试编号。
2. 用 gate v5 `open`，只打开 `stat-report-upload` 的硬编码开关；open/close/record-result 都只在本机运行且不提权。
3. 只对以下命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v2.py' 'stat-report-upload'
```

4. 执行器返回或宿主拒绝提权后，先用 gate v5 `close` 上锁，再读证据。执行方式记录必须写提权请求、可见宿主确认和批准结果；无法确定就写“无法确定”，不得记录私钥路径。
5. 验收报告和 cross-family 回复都落盘后，用 gate v5 `record-result` 绑定动作、编号、PASS/FAILED、`SUMMARY.json` 状态与 SHA、验收报告和复审回复。结果未登记前，gate 拒绝下一次尝试。此动作一旦登记 PASS，gate 永久拒绝再次上传。

## 4. 验收与停止条件

只有三步均 returncode 0、raw stdin `stream_complete=true`、transport error null，且服务器 final 回读同时证明尝试编号、SHA、1,093,148 B、普通非符号链接、单硬链接、mode 400，才可登记工程 PASS。runner exit 0 不是单独的 PASS。

任何预检超限、编号目录已存在、SCP/SSH 失败、SHA/大小/mode/nlink 不符、超时或宿主拒绝提权：保留证据并停止，不重试、不清理、不放宽。本请求不授权 map、readback、提取、loader、GPU 或科学分析。
