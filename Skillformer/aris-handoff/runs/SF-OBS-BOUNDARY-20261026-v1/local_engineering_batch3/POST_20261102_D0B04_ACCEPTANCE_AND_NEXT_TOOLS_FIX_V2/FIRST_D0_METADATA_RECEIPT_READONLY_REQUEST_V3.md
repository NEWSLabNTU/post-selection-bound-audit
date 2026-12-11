# 历史首个 D0 只读元数据回执请求 v3（未批准）

状态：`LOCAL_PREPARED / NOT_APPROVED / POLICY_ENTRY_NOT_INITIALIZED`。

对象仍固定为 D0 `2021.05.14.00.01.18_veh-30`；原提取目录只读。固定工具、spec、决定
和允许的新服务器目录与 v2 相同，旧请求和证据均保留。

## 唯一执行命令

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v2.py metadata-receipt
```

只对该命令申请 `sandbox_permissions=require_escalated`。runner 以 `shell=False` 启动一次
`ssh.exe` 并以原始字节传脚本；不重试、不清理、不自动重连。返回后先 close 再读证据。

## 等待式门禁与固定时限

在第一次服务器写入前，每 30 秒重新采样四项硬门槛：load1 ≤ 24、MemAvailable ≥
8 GiB、I/O PSI some avg60 ≤ 10、full avg60 ≤ 5。门槛不变；最多等待 1,800 秒。先超限
后恢复则可放行；一直超限则失败关闭，而且不创建目标目录、不读提取数据。receipt 工具
仍有 600 秒上限；远端外层固定 2,520 秒，本机 SSH 固定 2,580 秒。

## 读取、验收和授权边界

只读固定 JSON/文本工程证据；对 manifest 中 `.npy` 只做 lstat，不打开内容。禁止 DB、
GPKG、loader、模型、GPU、误差、科学分析、`data/h5` 和 `runtime`。receipt 必须为
`ENGINEERING_ACCEPTED`，并明确 `numeric_arrays_read_by_receipt=false`、
`scientific_conclusion=false`。生产前须初始化全锁新条目，并由用户绑定本请求、runner、
gate、工具/spec/decision 和复审回复的完整 SHA 单独批准。本文不授权任何执行。
