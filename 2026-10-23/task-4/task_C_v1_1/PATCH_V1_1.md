# v1.1 HELD 预占关闭补丁

## 修复范围

v1.0 能把失败任务置为 `HELD`，但不能在人工核对后释放未使用额度。v1.1 新增 `close_held` RPC/CLI，保持原数据库 schema，不修改冻结预算、现有 committed artifact、场景转换或 H5 内容。

关闭成功执行一个原子账本转换：

1. 精确匹配 token、task ID、stage 和输出根，且原状态必须是 `HELD`。
2. 若提供原 worker 的 PID/start ticks，则拒绝相同进程身份仍存活的情况。v1.0 遗留任务未绑定 PID 时，使用项目 writer 合同下的保守路径静默证明。
3. 两次扫描 `/proc`：命令行、cwd 或 fd 仍引用输出树即拒绝。
4. 间隔 2 秒测量两次残留树；相对路径、类型、逻辑尺寸、分配块或 mtime 任一变化即拒绝。
5. 把第二次测得的 `actual_allocated_bytes` 插入 `artifacts`，source 为 `HELD_RESIDUAL_COMMIT`。
6. reservation 状态改为 `CLOSED_RESIDUAL`，`actual_written_bytes` 改为当前实际残留。仅 `reserved-actual` 退出预占。

补丁不删除、移动、重命名、截断或写入残留文件。残留超过原预占会拒绝并要求追加，而不是漏账。

## 兼容性

- SQLite schema 不变，可直接打开 v1.0 已有总账。
- 运行中的 v1.0 调度器不支持新 RPC，不能热改。必须等它退出后由 v1.1 重新打开同一总账。
- 现有 dev writer 运行期间不得重启调度器；本修复不阻塞 dev。
