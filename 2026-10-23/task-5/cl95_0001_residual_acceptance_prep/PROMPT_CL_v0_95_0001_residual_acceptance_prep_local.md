# 执行任务 CL v0.95：第 0001 批残留验收路线的本地可行性准备（仅本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.95：0001 残留验收本地准备」。用户批准原文另存为批准附言并绑定；冲突时附言优先。建议新开本地会话执行；**全程不连接服务器**。

依据：用户 2026-10-31 09:48 裁定（`cl95_0001_residual_acceptance_prep\RULINGS_2026-10-31_0948_cl90_route.md`，89bb7e1e39d889a147e9c6ba632e0cab977a18961625bd9a8ac2fc926b82ff7d）：「应先做残留验收路线的本地可行性准备，重写留作后备……核齐原样验收路径的全部输入和条件，准备独立配置及测试计划，不改残留、不补造历史回执、不调用验收。若发现还须修改验证器或放宽判据，停下再裁。实际验收必须另批，不能把这条意见当运行许可。」

目的：判断第 0001 批（token 675f6a5dba724b13a7c382cb01884083，CLOSED_RESIDUAL）能否**按已部署驱动 v4.1 的 `accept_residual` 原样路径**验收；若能，备齐独立配置草稿、输入绑定表与服务器测试计划；若不能，写明卡在哪一条、需要什么裁定。

## 0. 边界

- 新文件只建在 `D:\Codex\2026-10-23\task-5\cl95_0001_residual_acceptance_prep\`；所有既有文件只读，一律不改。
- 不连接服务器；不调用 `accept_residual`、ACCEPT_EXPECT、ACCEPT_VERIFY；不重算、不补写、不补造任何历史回执、退出证明或 `tree_state`；不改残留、账本或已部署配置。
- **停止条件**：发现原样路径需要修改驱动、验证器、检查器、规则版本，或需要放宽任何判据（含 v0.74 契约修订 b1022060… 的成员与容差规则）才能通过——停下，写明位置与原因，交报告，不自行设计替代判据。
- 措辞（用户 09:48）：`attempts=2` 是退出证明检查的次数，不是 WRITE 跑了两次；最后心跳的 `memory_current_max` 是截至该次心跳的最大值，不写「当时内存正停在上限」；OOM 原因保持未定；本次三级 InvocationID 可登记为今后比较的基线，但未来两次相同不自动证明计数从未重置。
- 「WRITE 综合退出证明 false」与「close_held 的 `PID_START_IDENTITY_EXITED` 证明」是两份不同证明，分开写；前者不补，后者是否满足 `accept_residual` 第 1524–1525 行按源码判断。

## 1. 依据（先核全 SHA；只有前缀或无期望值的实算后标「本次首次登记」）

**本批证据**
- `cl90_c2r_0001_readonly_check\CL90_REPORT.md` eff77418f16452009a01eb952695c6608c91fbfd8d33c9a6c3cbea4929b11d8f（§3 回执字段、§4 产物、§5 验收条件表 24 行与缺项清单）
- `cl90_c2r_0001_readonly_check\evidence\check\attempt_01\` 下的 stdout / stderr / PAYLOAD（SHA 实算登记；回执 base64 可在内存中解码，SHA 须等于 c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1，不落盘）
- `cl88_1_c2r_tools\STAGE_C_RUN_REPORT.md` 307af6c5513dad9c82f8e4c2d8a03e3fddeed75a862dc6d566d75db24ef96c3e

**驱动、配置与部署代码**
- `cl83_driver_v4_1\serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70（`accept_residual` 第 1463–1600 行起，按实际行号核）
- `cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2（服务器上为 `serial_config_c2r_v4_1.json`；`acceptance` 现只有第 0008 批）
- 部署代码以 `cl83_driver_v4_1\PAYLOAD_MANIFEST_v4_1_DRAFT.json`（4e340c5c…）的 `code_files` 为准，本地副本在 `cl76_supplement_6_7\deploy\task_CL76_supplement_v1\`（`expected_set.py`、`verify_full_h5.py`、`v4_rules.py`、`d_parent.py`、`supervisor.py` 等；SHA 逐个实算并与清单比对）
- `cl88_1_c2r_tools\record\RESUME_EXCEPTION_RULING_dev-v1_c2r.json` 8280ade7a5c42681e9fdfd2d25c9006d0f72b4095d6ca00929a7b8d4182e4224 与 `cl88_1_c2r_tools\STAGE_B_DEPLOY_REPORT.md` cb402d0039bce975109a1994b14e8af20281c73811c6f8e6ce0b65fffd0c92d3（当前服务器部署状态）

**先例（第 0008 批验收）**
- `cl75_driver_v4\stage_b3\STAGE_B3_REPORT.md` 9393c3c9dc808167e713a28a8d3b9119e816410057f590643024ed116491963b，同目录 `B3_PREP.md`、`remote_stage_b3.py`、`run_stage_b3.py`（SHA 实算登记）。先例用的是驱动 v4（CL75），本批对应 v4.1：逐项对照 `accept_residual` 在两版之间的差异，不默认相同。
- ACCEPTANCE 记录 e85e1ae1…（由 B-3 报告定位确切路径与完整 SHA）

**契约与规则**
- `cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md` b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005（三层残留验收、成员与容差规则）

## 2. 做什么

**2.1 条件逐条闭合表**（主交付，`ACCEPTANCE_FEASIBILITY_0001.md`）：以 CL90 报告 §5 的 24 行为底，按 v4.1 源码逐行核「验收」列要求的条件，每行写：源码行 / 要求的确切值或判据 / 本批现有证据及来源 / 状态（已满足 · 可由新配置满足 · 须服务器读取 · 须运行验收才能得出 · 不满足）/ 不满足时是否触发 §0 停止条件。特别写清：
- #14、#15：新配置的 `acceptance` 条目各字段（`batch_id`、`token`、`output_root`、`close_receipt.path / sha256`、`expected_tree_state_sha256`）的取值来源。`close_receipt` 指本批 BATCH_RECEIPT（c8a2e2e0…，路径按 STAGE_C_RUN_REPORT / CL90 证据中的 `receipt_path` 或控制目录实际路径核定）；`expected_tree_state_sha256` 的候选来源是 `close_held.residual.tree_state_sha256`（25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0）——写明它为何可作期望值、由谁登记，不由本任务宣布已核。
- #17、#20、#24：哪些只能在服务器上现场计算（当前 `tree_state`、进程引用），由 `accept_residual` 自身完成还是需要预读。
- #19：`worker_exit_proof.mode` 等于 `PID_START_IDENTITY_EXITED` 是否满足第 1524–1525 行。
- `scene_manifest.sha256`（第 1478 行）的取值来源与第 0001 批 `sequence` 条目。
- ACCEPT_EXPECT / ACCEPT_VERIFY 的外壳资源参数（是否与 WRITE 相同的 MemoryMax 12 GiB 等），并按先例列出第 0008 批的实际时长与资源读数。只登记，不改参数；本批 WRITE 曾以 -9 结束而原因未定，这一风险照实写入测试计划，不给概率。

**2.2 独立配置草稿**（`SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json`）：以 0dc9a652… 为底，只新增第 0001 批的 `acceptance` 条目（原 0008 条目是否保留由源码要求决定，写明理由）；其他键逐字节不变，交 diff。写明：`load_config` / `check_code` 对配置 SHA 与部署的要求；该配置要在服务器上生效需要哪种部署（新文件名、不覆盖现有 `serial_config_c2r_v4_1.json`）；是否需要新的异常 / 裁定记录（第 1530–1539 行 `--ruling`）。不部署。

**2.3 服务器步骤计划**（`SERVER_PLAN_ACCEPT_0001.md`，供日后分批审批）：部署 → 只读预检 → `accept_residual` 一次运行的命令行、输入绑定、写入位置与写入预算（ACCEPTANCE 记录、ACCEPT_* 回执写在哪里、是否触及账本）、停止规则与证据清单；与先例 B-3 的对照。只写计划，不制作可直接运行的远端脚本。

**2.4 夹具**（可选，只在不需要服务器的部分）：用合成配置验证 `acceptance` 条目与 `sequence`、token、output_root、tree_state 参数一致性检查（第 1476–1479 行）会如何响应；夹具值标为合成，不进草稿配置。

## 3. 交付后停

`REPORT.md`、`ACCEPTANCE_FEASIBILITY_0001.md`、配置草稿与 diff、`SERVER_PLAN_ACCEPT_0001.md`、（若做）夹具结果、`INPUT_INVENTORY.md`（确切路径 + 完整 SHA）、`DELIVERY_MANIFEST.sha256`。结论只能落入三类之一并写明依据：**原样路径可行（待服务器步骤）** / **原样路径在第 N 条受阻，须裁定** / **证据不足以判断**。不推荐、不启动重写路线；重写作为后备，只在报告末尾一行列出它与本路线互斥或可并行的地方。
