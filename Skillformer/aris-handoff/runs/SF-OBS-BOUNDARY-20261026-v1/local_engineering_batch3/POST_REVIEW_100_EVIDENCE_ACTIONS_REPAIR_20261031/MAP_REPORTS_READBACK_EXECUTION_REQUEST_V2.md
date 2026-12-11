# 已 PASS 城市地图报告只读回传请求 v2（未批准）

状态：`UNAPPROVED / PENDING_CROSS_FAMILY_REVIEW / ALL_SWITCHES_FALSE`  
合同：`SF-OBS-BOUNDARY-20261026-v1`

## 1. 范围

一次批准只回传一个已经单独工程验收为 PASS，且通过 gate v5 `record-result` 在 policy 中固定了服务器 report 路径、map attempt 编号、report SHA 和 receipt SHA 的城市。脚本不列目录、不写服务器、不重跑地图工具、不打开 DB/GPKG、数组、标签、`data/h5` 或 `runtime`。普通文件上限 4 MiB；符号链接、非单硬链接、大小超限或 SHA 不符即停止。

本动作在读取前检查 `load1<=24.0`、`MemAvailable>=8,388,608 KiB`、I/O PSI `some avg60<=10.0`、`full avg60<=5.0`。服务器输出 SHA 和大小后原样输出报告；本机重算 SHA。验收要求服务器、传输字节、本机重算三方 SHA 相同。

## 2. 固定文件

- runner v2：`aris-handoff/tools/scaleout_evidence_runner_v2.py`，`9d5024494c4dee444940981ebb705902f1dc963da0f87e7a0e361a111b4f871f`
- gate v5：`d110eb0bba32c9f79f5cd071607ed303fc0f4c5258376766df38524792fc99d7`
- readback v1：`map_reports_readback_v1.sh`，`95b0a28d4ca889225138a54f1026400f5c816da600b512c338742ab50716ff9c`
- frozen raw-stdin transport v3：`2b38c1edd6a266435cbd6ffeab93ab65f34ee325cd6a069b894e910826250b87`

## 3. 未来批准后的确切命令

用户须绑定城市、map attempt、report SHA、本请求/runner/script/cross-family PASS 回复，并确认另一主线当前没有服务器动作及下一次动作至少 20 分钟以后。gate v5 open 只打开 readback 的硬编码开关；open/close/record-result 不提权。只对以下命令申请 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_evidence_runner_v2.py' 'map-reports-readback'
```

执行器返回或宿主拒绝提权后先 close，再读取证据。验收与 cross-family 回复落盘后用 gate v5 `record-result` 登记结果；未登记结果时下一次 readback 被拒绝。

## 4. 验收与停止

除 triple-SHA 相等外，还必须核对报告 schema v4、城市/固定 D0 父日志、`aligned_by_precommitted_rule=true`、未读 future/target/label、未列目录。runner exit 0 不单独构成 PASS。

预检超限、城市未 PASS、报告未 pin、路径/attempt/SHA/大小/链接身份不符、SSH/提权/超时失败：保留证据并停止，不重试、不清理。此请求不授权重跑地图复查或任何下游动作。
