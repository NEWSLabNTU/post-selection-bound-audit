# 阅读记录 part 3：CL417 第 4 步（14:33–14:36，2026-11-23）

写前读钟：2026-11-23 14:36（UTC+08:00）。审查方。

- `job_formal_local.py`（a85d4d20…）：补读第 346–469、521–739、776–889 行。至此除 740–775 行（计时汇总，只读了开头）外全部读过。要点：运行中的采样器对卡上别人的进程读属主失败只记字符串、不停（:447–450）；运行后的各项核对（步数、逐 epoch 顺序、身份清单、事件、lineage、预算、结束记录，:543–800）任一有问题都进 `why`，M_X 因而不是 completed_finished，M_Y 会被门拦住。没有发现与 WALK 及其补充 01 不一致之处。
- 臂起动脚本 `start_241_my_cl526.sh`（fd95500e…）第 1–130 行读完：目标目录存在即停；卡在 04:00.0 总线、空闲不足或有 MPS 只是“绑定后由任务等待”，不停；空间 150 GB 线；20 个正式 H5 的大小与 mtime、20 条符号链接、40 个 file_list 摘要、臂的冻结清单摘要，任一不符即停。都在花费之前。
- 排练绑定的字节（已核）：`rehearsal_02\fixtures.txt` 列出 installer cd256a0e…、arm fd95500e…、watch ce7cacdd…、probe 3454b2a1…，与放行包相同；`REHEARSAL cases=136 failed=0`。poll4 排练 `cases=829 failed=0`，运行的是 poll4 ac731d90…、probe 0041c0a4…（与现在在跑的相同，执行方读数）。启动后核验排练 `cases=206 failed=0`。
- `report_review_01\index.txt` 全部 87 条标题与 `behaviour.txt` 全部 25 条读完：它们针对报告正文第 1 版，交付的是第 3 版。
- 设计 5.3 的卷宗：`cl526_cl417_cpu_rebuild\RULING_CL417_CPU_REBUILD.md` 第 9–46 行、封存判断全文、`verdict_AB.txt` 全部行（54 项 0 失败；三份配置的 param_bytes b8b01e0d…、initial_model_state 24bee786… 两两相同；seeded torch 状态 38f702ea… 等于 M_X v2 的记录）。CL526 第 5 行写明“是否足以满足 5.3 由用户在结果回来后确认”，用户尚未确认。
- 没读：`train_entry.py` 其余部分；测试框架脚本本身；13:59 查询的判定与排练脚本；更正说明第 97–285 行。
