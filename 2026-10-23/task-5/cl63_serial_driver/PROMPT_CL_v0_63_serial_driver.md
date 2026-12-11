# 执行任务 CL v0.63：第 7–20 批与 dev 的串行 H5 驱动（只在本地实现与测试）

你是执行方，这是一个新会话。另一个会话正在服务器上运行第 6 批（CL v0.62），**本任务不得连接服务器**：不 SSH、不读服务器文件、不碰任何账本。全部工作在本地完成。

先读（按顺序）：
1. `D:\Codex\2026-10-23\task-5\cl61_h5_contract\PROMPT_CL_v0_61.md`（合同）与 `PROMPT_CL_v0_62_stage1.md`（阶段 1 的条件与判据）。
2. `cl61_h5_contract\stage0\STAGE0_REPORT.md`、`HANDOFF.json`、`code\`（7 个文件）、`evidence\local_tests\`。
3. 阶段 1 会话写在本地的 `stage1_driver.py`、`stage1_config.json` 及其本地测试（在 `cl61_h5_contract\` 下，找不到就停下报告，不要自己猜它们的位置）。
4. `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` §2.2、§2.3。

## 0. 目标与边界

把阶段 1 的单批驱动扩展为**按批串行**的驱动 `serial_driver.py`，覆盖训练第 7–20 批与 dev（第 1–5 批另行决定，不在本任务内）。每批的流程、判据、外壳参数与阶段 1 **完全相同**；本任务只增加“一批结束后自动进入下一批”的控制，以及 dev 的两处差异（第 3 节）。

不改：`run_full_autobot_h5.py`、`verify_full_h5.py`、`supervisor.py`、`base_dataset_provenance.py`、`d_parent.py` 的任何既有函数，E writer、checker、原生 `base_dataset.py`、账本代码。需要改动既有函数才能实现的功能，停下报告。

审批边界：本任务交付的是代码与本地测试，**不授权启动**。启动由审查方在第 6 批（以及可能的第 7 批）报告通过后另行放行。

## 1. 串行控制（每批一个完整周期，顺序固定：7, 8, …, 20, dev）

每批周期（与阶段 1 相同）：
预算四闸（新鲜 free；在途 = 生产账本在途 + 配置中绑定的隔离账本合计；未来义务 = 本批之后尚未完成的各批，按合同 §3 公式，dev 用估计值并标注）→ 核该批 recording 提交 token 与索引 token 为 COMMITTED → 预占一次 → `authorize_write(0, reserved)` 一次 → WRITE 外壳 → 退出证明 → provenance 与期望集合核验 → 未改动的 checker → VERIFY 外壳（全量读回 + collate）→ 两次快照 → commit → 写该批回执。

推进规则：
- 本批回执为 COMMITTED 且所有判据通过 → 进入下一批。
- 任一判据不满足、任一外壳异常结束、账本任一调用被拒 → hold → close_held → 写回执 → **整个驱动停止**，不跳过该批、不重试、不进入下一批。
- 每批开始前重新读取 free 与账本状态，不沿用上一批的数字。
- 每批独立的产物目录 `P/data/h5/train-s02-batch-00NN-autobot-full`（dev 为 `dev-v1-autobot-full`）、独立的 scope 名、独立的 plan 与 SHA。
- 总墙钟上限：每批 WRITE 与 VERIFY 各 6 h，整个驱动不设总上限，但每批超时按失败处理并停止。
- 驱动自身脱离 SSH（`start_new_session=True`、stdin `/dev/null`、日志在 `P/runtime/task_CL63_h5_serial/`），每批结束追加一行进度到 `progress.jsonl`，供只读轮询。
- **断点续跑不自动**：驱动停止后再次启动必须由人显式给出起始批次，且启动前核该批之前的全部批次在账本中为 COMMITTED、产物目录存在且树 SHA 等于其回执；不满足即拒绝启动。

## 2. §1.1 对照的处理

第 6 批有 859 目标的样本 H5 可做逐位对照；第 7–20 批各自也有样本闸门 H5（10/25 恢复运行时每批的 AutoBot 样本），路径与 SHA 在各批的 `ACCEPTED_BATCH.json` / E 回执中。每批同样做对照：样本 H5 中的全部目标在全量 H5 中逐键按 v0.50 精确规则相等；任一不等即停。对照范围写进回执（样本目标数 / 全量目标数）。找不到某批样本 H5 的记录 → 停下报告，不跳过对照。

## 3. dev 的两处差异（其余与训练批相同）

1. **允许名单**：阶段 0 的 `DEV_ALLOWLIST.json`（SHA `9a2237f8…`，2,915 条，含路径、SHA、scenario_id）。期望目标集合从 A 的 dev 名单生成（找到 dev 的锚点/目标登记文件并绑定 SHA；找不到就停下报告）。
2. **ego 清单**：回执中列出 ego 未通过冻结 `trajectory_filter` 的 dev 锚点（数量与清单），以及 ego 记录数；登记的 dev 评估总体 = ego 记录。dev 没有样本闸门 H5，§1.1 对照记为“不适用”，不以其他对照替代。

## 4. 本地测试（全部通过才交付）

用阶段 0 的方式：真实 `cross_stage_ledger.py` 跑本地临时 SQLite，外壳与 writer 用桩替代。至少覆盖：
- 三批连续成功 → 三笔 COMMITTED，进度文件三行，未来义务逐批递减；
- 第二批判据失败 → 第二批 hold → CLOSED_RESIDUAL，驱动停止，第三批没有预占；
- 第二批外壳异常结束 → 同上；
- 第二批四闸不过 → 预占前停止，无目录；
- 续跑：从第 3 批显式启动，前两批不满足“COMMITTED 且树 SHA 一致”时拒绝启动，满足时正常；
- dev 周期：ego 清单字段存在，§1.1 记为不适用；
- 每批 plan SHA 与 scope 名互不相同；
- 没有任何代码路径会删除、改名或改写已提交的产物。

## 5. 交付

`D:\Codex\2026-10-23\task-5\cl63_serial_driver\`：`serial_driver.py` 与配置模板、`REPORT.md`（中文：改动清单与 SHA、每条测试的结果、未覆盖的行为明确列出）、`HANDOFF.json`、`tests\`。报告末尾不写“可以启动”，启动与否由审查方决定。
