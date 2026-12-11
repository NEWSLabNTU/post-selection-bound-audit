# calib01 batch-extract 第 1 次：验收报告（执行请求 v4 第 4 节）

结论：工程 PASS。这是工程验收，不是科学结论。

验收者是 Claude Opus 5.5，也是本次执行者，属于 same-family provisional，不是 cross-family。

## 请求条件

| 条件 | 结果 |
|---|---|
| `batch_summary.json` 状态 | `COMPLETE_ALL_PLANNED_PARENTS_ENGINEERING_ACCEPTED`，SHA `3e596a8c…7cc3` |
| `unclosed_running_parent` | 空 |
| `worker.stdout.bin` 第一行 | `SKILLFORMER_READY f59a2208…cef4`，与固定 worker SHA 相同 |
| `worker.stderr.bin` | 0 字节 |
| worker 退出码 | 0 |
| 回执身份 | role D0、parent `2021.08.25.18.10.09_veh-28`、attempt `calib01-2021.08.25.18.10.09_veh-28` |
| 回执的 control SHA、stat、地图 | 与 worker request 相同 |
| 回执的 limits | 与 plan 推导值相同（driver 已检查） |
| 回执 | `parent_receipt.json`，SHA `4130bc25…01d8`，manifests 有 inputs 和 targets，16 个数值文件的元数据 |
| GO 决定 | 09:17:51（本机），距截止线 6,652 秒 |
| 账本 | revision 0 → 1 → 2，终态 SHA `12376e07…0d8b`，与 summary 相同；该父日志 `ENGINEERING_ACCEPTED`，其余 173 个 `NOT_STARTED` |
| 门禁样本 | 2 个都通过保守门槛：load1 3.04、3.65；I/O PSI 0.00/0.00、0.03/0.03 |
| 重试、清理 | 都没有 |

## 回执里的数字

| 项 | 值 | 占上限 |
|---|---:|---:|
| 记录数 | 29（上限 42） | |
| 排除数 | 5 | |
| `rchar` | 359,234,509 | 20.7% |
| 物理 `read_bytes` | 988,651,520 | 40.4% |
| 输出字节 | 4,976,487 | 43.1% |
| 最大 RSS | 843,264 KiB（约 0.80 GiB） | |
| 提取墙钟 | 27.24 秒 | |

进程两个，都退出码 0：组长（`rchar` 358,397,666）和另一个（`rchar` 836,843，作者推测是 resource tracker，没有查证）。

**作者另做的交叉检查（不在请求条件内）：** 记录数 29 等于 `parents.csv` 里这个父日志的 `valid_anchors_provisional=29`；29 + 5 = 34，等于 `grid_points`。这两个数字是独立于这次提取事先记录的。`parents.csv` 的第二个数字名字带 provisional，这个比对说明相符，不证明内容正确。

## stderr

- 提取器的 stderr 是 3,179 字节，不为空。worker 按“首个 D0 观察到的确切字节”的白名单判为 `REVIEWED_NONFATAL`，是 `RuntimeWarning: invalid value encountered in cast` 那一段的重复。
- 这是自动的逐字节白名单，不是对内容的科学审查。这个警告的影响没有在这次分析。
- 外层 SSH 的 stderr 是 0 字节。

## 边界

- 没有打开数值数组，没有运行 loader，没有科学判断。回执 `arrays_checked=false`、`numeric_arrays_read_by_receipt=false`。
- 读了 2 个 DB（另一主线的 `data/extracted`，`mode=ro&immutable=1`）和 Boston 地图（本线目录）。作者没有连接服务器去看这 2 个 DB 旁边有没有 sidecar；打开方式决定了 SQLite 不会写。文件的 atime 是否更新没有查。
- 物理读盘 989 MB 明显大于 DB 加地图的 299 MB，其余应是 Python 环境和库，没有查证。所以这个比例主要反映环境，不能按父日志大小线性外推。
- 只有一个父日志，而且很小（34 个 grid，约 0.04 GiB）。不外推全量的耗时和资源。

## 连接和释放

本次占用期间两条 SSH：`control-upload` 和这次提取，都正常结束。已启动的父日志只有一个，有通过 driver 检查的回执。回执 v3 在服务器上要求 supervisor 确认组清空、最终计量完整、没有错误和触发。按执行请求 v4 第 5 节，满足释放条件。作者没有另外连接服务器去确认提取进程已退出。

## 批准和执行方式

- 用户回复“批准”，回答的是列明全部条件的问题，问题原文保存在批准记录里。
- gate open 09:16:08，runner 只运行一次，SSH 启动 09:17:19（之前有 60 秒冷却），worker 返回 09:18:19；gate close 09:18:25。这一条命令用 `dangerouslyDisableSandbox=true`。
- policy：open 前 `f68ff58d…f204`，open 后 `8deffc62…24e2`，close 后 `d968d7ac…6303`，全部开关关闭。
