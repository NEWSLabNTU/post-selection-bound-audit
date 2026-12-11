# 历史首个 D0 只读元数据回执请求 v2（未批准）

状态：`LOCAL_PREPARED / NOT_APPROVED / POLICY_ENTRY_NOT_INITIALIZED`。

对象固定为 D0 `2021.05.14.00.01.18_veh-30`。原提取目录只读；唯一允许的新服务器
目录仍为：

```text
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1
```

固定输入为 `formal_parent_receipt_v2.py`（SHA
`7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357`）、
`first_d0_metadata_receipt_spec_v2.json`（SHA
`ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de`）和
`first_d0_metadata_receipt_acceptance_decision_v1.json`（SHA
`37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7`）。

## 执行边界

将来唯一 runner 命令为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\first_d0_metadata_receipt_runner_v1.py metadata-receipt
```

只对该命令申请 `sandbox_permissions=require_escalated`。runner 以 `shell=False` 启动一次
`ssh.exe`，把确定性的 bash 程序以原始字节传入；不使用 PowerShell 命令文本、不重试、
不清理、不自动重连。返回或提权被拒后必须先 close 再读证据。

服务器脚本在任何写入前 fail-closed 核对一次：load1 ≤ 24、MemAvailable ≥ 8 GiB、
I/O PSI some avg60 ≤ 10、full avg60 ≤ 5。字段缺失/格式错误、目标目录或 partial 已存在均
拒绝，且不建目录。通过后才安装三个固定文件（SHA、mode400、nlink1），再按 v1 请求
固定的 `nice → timeout 600 → env -i → choom → Python -E -s -B` 命令生成回执。
本机 SSH 上限 720 秒，远端外层上限 660 秒。

## 读取与验收边界

只读固定 JSON/文本工程证据；对 manifest 中 `.npy` 只做 lstat，不打开或重算内容。
禁止 DB、GPKG、loader、模型、GPU、误差和科学分析，禁止 `data/h5` 与 `runtime`。
receipt 必须为 `ENGINEERING_ACCEPTED`，并明确
`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`。SSH stderr、工具 stderr
均须为空；控制文件与回传 receipt 的 SHA、普通文件、单硬链接和固定身份均须通过。
工程验收和 Claude 核对 PASS 后，仍须用户另行决定是否导入账本。

## 占用和授权

生产使用前须初始化完全上锁的 `first_d0_metadata_receipt_v1_20261102` 条目。用户另行批准
时须绑定请求、runner、gate、工具/spec/decision 与复审回复完整 SHA；确认另一主线没有
服务器动作、下一次新动作至少 20 分钟以后、VPN/唤醒和用户担保占用。批准完成后 4 分钟
内启动；失败、断线、超时或状态不明时停止并继续占用。本文不授权服务器、账本转换、
数据数组、GPU、训练或任何其他动作。
