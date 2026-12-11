# 入口偏离登记 v9（CL v0.98；DRAFT_NOT_FROZEN）

基础：`tpack_r5w\ENTRYPOINT_DEVIATION_REGISTER_v8_DRAFT.md`。未在下面提到的条目保持不变，原件保留。登记不等于批准。

| # | 项目 | 上游 | 本次测试 | 备注 |
|---|---|---|---|---|
| D-48（改值） | `exp_name` | `config.yaml` 第 2 行 `'test'` | 所有运行 `cl98-t7` | 规则与 v8 相同，只换值 |
| D-49（新增） | 每设备 batch | `autobot.yaml` 第 21 行 128 | 候选 64、128，由工具按规则选 | 入口只在 GPU 段放开 1、64、128；CPU 段仍只收 1。上游有效 batch 的核对见 `UPSTREAM_EFFECTIVE_BATCH_T7.md` |
| D-50（新增） | `float32_matmul_precision` | 上游未设 | `medium` | RULINGS 1609。这是配置决定，T4–T6 在 `highest` 下的结果在其范围内仍有效 |
| D-51（新增） | `gpu_allocator_limit_mib` | 上游无 | `null` | 只用已有字段，不设上限。T7 的筛选口径是 `nvidia-smi` 进程显存 |
| D-52（入口新增） | 每步计时 | 上游无 | GPU 运行多写一个 `timing_rank0.jsonl` | 单独成文件，因为步日志逐行比对，时间每次都不同。CPU 运行不写 |
| D-53（入口改动） | 分配器峰值记录 | 上游无 | GPU 运行都记，不再要求设了上限 | rev8 只在有上限时记。CPU 运行仍不记 |

**rev9 的入口改动：** 只有 `entry_config.py` 和 `train_entry.py`，见 `REV9_CHANGES_FROM_REV8.md`。入口的其他部署文件和配置模板都与 r5w 的 rev8 字节相同，有测试核对。
