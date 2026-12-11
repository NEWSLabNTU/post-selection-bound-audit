# 执行任务 CL v0.62：阶段 1 —— 第 6 批 AutoBot 全量 H5 在生产账本下首跑

你是执行方（续用阶段 0 的会话）。先读 `D:\Codex\2026-10-23\task-5\cl61_h5_contract\PROMPT_CL_v0_61.md`（合同）和你自己的 `stage0\STAGE0_REPORT.md`、`HANDOFF.json`。

审查方于 2026-10-27 读完阶段 0 报告后放行阶段 1，放行依据与附加条件见第 1 节。**本提示授权的生产操作只有一项：第 6 批一次全量 H5 写入**，流程为：预算四闸 → 在生产账本预占一次 → 授权一次 → 外壳内写出 → 外壳内读回核验 → 提交；任一判据不满足 → hold → close_held → 报告。**不授权**：重试、第 7–20 批、dev、训练、改动任何已提交产物、关闭旧 1 GiB HELD、手改账本。

安全约束沿用 v0.51 第 0 节原文；SSH 参数沿用 v0.50；每段服务器脚本开头 `nvidia-smi`。隔离账本只以 `immutable=1` 打开。停止规则不变。

## 1. 放行依据与附加条件（审查方）

依据（来自阶段 0 报告）：首批关联 1,416/1,416 闭合；dev 允许名单 2,915 唯一；`production_entry.py` 两版差异 9 处全部在生命周期与账本，构建、序列化、写出场景的行相同；provenance 补丁只插入行、484 值逐键相等；D 父进程 6 条失败路径都落到 hold → CLOSED_RESIDUAL；V0–V8 全部通过。

附加条件（均为阶段 1 的硬性要求）：
1. **预算四闸的在途量**：生产账本在途（旧 1 GiB HELD）**加上** v0.60 记录的隔离账本未结承诺原始合计 42,422,243,329 B（不去重，按最保守口径计入外部承诺）。未来义务 = 第 7–20 批按合同 §3 公式逐批计算（目标数取 A 名单各批登记数）+ dev 估计（2,915 × 10.2 × 684,254 × 1.25，标注为估计）。四闸任一不过即停，不预占。
2. **`W.Quota` 的上限 = 本批预占**，使 Python 级配额与 FSIZE 一致；tmpfs 中 `0.pkl` 计入该配额，预占已覆盖。
3. **D 父进程在服务器上脱离 SSH 运行**：`start_new_session=True`、stdin 为 `/dev/null`、stdout/stderr 写到 `P/runtime/task_CL62_h5_batch0006/` 下的持久日志（控制目录，只放日志、plan、回执，总量在 16 MiB 固定允许额内）。启动后在同一 SSH 内确认父进程 PPID=1、自成 SID，然后断开。V7B 的“断线即失败”只适用于内壳与其父进程之间，不适用于本机 SSH。
4. **观察**：只读 SSH 轮询，间隔不少于 10 分钟；最多等待 10 小时（WRITE 与 VERIFY 各 6 小时上限，合计不超过 10 小时后按超时处理）。不发信号、不重试。
5. **旧 1 GiB HELD** `973eb53b…` 保持原状，只在回执中记录（输出根不存在，`close_held` 会被拒，不强制）。
6. **group 名与 `dataset_name` 沿用 W:414 的 `batch_id + '_sample'`**（不改 W）。这是命名痕迹，写进回执与登记；它与第 6 批样本 H5 相同，不影响 §1.1 对照。
7. `run_full_autobot_h5.py`、`verify_full_h5.py`、`d_parent.run_batch` 的首次真实运行就是本次。失败即停，产物留存，不改了再跑。

## 2. 阶段 1 配置（运行前生成并绑定 SHA，写入 plan）

| 项 | 值 |
|---|---|
| 批次 | train-s02-batch-0006；锚点 3,532；A 登记目标 41,600 |
| 允许名单 | 第 6 批已提交生产索引的 `scene_manifest.json`（10/25 恢复提交，索引 38,797,312 B）；绑定其 SHA 与 24 条 recording 的提交 token |
| 期望目标集合 | A 名单（`355221cd…`）中第 6 批 3,532 个锚点的全部登记目标，`ego` 按场景 `metadata.sdc_id` 替换 |
| 产物目录 | `P/data/h5/train-s02-batch-0006-autobot-full`（必须不存在） |
| 预占 = FSIZE | 36,118,081,536 B |
| 文件数上限 N | 16 |
| M / swap / TasksMax | 12 GiB / 0 / 64 |
| T（runtime tmpfs） / `/dev/shm` | 2 GiB / 64 MiB |
| 单次外壳墙钟 | 6 h |
| 代码绑定 | E writer `74afc0e0…`；checker `dee55254…`；原生 `base_dataset.py` `c190bd89…`；补丁版 `8eb457b6…`；阶段 0 `CODE_MANIFEST.json` 全部 SHA；`shared_budget.py` `69d650f2…`；`cross_stage_ledger.py` `81af7620…` |
| 对照基线 | 第 6 批样本 `0.h5` SHA `98aca37d…`，859 目标 |
| 解释器 | 与第 6 批样本闸门相同的 `unitraj_cu128` Python 3.10.22 |

## 3. 判据（合同 §1 的六行，逐项给出原始数字）

1. 写入前：每个场景文件 SHA 等于允许名单；读后 `metadata.scenario_id` 等于名单；3,532/3,532。
2. 写出后：provenance 行数 = H5 记录数 = 41,600；`(scenario_id, center_objects_id)` 集合 = 期望集合（缺/多/重复/未映射 0）；ego 目标与 sdc 映射全对；每行 `slot_object_ids[0] == center_objects_id`；未改动的 checker 结论 PASS。
3. 资源：产物目录文件数 ≤ 16；分配字节 ≤ 预占；`memory.events` 无 oom_kill；`memory.swap.current` 与 `swap.peak` 为 0；记录 `memory.peak` 与墙钟。
4. 读回（VERIFY 外壳，未打补丁的 `c190bd89`）：41,600 条逐条读出并 collate(batch_size=1)，dtype/shape 与样本记录一致；§1.1 对照：859 个样本目标逐键按 v0.50 精确规则相等（dtype、shape、非 NaN 按位、正负零区分、同位置 NaN 相等），任一不等即停。
5. 提交：退出证明成立；两次快照树 SHA 相同；commit 字节 = 产物树分配字节；commit 后树 SHA 不变。
6. 失败：hold 实测值 → close_held（外层 PID 身份）→ 回执；产物目录不删不改。

## 4. 交付

`D:\Codex\2026-10-23\task-5\cl61_h5_contract\stage1\`：`STAGE1_REPORT.md`（中文；状态取 COMMITTED / HELD_CLOSED / STOPPED_BEFORE_RESERVE 之一；第 3 节每条判据的原始数字；四闸数值；实测墙钟、`memory.peak`、H5 字节、每目标字节；旧 HELD 记录；命名痕迹登记；留下的全部服务器文件）、`HANDOFF.json`、`evidence\`。结论只写观测事实，不写“可以继续第 7 批”。
