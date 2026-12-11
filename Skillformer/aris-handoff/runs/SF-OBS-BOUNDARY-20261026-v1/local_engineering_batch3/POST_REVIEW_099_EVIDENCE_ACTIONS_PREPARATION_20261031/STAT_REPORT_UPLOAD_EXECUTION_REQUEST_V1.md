# full-stat 已验收报告上传请求 v1（未批准，不可执行）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 唯一目的与边界

把第 3 次 full-stat 已验收的 stdout 原始字节上传到本线服务器目录；不重新运行 stat，不打开 DB、GPKG、数组、标签或另一主线的 `data/h5`、`runtime`。服务器只新建本线目录和一个 `.partial`，验明身份后原子改名。任何失败不重试、不清理。

本地源：

- `001_full_stat.stdout.bin`：1,093,148 B；SHA-256 `b2de1b37e88bf7b2b3f3d4622d6c2e98a8a8f340114728c0d2cf0d17a46019d6`。

服务器目标：

- partial：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/evidence/full_stat_v3_attempt3/stat_report.json.partial`
- final：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/evidence/full_stat_v3_attempt3/stat_report.json`

## 2. 固定控制文件

- runner `aris-handoff/tools/scaleout_evidence_runner_v1.py`：`298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0`
- gate `update_execution_policy_gate_v4.py`：`a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015`
- prepare `stat_report_upload_prepare_v1.sh`：`27e87b4e3c8a44b48f7bf3c4b8e4cb722857baaedc97c4e081f1f0b4ef1490fd`
- finalize `stat_report_upload_finalize_v1.sh`：`3bfc13699b43c90447e932d1690e0542caa38acf0dc960b973817af5a169b777`
- 冻结 raw-stdin transport v3：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

两个 shell 脚本均以原始字节送入远端 `bash -s`；Windows 侧所有进程 `shell=False`。prepare、finalize 各自重新做四项预检：`load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`；字段缺失或格式不符同样停止。

## 3. 未来批准后的确切流程（本文件本身不批准）

1. 用户须明确确认另一主线当前没有服务器动作、下一次 preflight/launch 至少 20 分钟以后，并绑定本请求、runner、脚本、fresh/cross-family 复审回复 SHA 和尝试编号。
2. 用 gate v4 的 `open` 模式只打开 `stat-report-upload` 的硬编码开关集；open 不提权。
3. 只对以下确切命令申请 `sandbox_permissions=require_escalated`，理由限定为“仅用于用户已批准的 stat-report-upload 第 n 次”；不对 gate open/close 提权：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v1.py' 'stat-report-upload'
```

4. 执行器返回或宿主提权被拒绝后，先用 gate v4 `close` 上锁，再读证据。执行方式记录必须写：是否发出提权请求、是否看到宿主确认、宿主结果；无法确定则写“无法确定”，不得记录私钥路径。

## 4. 验收与停止条件

只有三步均 returncode 0、raw stdin `stream_complete=true`、transport error null，且服务器 final 回读同时证明 SHA、1,093,148 B、普通非符号链接、单硬链接、mode 400，才可登记工程 PASS。runner 的 exit 0 不是单独的 PASS。

任何预检超限、目录已存在、SCP/SSH 失败、SHA/大小/mode/nlink 不符、超时或宿主拒绝提权：保留已有证据，立即停止；不重试、不清理、不放宽。此请求不授权 map、readback、提取、loader、GPU 或科学分析。
