# 入口偏离登记 v4（CL v0.98；DRAFT_NOT_FROZEN）

基础：`route_a\ENTRYPOINT_DEVIATION_REGISTER_v3_DRAFT.md`（3f0fb4e8…）。**v3 及更早版本中未在下面提到的条目保持不变，原件保留。** 登记不等于批准。依据：`APPROVAL_NOTE_CL_v0_98_entries_D0fix_Tpack.md`（5d0f2669…）。

| # | 项目 | 内容 | 依据 |
|---|---|---|---|
| D-43 | CPU 的 `devices` | CPU 只接受整数 1；GPU 仍只接受一元素列表，整数拒绝。每设备 batch 按整数或列表长度计算。CPU 写法的最终依据（两份 `cpu.py`）未读，预检核对，不符就在 T2 前停 | 第三部分 |
| D-44 | 比对工具 | `tpack_compare.py`：调用既有 `compare_runs`，增加恢复运行与不中断运行的比对。不是入口运行路径的一部分，随部署但不进入 `entry_code_sha256` | 第三部分 |

环境例外表从空表变为 5 条精确条目（`6660749d…`）。这批准的是这些具体观察，不是安装方式正确或整个包已证明兼容。

**v3 第 3 节仍然有效：** 训练读 H5 使用原生 `base_dataset`，与 H5 生产时用的 provenance 副本不是同一份文件，等价性留到 T3 核对。
