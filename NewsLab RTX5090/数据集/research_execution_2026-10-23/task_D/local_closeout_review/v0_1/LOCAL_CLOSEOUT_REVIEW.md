# Task D 本地收尾核对（v0.1）

日期：2026-10-23  
核对范围：仅 `task_D` 本地交付目录。未连接服务器，未接触终端或进程，未发信号，未修改账本或既有文件。

## 结论摘要

1. **首次失败冒烟与正式 dev 共用同一份持续账本状态链，有较强本地证据；是否由同一个 scheduler 进程实例承办，现有本地材料不能完全证明。**
2. **本地材料只记录到一个 scheduler PID 4087028 和一个 dev worker PID 4092049，但不能排除历史上或同一时刻存在第二个 scheduler 写者。**客户端代码强制通过一个配置端点和 ledger session 写入；服务端单写者实现、production config 内容和 SQLite 路径未随 `task_D` 交付，不能做实现级封口。
3. **失败冒烟残留不是 dev 产物，也不是零占用。**账本记录值为 774,144 B，最后一次本地保存的只读树占用为 765,952 B；相差 8,192 B 是已记录的退出后清理口径。该残留只能在旧 scheduler 正常停止、状态重新核实后，由 v1.1 `close-held` 正常接口关闭，不能手改账本。
4. **61 条 route-correction 日志没有造成产物缺失或任务失败，但不能由现有材料推出“对地图语义无影响”。**日志没有锚点身份，ScenarioNet 的 try/except 源码与 UniTraj 的实际地图处理源码也不在本地交付目录。

## 1. Scheduler、worker、账本与时序

### 1.1 已能确认的对象

| 对象 | 本地记录 | 结论 |
|---|---|---|
| scheduler | PID `4087028`；v1.0 entrypoint `/code/task_C_cross_stage_ledger_v1_0/production_entry.py`；config `/configs/task_C_cross_stage_ledger_v1_0/production.json` | 这是 D 收尾时记录的独立 ledger server，不是 dev worker。 |
| dev worker | PID `4092049`；启动 `2026-10-23 16:35:44 +08:00`；约 `17:31:54 +08:00` 完成 | 单进程转换 worker，已正常退出并提交 dev reservation。 |
| dev reservation | task `task-d-dev2915-v1`，token `1ee9399285ba49c193dea19226950b7d`，预占 17,179,869,184 B | 最终 `COMMITTED` 11,130,961,920 B。 |
| 失败冒烟残留 | task `task-d-dev-smoke16-v1`，预占 1,073,741,824 B | 最后保存状态仍为 HELD；账本 actual 774,144 B，树残留 765,952 B。 |

证据：

- `config/dev_conversion.actual.json:20-23,35-48`
- `reports/EXECUTION_STATUS_2026-10-23.json:31-63,87-96`
- `reports/DEV_SSH_DETACHMENT_2026-10-23.json:3-22`
- `reports/server/dev_reservation.json:9-20`
- `reports/server/dev_final_reconciliation.json:18-22,47-68`
- `reports/task_E_execution_result.json:2-27` 明确将后续 H5 记到 `task-c-ledger-server-pid-4087028`。

### 1.2 首次失败冒烟与 dev 是否为同一 scheduler 实例

**可确认：同一持续账本状态链和同一登记配置。**正式 dev 申请预占时，`project_gate.reserved_bytes` 已经是 1,073,741,824 B，与失败冒烟 HELD 预占相同；dev 后续使用的 entrypoint/config 版本和哈希也被固定记录。后续 Task E 明确登记 `ledger_run_id = task-c-ledger-server-pid-4087028`。

**不能确认：首次失败冒烟必由 PID 4087028 这一同一进程实例承办。**`task_D` 本地包缺少第一次失败冒烟的 launch receipt、scheduler 启动命令/启动时间、当时 PID、endpoint 值和 SQLite 路径。持久账本可以跨 scheduler 重启，因此“同一账本状态”不能自动等价为“同一 OS 进程实例”。

结论状态：`SUPPORTED_SAME_LEDGER_LINEAGE_BUT_PROCESS_IDENTITY_NOT_CLOSED`。

### 1.3 是否存在同一账本多个 scheduler 写者

本地包只记录一个 scheduler PID 4087028，README 也声明一个 ledger server 承担全部写入。客户端 H5 writer 从单一 `raw_ledger["endpoint"]` 创建 `LedgerClient`，所有阶段通过 `LedgerBackedWriterSession.before_chunk/checkpoint/commit/hold`；这证明客户端设计走中心端点，不直接手改 SQLite。

但是以下材料缺失，因此不能排除第二 scheduler 写者：

- `production.json` 的实际内容（本地仅保存路径和 SHA-256）；
- SQLite 文件路径；
- `cross_stage_ledger.py` / server serve 实现和锁约束；
- 首次冒烟、dev 启动时的完整进程清单或唯一 socket ownership 记录；
- 第一次失败冒烟的 scheduler launch receipt。

结论状态：`ONE_WRITER_INTENT_AND_ONE_RECORDED_PID; EXCLUSIVITY_NOT_PROVEN_LOCALLY`。

### 1.4 历史时序

1. 首次冒烟 v1 因 map root 指向上一级目录失败；本地包没有其精确启动/失败时间与 launch receipt。
2. 冒烟 v2 通过，提交 58,454,016 B，退出后树占用 58,445,824 B。
3. dev 预占时，项目门禁仍计入 1 GiB HELD；dev worker 4092049 于 16:35:44 启动。
4. dev production manifest mtime 为 17:29:57；最终 stdout mtime/完成近似时间为 17:31:54。
5. dev 2915/2915 核对通过，worker 退出；scheduler 4087028 在最后一次已保存状态中仍为运行中。

`task_D` 本地交付不包含当前服务器实时状态；scheduler 和 HELD 的当前状态均须标为 `PENDING_ONLINE_VERIFICATION`。

### 1.5 后续正常收尾步骤（仅说明，未执行）

1. 由有明确进程控制授权的一方让旧 v1.0 scheduler **正常停止**；不得热替换、删 socket 或直接改 SQLite。
2. 只读确认旧 scheduler 不再运行，并取得原 production config 内容及其 SQLite 路径。
3. 使用 v1.1、原 config 和原 SQLite 正常启动；先执行 `status`，核对 HELD 的 task、token、output root、reserved bytes 与执行时重测残留。
4. 通过 v1.1 `close-held` 接口关闭预占；残留应作为失败冒烟残留提交，未使用部分释放，且不删除文件。
5. 再次 `status`，确认该 HELD 不再计入 reserved，残留转入 committed。

本地包只保存了 held task id 和字节数，没有 token 与 output root，因而不能从本报告拼出可执行的 close-held 命令；需要 C 的正式安全交接材料补齐。当前不能关闭这一项。

## 2. Route-correction 日志与 UniTraj 消费路径

### 2.1 日志数量与锚点定位

`logs/server/dev.stderr.log` 恰有 61 行，内容完全相同：

`ERROR:scenarionet.converter.nuplan.utils:Route correction failed: 'NoneType' object has no attribute 'id'`

日志没有时间、recording id、actual anchor timestamp、start token、场景文件名或堆栈。因此：

- 日志事件数：61；
- 唯一受影响锚点数：无法确定，只能给出 `[1, 61]` 的集合基数范围；
- 具体锚点名单：无法关联；
- 需要补充：至少带场景 token/文件名的结构化日志，或按处理顺序可一一对齐的带序号 stdout/stderr。

不得把 61 行直接写成 61 个唯一锚点。

### 2.2 try/except 后是否继续地图和轨迹提取

运行结果证明该日志没有终止整体转换：`dev_final_reconciliation.json` 显示 2915/2915 场景文件、summary 和 mapping 全部齐全，fatal stderr 为空。因此能确认“异常被处理后，生产运行继续并为每个登记锚点产出文件”。

但 `task_D` 不含 `scenarionet.converter.nuplan.utils` 源码、其调用者或 Task C 的转换入口源码，无法在源码级确认：

- except 后是跳过 route correction、使用 fallback，还是保留部分原 route；
- 同一锚点是否继续完整地图提取；
- route correction 失败是否改变 route/lane 语义但仍允许文件落盘；
- 轨迹提取和地图提取的先后顺序。

结论状态：`RUNTIME_CONTINUATION_CONFIRMED; PER_ANCHOR_MAP_SEMANTICS_UNRESOLVED`。

### 2.3 UniTraj 实际消费的地图路径

本地保存的 Task E 原生 H5 路径能证明当前 UniTraj 消费了几何地图张量，而非只消费轨迹：

- `scripts/run_e_native_h5.py:33-42,115-136` 导入真实 `BaseDataset`、AutoBot/Wayformer，并调用 `process_data_chunk(0)`；
- 两模型 config 的 `line_type` 都包含 `lane`、`stop_sign`、`road_edge`、`road_line`、`crosswalk`、`speed_bump`，并设置 `map_range`、`max_num_roads`、`max_points_per_lane`、`point_sampled_interval` 和 `num_points_each_polyline`；
- 原生 H5 检查报告对所有 334 个 target 都记录 `map_polylines`、`map_polylines_mask` 和 `map_polylines_center`。AutoBot 为 `[256,20,29]`，Wayformer 为 `[384,20,29]`。

这些证据说明类型筛选后的地图 polyline 是模型输入的一部分。它们**不能**证明 route correction 无关，因为本地包缺少 `BaseDataset.preprocess/process` 和 map feature 构造源码；H5 也没有保存源 map feature 类型或 route id，无法检查 route 是否通过 lane/roadblock 筛选、中心线选择或地图裁剪间接影响 polyline。

要关闭这一语义问题，最小缺口是：

- 实际版本的 `scenarionet/converter/nuplan/utils.py` 及打印该错误的调用上下文；
- Task C 实际转换入口中地图/轨迹提取调用顺序；
- UniTraj commit `dea7c7447bb5ea68d907ef7e6f50cbcad80e7476` 的 `unitraj/datasets/base_dataset.py` 和相关 map/common utils；
- 能把 route 日志映射到场景 token 的记录。

这些文件不在 `task_D`，本轮按范围未到其他目录搜索。

## 3. 历史粗估口径

本地保存了 dev 开始 16:35:44、完成近似 17:31:54、总计 2915 场景：

- 全程约 3,370 秒；
- 历史平均约 51.9 场景/分钟；
- 退出后分配占用平均约 3,818,509 B/场景；
- 逻辑文件大小平均约 3,816,383 B/场景。

本地包没有 17:10 的中间完成计数，因此不能单独计算 17:10–17:31 区间吞吐。以上只是整段历史粗估，不替代分层预算，不构成训练 I/O 或训练速度保证。

## 4. 决定可否关闭

| 决定 | 状态 | 仍缺材料 |
|---|---|---|
| dev 产物完整性 | 可关闭：PASS | 无；2915/2915 已核对。 |
| 首次冒烟与 dev 共用同一账本状态链 | 可关闭：有证据 | 无。 |
| 首次冒烟与 dev 必为同一 scheduler OS 进程实例 | 不可关闭 | 首次冒烟 launch receipt/PID/启动日志。 |
| 同一 SQLite 无第二 scheduler 写者 | 不可关闭 | production config、SQLite 路径、server 实现、进程/socket ownership 记录。 |
| HELD 预占关闭 | 不可关闭且本轮未执行 | 当前在线状态、held token/output root、旧 scheduler 正常停止、v1.1 安全启动与 close-held 响应。 |
| 61 条日志对应的唯一锚点 | 不可关闭 | 带身份日志或严格序号关联材料。 |
| route-correction 对地图语义无影响 | 不可关闭 | ScenarioNet try/except 与调用链、UniTraj map preprocessing 源码、受影响锚点映射。 |
| route-correction 未造成登记产物缺失 | 可关闭：PASS | 2915/2915 文件、summary、mapping 精确一致。 |

