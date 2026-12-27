# MIG 测量 b1 验收计划 r2（补充 ACCEPTANCE_PLAN_MIG_B1.md a489b283）

r2 只改三处，其余各行照旧；演练与真实运行都用 r2 的文件（tree_b1_r2、waiter_mig_b1_r2）。改动原因是这个 MIG 档期只有一次。

| 改动 | 理由 | 对应行 |
|---|---|---|
| 设备核对只要求 CUDA_VISIBLE_DEVICES 等于 MIG 编号且只见一个设备，设备名与显存总量改为记录 | 设备名的写法没有核实过；编号与 GPU0 的对应由启动脚本用 nvidia-smi -L 核对 | B4：名字含 7g.40gb，或显存总量为 42,406,903,808 B（CL722 在这块 MIG 上的读数） |
| 启动脚本等 GPU0 显存降到 64 MiB 以内，最多 60 秒 | WF07 刚退出时显存可能还没放完 | B0.3 重做一次拒绝 |
| 准入不再读 NAS 回执 | NAS 挂住会让启动挂死；权重由程序按谱系摘要核对，不符就中止 | B0.1 |

核对脚本：tools/check_mig_run_r2.py；本机替身测试：tools/local_test_b1_r2.py；等待程序演练仍用 tools/check_rehearsal_mig_b1.py。
