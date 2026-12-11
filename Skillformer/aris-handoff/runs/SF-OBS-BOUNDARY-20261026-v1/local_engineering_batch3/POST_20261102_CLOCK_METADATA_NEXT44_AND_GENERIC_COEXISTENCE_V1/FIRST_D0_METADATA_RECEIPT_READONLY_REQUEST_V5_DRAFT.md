# 历史首个 D0 只读元数据回执请求 v5（通用共存草案；未批准）

状态：`LOCAL_PREPARED / NOT_REVIEWED / NOT_APPROVED / POLICY_ENTRY_NOT_INITIALIZED / DO_NOT_EXECUTE`。

对象仍固定为 D0 `2021.05.14.00.01.18_veh-30`，原提取目录只读。已核对但未初始化的
init v3、请求 v4、runner v3 和 gate v2 均保持原样；本草案不替代或修改它们。

## 固定实现

- runner v4 SHA-256：`48525288dc93d1197ee82c91fb4d88087f280e4bf1c240d3f7b988f4b6409714`；
- gate v3 SHA-256：`487d99f68c9b0f348d88319f71ca7fef5044c4fc9cfeec66179d01d4b09384c5`；
- 未来 policy entry：`first_d0_metadata_receipt_v3_generic_20261102`；
- 固定记录目录：本目录的 `FIRST_D0_METADATA_RECEIPT_GENERIC_V4_ATTEMPT1`；
- gate 与 runner 必须逐字指向同一请求、条目和记录目录。

未来唯一 runner 命令语义为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v4.py metadata-receipt
```

只允许未来用户对这条命令单独批准并申请 `sandbox_permissions=require_escalated`。
runner 以 `shell=False` 启动一次 `ssh.exe` 并以原始字节传脚本；不重试、不清理、
不自动重连。返回后必须先 close，再读取证据。

## 通用共存批准

批准必须遵守同目录 `GENERIC_COEXISTENCE_DECISION_FORMAT_V1.md`。另一主线有作业正在运行
时，批准绑定一个固定 SHA 的共存决定文件，并逐字重复其中的作业名、用户决定原文和另一
主线回复 SHA；三项任一不一致均拒绝。另一主线没有作业运行时，五个共存字段必须全部为
JSON `null`。其余占用、VPN、本机唤醒和至少 20 分钟窗口门槛不变。

## 原读取和资源边界不变

第一次服务器写入前仍每 30 秒采样四项门槛，最多等待 1,800 秒；load1 `<=24`、
MemAvailable `>=8 GiB`、I/O PSI some avg60 `<=10`、full avg60 `<=5`。receipt 工具仍为
600 秒，远端外层 2,520 秒，本机 SSH 2,580 秒。只读固定 JSON/文本工程证据；对 manifest
中的 `.npy` 只做 lstat，不打开内容。禁止 DB、GPKG、loader、模型、GPU、误差、科学分析、
`data/h5` 和 `runtime`。本文不初始化 policy，也不授权任何执行。
