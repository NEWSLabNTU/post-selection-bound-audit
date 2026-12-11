# 正式网格执行链：剩余工作（v1，2026-11-10 约 03:55）

依据 `FORMAL_GRID_CHAIN_DESIGN_V5.md` 第五节的实现顺序，以及今晚已完成的部分（见 `WORK_LOG_V1.md`）。

## 已写好、尚未送审

| 包 | 内容 | 服务器测试 |
|---|---|---|
| 第 1 包 | 训练器 v7、产物校验 v7、E 判定工具、学习率选择、boundary v16、run v16、E 入口 | 判定工具（rules）、学习率选择（select）、E 入口（engentry）已通过；训练器（trainer7b、trainer7f）与产物校验（artifacts7）未跑完，部分结果留在服务器上 |
| 第 2 包（开头部分） | 调度器 v18：失败后核验并暂停 | 测试已写好（stage18、stage18c），还没跑 |

## 服务器恢复后的第一件事

1. 只读核查：
   - `free -m` 和 swap；
   - `uptime`，看服务器是否重启过；
   - 批次、预热进程、测试进程是否还在；
   - lraw1001 的状态。
2. 取回 trainer7b、artifacts7 留在服务器上的结果。
3. 按最终的文件内容，在一次调用里依次跑完全部套件，形成一份统一的清单。只在内存余量足够时才并行，而且最多两组。

## 待做（按设计顺序）

1. **C4b 暂停终态的端到端路径**：
   - supervisor v15：接受 NOT_STARTED_PAUSED、NUMERIC_FAILURE 和 OTHER_FAILURE；返回 PAUSED_AFTER_FAILURE 作为结局；run 的数量取自 spec，不再固定为 18；改用 artifacts v7；
   - accept v15：RUN_CLASSES 增加暂停类；把 PAUSED_AFTER_FAILURE 列入 RELEASE_OUTCOMES；
   - reconcile：照常释放占用；
   - 测试：用合成的失败，从暂停一路走到释放占用。
2. **C5 common v24**：把计划与策略投影参数化，包括阶段、入口、run 集合、U、请求字段和配额。新版本会连带 gate/runner、remote、executor，它们固定了这些文件的 SHA，都要跟着升版。
3. **C7 证据 readback**：新的动作类型 `task-evidence-readback`。
   - 前提：占用已释放，而且第一段已经登记了终态；
   - 只读第一段登记过的清单；
   - 在本地调用 `recorder_evidence` 判定。
4. **C10 只读评估入口（E-nf）**，产出 `NONFINITE_V0_REPORT.json`。
5. **E 计划生成工具**：生成 `skillformer_e_plan_v1`，包括 L 路线的 23 条、Q 路线第一段的 6 条和第二段、E-det，以及 U 的来源和网格。
6. **walk**：用真实入口和策略副本，从上传走到启动、再到 readback，走到 SSH 边界为止；先在 E 的计划上走一遍。
7. **C6 codec v3、C1 boundary v17（正式 gate）、C9 写入包**：这些要在 E 之后、第 2 步登记写入之前完成。

## 需要用户的事（不变）

- 复审：派发文本早上交给用户，转给 Codex。
- U、规模、预算、E 的计划与上限，以及 E 之后的每一个动作。今晚的委托授权我在决策点替你决定，但这些都还没到。
