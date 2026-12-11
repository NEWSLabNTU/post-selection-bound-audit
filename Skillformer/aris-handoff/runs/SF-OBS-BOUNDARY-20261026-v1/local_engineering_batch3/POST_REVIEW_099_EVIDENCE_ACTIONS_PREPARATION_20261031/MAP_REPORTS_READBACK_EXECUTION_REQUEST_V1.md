# 已 PASS 城市地图报告只读回传请求 v1（未批准）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 范围

一次批准只回传一个已经单独工程验收为 PASS、且在 policy 中固定了服务器 report 路径、map attempt 编号和 report SHA-256 的城市。脚本不列目录、不写服务器、不重跑地图工具、不打开 DB/GPKG、数组、标签、`data/h5` 或 `runtime`。普通文件上限 4 MiB；符号链接、非单硬链接、大小超限或 SHA 不符即停止。

本动作在读取前仍执行四项预检：`load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。服务器先输出其计算的 SHA 和大小，再原样输出报告；本机从传输字节重算 SHA。验收要求服务器 SHA、传输报告字节 SHA、本地重算 SHA 三者完全相同。

## 2. 固定文件

- runner：`aris-handoff/tools/scaleout_evidence_runner_v1.py`，`298ccc1e8fcef21ad46483323bbcf1a60643ff1248c165de28b65e265ea5e4d0`
- gate v4：`a845af1630129e5b497fae38865632720d9a49ca05d29f0dea790f89ed627015`
- readback：`map_reports_readback_v1.sh`，`95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c`
- frozen raw-stdin transport v3：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

## 3. 未来批准后的确切命令

用户须绑定城市、map attempt、report SHA、本请求/runner/script/fresh cross-family 复审 SHA，并确认另一主线当前没有服务器动作及下一次动作至少 20 分钟以后。gate open 只打开 readback 的硬编码开关；open/close 不提权。只对以下确切命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v1.py' 'map-reports-readback'
```

执行器返回或宿主拒绝提权后先 close，再读取证据；另写执行方式记录，无法确定是否出现宿主确认界面时写“无法确定”，不得写私钥路径。

## 4. 验收与停止

除 triple-SHA 相等外，还必须核对报告 schema v4、城市/固定 D0 父日志、`aligned_by_precommitted_rule=true`、未读 future/target/label、未列目录。runner exit 0 不单独构成 PASS。

预检超限、城市未 PASS、报告未 pin、路径/attempt/SHA/大小/链接身份不符、SSH/提权/超时失败：保留证据并停止，不重试、不清理。此请求不授权重跑地图复查或任何下游动作。
