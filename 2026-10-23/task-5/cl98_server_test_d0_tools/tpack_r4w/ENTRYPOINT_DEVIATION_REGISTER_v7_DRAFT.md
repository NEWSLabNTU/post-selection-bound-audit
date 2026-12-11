# 入口偏离登记 v7（CL v0.98；DRAFT_NOT_FROZEN）

基础：`tpack_r3\ENTRYPOINT_DEVIATION_REGISTER_v6_DRAFT.md`（d5fce1de…）。未在下面提到的条目保持不变，原件保留。登记不等于批准。依据：`RULINGS_2026-11-01_r4w_dev_answers.md`。

| # | 项目 | 上游 | 本次测试 | 备注 |
|---|---|---|---|---|
| D-46（新增） | PyTorch 分配器上限 | 无 | GPU 运行 `gpu_allocator_limit_mib=4096`，首次 CUDA 分配前设置；CPU 上必须为 null，不生效 | 只约束 PyTorch 分配器，不含 CUDA 上下文。OOM 算运行失败。不改 batch、累积、精度等实验取值 |
| D-47（新增） | 显存峰值记录 | 无 | 运行结束时记 `max_memory_allocated`、`max_memory_reserved`，失败后也记 | 只记录。CPU 上不生效 |
| — | 不是入口偏离，记在这里备查 | | 等待、共卡判据和目标卡检查都在 `job_r4w.py`，不在入口 | 入口不知道自己是 A 还是 B |

逐行说明：`REV7_TO_REV8_NOTES.md`。
