# CL v0.98 T2–T6 v3：路径、读取上限、写域（提议，未批准）

与 `tpack_r2\READ_WRITE_LIST_TPACK_R2.md`（2d7c3dc7…）和它引用的原清单相同的部分不重复。路径简写同原清单，其中 `D` 改为 `P/code/task_CL98_entry_rev7_tpack`。

## 变化

| 项 | 上一版 | 这一版 |
|---|---|---|
| 部署目录 | `task_CL98_entry_rev6_tpack`（从未部署） | `task_CL98_entry_rev7_tpack`，须不存在 |
| 部署文件 | — | 多一个 `entry_lr_adapter.py`，0444，SHA 绑定 |
| `t2-trainer` | 不建模型 | CPU 上构造一次模型和优化器；结果写入本运行根的 `run_events.jsonl`（已在取回名单内），不多写文件 |
| `cmp-t6-milestone` | 只读 `t6-whole` 的步日志 | 再读 `t6-whole` 的 `RUN_LINEAGE.jsonl` 和第 9、10 epoch 两个 checkpoint，CPU，不写 |

运行次数 10、预占 9.75 GiB、预检读取、写入规则和「不做」清单都不变。没有新增服务器读取项目来查 `interval` 默认值。服务器上不留计划内的 HELD；运行失败时的 hold 规则不变。
