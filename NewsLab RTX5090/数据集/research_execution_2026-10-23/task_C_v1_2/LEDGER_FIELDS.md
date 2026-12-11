# 跨阶段总账字段

总账是 `cross_stage_ledger.sqlite3`。只有 `production_entry.py ... serve` 所在的调度器进程打开并写入 SQLite；场景与 H5 writer 只通过项目内、权限 `0600` 的 Unix socket 请求操作。

## budgets

- `stage`：`scenes`、`wayformer_h5` 或 `autobot_h5`。
- `cap_bytes`：阶段十进制字节预算，分别为 0.90、2.25、1.10 TB。
- `fixed_overhead_bytes`：该阶段固定开销。生产配置沿用已批准的 4 GiB 非 writer 包络；临时目录、索引、日志等仍须放在任务预占根内，不能把此字段当作任意写入额度。

项目预算闸对目标阶段计算：

`committed_bytes + active_or_held_reserved_bytes + fixed_overhead_bytes + next_or_extension_bytes <= cap_bytes`

## reservations

- `token`：不可猜测的任务预占 ID。
- `task_id`：唯一任务名。
- `stage` / `component` / `output_root`：预算归属及唯一受控输出根。
- `reserved_bytes`：已批准的最大分配字节；任务超出前必须先成功 `extend`。
- `actual_written_bytes`：writer 最近上报的任务树实际分配字节，单调不减。
- `state`：`ACTIVE`、`HELD`、`COMMITTED` 或 `CLOSED_RESIDUAL`。失败残留转 `HELD`，不会自动释放或删除。v1.1 的人工 `close-held` 在确认 worker 已退出、输出树没有进程引用且连续 2 秒两次快照完全稳定后，把实际残留登记成 `HELD_RESIDUAL_COMMIT` artifact；只有 `reserved_bytes - actual_residual_bytes` 退出预占。

磁盘闸在每次派发、追加及长任务写前检查时重新读取 `df` 等价值：

`current_free_bytes - sum(max(reserved_bytes - actual_written_bytes, 0)) - next_reservation_bytes >= 4,000,000,000,000`

当前 `df` 已包含已经落盘的部分，所以只再次扣除尚未写入的预占。写前授权的下一块已经包含在当前任务未写预占中，不会重复扣减。

## artifacts

- `artifact_id` / `task_id` / `stage` / `component` / `path`。
- `actual_allocated_bytes`：提交时任务树的实际分配字节，而不是逻辑文件长度。
- `sha256`：任务清单哈希（目录使用稳定相对路径 + 内容清单哈希）。
- `source`：`LEGACY_BASELINE` 或 `PRODUCTION_COMMIT`。

旧标签场景目录以服务器 `du -s -B1` 快照的 `169,375,997,952` 字节初始化为 `scenes` 已提交占用。为落实“所有产物”覆盖，两个既有场景试转目录（`107,794,432` 与 `98,185,216` 字节）也计入 `scenes`，既有 AutoBot 原生 H5 工程缓存 `914,694,144` 字节计入 `autobot_h5`。调度器首次建账时重新遍历并核对这些分配字节；不一致就拒绝初始化，文件均保留原位，不移动、不删除。

## events

审计事件只追加：预占、追加、写前授权、提交、保留及拒绝返回。闸门拒绝发生在事务内；失败事务不会留下半次追加或半次预占。

`held_reservation_closed` 还记录原 `actual_written_bytes`、关闭时实际分配字节、进程退出证明模式、两次稳定性检查、释放的未用额度以及是否修改/删除文件（固定为 `false`）。关闭接口本身没有文件写入或删除代码路径。

## v1.2 批次库边界

`thin_batch_control.py` 使用独立 batch-control SQLite 和独立 Unix endpoint；它不打开或写入本生产预算总账。生产预算仍由上述单写者 scheduler 管理。批次库只保存哈希绑定、生命周期、唯一 charge、gate receipt 和一次性 boundary admission。
