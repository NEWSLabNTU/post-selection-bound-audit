# 首个 D0 只读元数据回执请求 v1

状态：`LOCAL_PREPARED / NOT_APPROVED / NOT_EXECUTABLE_UNTIL_FIXED_GATE_AND_RUNNER_EXIST`。
本轮只固定对象、输入、远端命令、门槛和占用条件；没有连接服务器，也没有创建新的
可执行 runner/gate。Claude 核对前不得执行。

## 1. 对象与严格范围

- 合同：`SF-OBS-BOUNDARY-20261026-v1`
- 角色/父日志：`D0 / 2021.05.14.00.01.18_veh-30`
- 原提取：`first_d0_extract_v1_20261031_attempt1`
- 原运行目录只读：
  `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_extract_v1_20261031_attempt1`
- 唯一允许写入的新目录：
  `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1`

允许读取固定 JSON/文本工程证据、full-stat 报告、Las Vegas 地图对齐报告和 exclusions
JSON；对 manifest 列出的 `.npy` 只做 `lstat` 身份记录，禁止打开或哈希其内容。禁止打开
DB、GPKG、`data/h5`、`runtime`，禁止 loader、模型、GPU、误差计算和科学分析。不得修改
原运行目录；本动作不转换账本。

## 2. 固定本地输入

| 文件 | SHA-256 | 用途 |
|---|---|---|
| `aris-handoff/tools/formal_parent_receipt_v2.py` | `7bf5f506e6e3a9d3666ca827ea80d89a791b11f45ce01861cb725b9ca2c51357` | 已复审的 metadata-only receipt 生成器 |
| `first_d0_metadata_receipt_spec_v2.json` | `ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de` | 固定服务器路径、证据 SHA 和旧公式限额 |
| `first_d0_metadata_receipt_acceptance_decision_v1.json` | `37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7` | 固定工程 PASS、非空 stderr 处置和数组未检查事实 |

spec 与 decision 均为 canonical JSON。decision 明确 `arrays_checked=false`；生成 receipt
不把工程验收提升为科学结论。

## 3. 固定远端文件名和命令

将来固定 runner 必须在四项预检全部通过后，使用原始字节把第 2 节三文件写入新目录，
逐个核对 SHA、普通文件、单硬链接和 mode 400，再以如下**固定 argv 语义**执行一次：

```text
/usr/bin/nice -n 19
/usr/bin/timeout -k 5 600
/usr/bin/env -i
PATH=/usr/bin:/bin
HOME=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/home
LANG=C.UTF-8
LC_ALL=C.UTF-8
TMPDIR=/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tmp/t
/usr/bin/choom -n 1000 --
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/env/sf_server_cu128/bin/python
-E -s -B
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1/formal_parent_receipt_v2.py
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1/receipt_spec.json
ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de
/mnt/disk1/thsxw/skillformer_obs_boundary_v1/runs/first_d0_ledger_import_v2_attempt1/parent_receipt.json
```

固定远端上限为 600 秒，kill-after 5 秒；未来本机 SSH 上限不得低于 720 秒。runner
必须 `shell=False`，脚本或传输载荷以原始字节送入；stdout/stderr/returncode/实际 argv
直接落入唯一证据目录。SSH 断线、超时或状态不明时不重连、不清理、不重试。

## 4. 开始门槛

写入新目录前连续一次 fail-closed 预检（字段缺失或格式不合法也失败）：

- `load1 <= 24.0`；
- `MemAvailable >= 8,388,608 KiB`；
- I/O PSI `some avg60 <= 10.0`；
- I/O PSI `full avg60 <= 5.0`。

目标目录、任一 `.partial` 或 `parent_receipt.json` 已存在即拒绝；不覆盖、不删除。工具
只使用旧 rchar 公式，因为它核对的是已经完成的 supervisor-v4 历史提取，不得套用新
rchar-v4 公式重解释历史回执。

## 5. 工程验收

必须同时满足：固定 runner exit 0；SSH returncode 0；无 transport error；stdin 完整；
stderr 为空；三个控制文件远端回读 SHA/mode/nlink 正确；`parent_receipt.json` 为新普通
单链接文件；回传后本地重算 SHA；receipt schema 为
`skillformer_parent_engineering_receipt_v2`、status 为 `ENGINEERING_ACCEPTED`、父日志和
角色匹配、`numeric_arrays_read_by_receipt=false`、`scientific_conclusion=false`；所有
证据、限额、stat/map 和 control SHA 与 spec 相同。receipt 仍需白名单回读与 Claude
核对后，用户另行批准本地账本转换。

## 6. 未来占用条件

本动作可与 `rcharv4tools02` 上传、时钟重测放在同一个用户担保的占用窗口，但必须单独
批准、单独 gate open/close、单独执行方式记录。用户批准时须重新确认：

- 另一主线当前没有服务器动作；
- 下一次 preflight/launch 至少在 20 分钟以后；
- 占用从启动前持续到本动作结束及释放判断，时间到不自动释放；
- VPN 已连接，本机保持唤醒；
- 失败、断线、超时或状态不明时停止并继续占用，由用户决定释放。

确认后 4 分钟内启动，否则批准失效。最坏时间预算：确认到启动 240 秒 + 本机上限
720 秒 + kill wait 10 秒 = 970 秒，小于 20 分钟占用下限。

## 7. 当前不可批准的明确缺项

当前没有一个已复审并由 policy 固定的本机 runner/gate 能安全完成第 3 节的三文件原始
字节投送、metadata-only 授权和回执回传。因此本稿**没有伪造本机执行命令**，不能直接
作为执行批准对象。下一步只能在 Claude 差异核对后，版本化准备并核对该固定 wrapper，
再把其确切 SHA、本机唯一命令和完全上锁 policy 条目补入新版请求。未经这一步，不得
用手工 ssh/scp、PowerShell 管道或临时 `python -c` 绕过。
