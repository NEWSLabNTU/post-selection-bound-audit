# calib02 batch-extract 第 1 次：验收报告（执行请求 v4 第 4 节）

结论：工程 PASS，两个父日志都通过。这是工程验收，不是科学结论。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

## 请求条件

| 条件 | `2021.06.14.13.29.49_veh-16` | `2021.09.30.07.54.03_veh-50` |
|---|---|---|
| worker 第一行 | READY `f59a2208…cef4`，与固定 worker SHA 相同 | 相同 |
| 随后内容 | 一个 canonical JSON 结果，与 `worker_result.json` 逐字节相同 | 相同 |
| `worker.stderr.bin` | 0 字节 | 0 字节 |
| worker 退出码 | 0 | 0 |
| 回执身份 | V0、attempt `calib02-2021.06.14.13.29.49_veh-16` | V0、attempt `calib02-2021.09.30.07.54.03_veh-50` |
| 回执的 control SHA、stat、地图 | 与 worker request 相同 | 相同 |
| 回执 SHA | `63045e71…49df` | `9e40986e…6ad0` |
| GO 决定（本机） | 09:39:59，距截止线 6,564 秒 | 09:41:47，距截止线 6,456 秒 |
| 门禁样本（都通过保守门槛） | I/O PSI 0.15/0.14、0.09/0.08；load1 9.12、8.76 | I/O PSI 0.16/0.14、0.09/0.08；load1 9.96、9.00 |

批次：

- `batch_summary.json` 状态 `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，SHA `5dbd910a…2160`；`unclosed_running_parent` 为空；没有重试和清理；`reason` 为空。
- driver 用的 plan 和时钟记录与批准的逐字节相同。
- 账本 V0：revision 0 → 4，`validate_ledger_chain` 通过；每个 revision 只改一个父日志，依次是 RUNNING、ENGINEERING_ACCEPTED、RUNNING、ENGINEERING_ACCEPTED。终态 SHA `081bf416…842c`，与 summary 相同。2 个 `ENGINEERING_ACCEPTED`，其余 131 个 `NOT_STARTED`。

## 回执里的数字

| 项 | veh-16（Las Vegas，1 DB） | 占上限 | veh-50（Singapore，2 DB） | 占上限 |
|---|---:|---:|---:|---:|
| 记录数 | 44（上限 52） | | 149（上限 164） | |
| 排除数 | 1 | | 7 | |
| `rchar` | 420,136,748 | 13.7% | 860,398,349 | 39.7% |
| 物理 `read_bytes` | 144,990,208 | 5.2% | 118,190,080 | 4.6% |
| 输出字节 | 7,544,159 | 55.3% | 25,521,676 | 67.6% |
| 最大 RSS（KiB） | 877,528 | | 859,552 | |
| 提取墙钟 | 15.76 秒 | | 16.86 秒 | |

## 一处交叉检查对不上，已查清

这不是请求条件，是作者照 calib01 的做法另加的检查：`parents.csv` 的 `grid_points` 应等于记录数加排除数。

- veh-50：149 + 7 = 156，相符。
- **veh-16：44 + 1 = 45，`parents.csv` 是 44，不符。**

原因是两边的网格定义不同，作者的检查规则写错了：

- `parents.csv` 来自时间线探针：`origin + k × 5 秒 + 3 秒 ≤ 最后一帧`。
- 提取器（`formal_data_extract_v3.py` 第 45 行）：`origin + k × 5 秒 ≤ 最后一帧`，未来不够的点进入排除。

用 `parents.csv` 所依据的已存帧时间戳（`preflight/timeline_full_run01_b*of4/stdout.json`）复算，提取器网格的算法按上面这条规则：

| 父日志 | 探针网格 | 探针有效 | 提取器网格 | 最后一个点到最后一帧 | 记录 + 排除 |
|---|---:|---:|---:|---:|---:|
| veh-16 | 44 | 44 | 45 | 2.95 秒（不够 3 秒） | 45 |
| veh-50 | 156 | 149 | 156 | 4.95 秒 | 156 |
| calib01 veh-28 | 34 | 29 | 34 | 4.95 秒 | 34 |

三个父日志的记录数都等于探针的有效数，记录数加排除数都等于提取器网格。

489 个父日志里，289 个的提取器网格比探针多 1，200 个相同。所以以后这个检查要比较提取器网格，不能比较 `grid_points`。`max_records` 是 `grid_points` 加余量（至少 8），多 1 个排除不占记录上限。

**没有验证的：** veh-16 这 1 个排除的 `reason` 在服务器的 `exclusions/*.json` 里（208 字节），这次没有读。上面是由时间戳和代码推出的，不是读到的原因。这个推断的依据是：尾部点缺未来，提取器必然排除它；排除又只有 1 个，所以就是它。

## stderr

- 外层 SSH 的 stderr 都是 0 字节。
- 提取器的 stderr：veh-16 5,202 字节 = 18 × 289；veh-50 23,698 字节 = 82 × 289。worker 按首个 D0 观察到的逐字节白名单判为 `REVIEWED_NONFATAL`。
- 这个白名单是 D0 Boston 父日志定下的，这次在 V0、Las Vegas 和 Singapore 上也完全符合。这是自动比对，不是对内容的科学审查。这个警告的影响没有在这次分析。

## 服务器负载：来源未查

| 时刻（本机） | load1 | I/O some/full avg60 |
|---|---:|---:|
| 09:36:40 上传预检 | 7.42 | 2.69 / 2.41 |
| 09:39:28 第一个样本 | 9.12 | 0.15 / 0.14 |
| 09:41:16 第一个样本 | 9.96 | 0.16 / 0.14 |

calib01 时 load1 是 3 左右。这说明批次期间服务器上有别的负载，来源未查。这次没有列进程，也没有另外连接。它不能确认也不能否定“另一主线没有服务器动作”。

## 边界

- 没有打开数值数组，没有运行 loader，没有科学判断。回执 `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`。
- 读了 3 个 DB（另一主线的 `data/extracted`，`mode=ro&immutable=1`）和两个城市的地图（本线目录）。作者没有连接服务器去看 DB 旁边有没有 sidecar，也没有查 atime。
- 物理读盘这次只有 145 MB 和 118 MB，calib01 是 989 MB。这符合环境和库已进缓存的解释，但没有查证。这也说明第一次的读盘比例不能用于外推。
- 这里仍然是三个小父日志（共 0.1 GiB 量级的 shard）。不外推全量的耗时和资源。

## 连接和释放（执行请求 v4 第 5 节）

本次占用期间三条 SSH：

1. `control-upload`：ssh 退出码 0，没有传输错误，没有超时（`001_control_upload.outcome.json`）。
2. 提取 veh-16：`ENGINEERING_ACCEPTED`。
3. 提取 veh-50：`ENGINEERING_ACCEPTED`。

driver 没有单独记录后两条的超时或传输错误。它们正常结束的依据是：driver 只有在 `launch_error`、`cleanup_error` 都空、没有超时、退出码 0 时才可能得出 `ENGINEERING_ACCEPTED`（`formal_scaleout_driver_v11.py` 第 782–790 行）。这是由代码路径推出的。

两个已启动的父日志都有通过 driver 检查的回执。回执 v3 在服务器上要求 supervisor 确认组清空、最终计量完整、没有错误和触发。`unclosed_running_parent` 为空。三条释放条件都满足。作者没有另外连接服务器去确认提取进程已退出。

## 批准和执行方式

- 用户回复“批准上传和提取”，回答的是列明全部条件的问题，问题原文保存在批准记录里。上传通过验收后直接提取，没有再问，这是问题里写明的。
- 占用由用户本人担保，另一主线这次没有自己确认（`HOLD_TEXT.txt`）。
- gate open 09:38:16，runner 只运行一次，09:38:27 启动。SSH 启动 09:39:27 和 09:41:15（各有 60 秒冷却），worker 返回 09:40:15 和 09:42:04；gate close 09:42:15。这一条命令用 `dangerouslyDisableSandbox=true`。
- policy：open 前 `abb6a1d7…9c6f`，open 后 `24773887…314c`，close 后 `fe580999…294c`，全部开关关闭。
