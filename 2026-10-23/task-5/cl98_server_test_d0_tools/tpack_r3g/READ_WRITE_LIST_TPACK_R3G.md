# CL v0.98 T2–T6 v4：路径、读取上限、写域（提议，未批准）

与 `tpack_r3\READ_WRITE_LIST_TPACK_R3.md`（c5cd8858…）相同的部分不重复。部署目录仍是 `P/code/task_CL98_entry_rev7_tpack`（从未部署），写域不变。

## 变化

| 项 | 上一版 | 这一版 |
|---|---|---|
| 每次 GPU 运行前的读取 | 无 | `nvidia-smi --query-gpu=index,uuid,pci.bus_id,name,memory.used,memory.total --format=csv,noheader,nounits` 和 `nvidia-smi --query-compute-apps=gpu_uuid,pid,used_memory,process_name --format=csv,noheader,nounits`，每次运行各一次 |
| 进程归属 | 无 | 只读目标卡上那些 PID 的 `/proc/<pid>/status`，取 `Uid` 行 |
| 取回 | — | 查询原始输出、卡信息、目标卡进程的 PID、进程名、显存和 uid，都进证据，其中含其他账号的进程路径和 uid |
| 写入 | — | 没有新增 |
| GPU 运行环境 | — | 多 `CUDA_DEVICE_ORDER=PCI_BUS_ID` |

**不做：** 不轮询、不重试、不换卡；不向任何进程发信号；不读其他卡上进程的归属。

运行次数 10、预占 9.75 GiB、预检读取和其余写入规则都不变。
