# 历史首个 D0 只读元数据回执请求 v4（未批准）

状态：`LOCAL_PREPARED / NOT_APPROVED / POLICY_ENTRY_NOT_INITIALIZED / DO_NOT_EXECUTE`。

对象固定为 D0 `2021.05.14.00.01.18_veh-30`；原提取目录只读。旧 runner v2、请求 v3、init v2 因复审 M1/M2 被禁用，不得执行或据此初始化条目。本请求只绑定修复后的 runner v3 和 gate v2。

## 固定实现

- runner v3 SHA-256：`16e781e354a5c9bc041a8f569038caff43d178ff0d60c2a580cb7c20cb2e6079`；
- gate v2 SHA-256：`4d2342faa3ccfcf6e1d51c34d506b7e477bc8da0ebb7c861cba31531d511b1b2`；
- 未来 policy entry：`first_d0_metadata_receipt_v2_20261102`；
- 固定记录目录：`POST_20261102_FIRST_D0_METADATA_FIX_V3/FIRST_D0_METADATA_RECEIPT_V3_ATTEMPT1`；gate 与 runner 必须逐字指向同一路径。

## 唯一执行命令

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v3.py metadata-receipt
```

只允许未来用户对这条命令单独批准并申请 `sandbox_permissions=require_escalated`。runner 以 `shell=False` 启动一次 `ssh.exe` 并以原始字节传脚本；不重试、不清理、不自动重连。返回后必须以同一记录目录先 close，再读证据；只有验收和跨模型复审通过后才能 record-result。

## 等待式门禁与固定时限

在第一次服务器写入前，每 30 秒采样四项硬门槛：load1 `<=24`、MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10`、full avg60 `<=5`。门槛不变，最多等待 1,800 秒。`read_pressure` 是 `set -e` 下的独立命令；任一 `/proc` 文件不可读、字段缺失、空值或格式错误均立即非零退出，且不得创建目标目录。先超限后恢复可放行；一直超限则有界失败且不创建目标目录、不读提取数据。

receipt 工具仍有 600 秒上限；远端外层固定 2,520 秒，本机 SSH 固定 2,580 秒。

## 读取、验收与授权边界

只读固定 JSON/文本工程证据；对 manifest 中 `.npy` 只做 lstat，不打开内容。禁止 DB、GPKG、loader、模型、GPU、误差、科学分析、`data/h5` 和 `runtime`。receipt 必须为 `ENGINEERING_ACCEPTED`，并明确 `numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。

生产前仍须另行初始化完全上锁的新条目，并由用户绑定本请求、runner、gate、工具/spec/decision 和新的复审 PASS 回复完整 SHA 后单独批准。本文不初始化 policy，也不授权任何执行。
