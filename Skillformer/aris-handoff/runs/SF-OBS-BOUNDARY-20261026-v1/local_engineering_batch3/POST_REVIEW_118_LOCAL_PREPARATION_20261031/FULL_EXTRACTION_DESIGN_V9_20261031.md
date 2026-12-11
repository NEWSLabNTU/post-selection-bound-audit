# D0/V0 与 A 输入全量提取设计 v9（复审 118 后，不可执行）

状态：`DOCUMENT_ONLY / NOT_AN_EXECUTION_REQUEST / PENDING_CROSS_FAMILY_REVIEW`。

本稿继承 v8（SHA-256 `2fad311e…a4a1e`），把 v8 与复审 095、111 至 118 确定的实现对齐。v8 原样保留。v8 中未在此改动的内容继续有效：逐父日志 output cap、完整角色账本、失败停批且不重试不清理、冷却和 PSI 启动闸、stat 与地图报告的跨机证据、首个 D0 的非重跑导入、finalizer 的四个阶段。

## 1. 工具版本

| 用途 | 版本 |
|---|---|
| 本机 driver | `formal_scaleout_driver_v11.py` |
| 远端 worker | `formal_scaleout_remote_worker_v10.py` |
| 进程监督 | `proc_io_supervisor_v7.py`（回执 schema 仍是 v5） |
| 新父日志回执 | `formal_parent_receipt_v3.py`（输出 schema 仍是 v2） |
| 首个 D0 导入 | `formal_parent_receipt_v2.py`，不重跑提取 |
| 批次生成 | `formal_scaleout_batch_builder_v1.py` |
| 时钟测量 | `server_clock_measure_v2.py` |

## 2. 截止线（替代 v8 第 7 节的手工减法）

不再手工减 300 秒。plan 和 request 记录真实时间、`mainline_time_clock_basis`、`server_clock_offset_seconds` 和固定的 `clock_safety_margin_seconds=300`。截止线只在代码中算一次：

```text
C = min(真实开始截止, 真实主线动作 − 2880) − 300
```

`mainline_time_clock_basis` 为 `server` 时，主线时间先换算到本机：`主线动作 − offset`。它必须如实反映时间来源，不得为通过检查而改写。

## 3. 启动授权

提取的启动由握手授权，不依赖服务器时钟：

1. worker 走完门禁、磁盘检查、attempt 目录和输出文件，下一步就是启动提取，此时发 `SKILLFORMER_READY <worker SHA>`。
2. driver 核对 worker SHA，并确认本机墙钟和批次开始时固定的单调截止点都未过 C，才回 `SKILLFORMER_GO`；否则回 `SKILLFORMER_NO`，走失败记录。
3. worker 只接受 10 秒内收齐的 GO，接受时再查一次期限，然后查服务器墙钟截止，然后启动。

所以实际启动早于 `C + 10 秒`，只差接受 GO 到 `Popen` 之间的调度间隙。**这依赖本机时钟准确。** 30 秒漂移预算和 24 小时测量期限是选定的运行假设，不是测得的时钟稳定性。local basis 不依赖 offset；server basis 的换算误差和那 10 秒共用 300 秒余量。

## 4. 冷却

每个父日志开始前都冷却 60 秒，包括每个批次的第一个父日志，因为新批次可能紧接上一批。冷却用单调时钟。批次按顺序提交，不支持并行批次。

## 5. 远端进程结束

- 提取链在 supervisor 的独立会话里，组长是 `nice → timeout -k 5 900`。这个内层上限不依赖 worker 和 SSH。
- 组长退出后保持僵尸状态，直到最后一次组信号发完才收割，所以这期间组号不可能被复用。
- 外层超时时，worker 给 supervisor 发 SIGTERM，supervisor 走已有的有界路径停提取组并写回执。worker 最多等 30 秒；supervisor 退出了就不再发信号，没退出才 SIGKILL。
- 不保证 `D` 状态等杀不掉的进程结束。批次规则仍是 48 分钟。未核对另一主线 launch 工具的“引用目录”判定规则。

## 6. 校准

顺序沿用设计 v3 第 8 节的 10 项，从小到大，最大的父日志最后：

| 序号 | 角色 | 父日志 |
|---:|---|---|
| 1 | D0 | `2021.08.25.18.10.09_veh-28` |
| 2 | V0 | `2021.06.14.13.29.49_veh-16` |
| 3 | V0 | `2021.09.30.07.54.03_veh-50` |
| 4 | D0 | `2021.09.30.20.55.20_veh-44` |
| 5 | D0 | `2021.09.13.13.20.43_veh-45` |
| 6 | A | `2021.05.24.16.02.47_veh-35` |
| 7 | V0 | `2021.06.12.11.48.53_veh-35` |
| 8 | A | `2021.05.24.17.57.11_veh-35` |
| 9 | D0 | `2021.05.21.11.47.54_veh-27` |
| 10 | V0 | `2021.06.30.20.54.27_veh-38` |

driver 一个 plan 只跑一个角色，所以每段连续同角色的父日志各生成一个批次，都用当前账本，都单独批准。批量 request 的 `max_records` 用批量规则（grid 加 5%，至少加 8）。首个 D0 的 248 等于其 grid，是那次的写法，不套用。

Las Vegas 的地图门禁用 `2021.05.14.18.15.19_veh-35`。该父日志对南北约 5 m 错位的检查力弱（回复 110），判定不变，这一限制在解读地图相关结果时须说明。

## 7. 进入校准之前的顺序

1. 本稿和新工具经 cross-family 复审。
2. 三个轻量服务器动作，每个单独批准：上传工具、测服务器时钟、握手探针。握手探针必须在任何提取之前通过，否则握手通路没有经过真实 SSH 验证。
3. 校准批次的控制文件上传和 driver 执行，需要另写请求、复审和批准，并由用户确认窗口。本稿不授权它们。
4. 首个 D0 的导入不是校准的前提，放到 finalizer 之前。校准不重跑它。
