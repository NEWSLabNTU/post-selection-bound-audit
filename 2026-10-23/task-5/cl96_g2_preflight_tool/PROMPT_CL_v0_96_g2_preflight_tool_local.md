# 执行任务 CL v0.96：第 0001 批残留验收 G2 只读预检——本地工具准备（仅本地）

状态：DRAFT_FOR_REVIEW。启动粘贴行：「批准 CL v0.96：G2 预检工具本地准备」。用户批准原文另存为批准附言并绑定；冲突时附言优先。建议新开本地会话执行；**全程不连接服务器、不登记 SSH 尝试**。

依据：用户 2026-10-31 11:10 裁定（`cl96_g2_preflight_tool\RULINGS_2026-10-31_1110_g2_tool_prep.md`，aa8252f26db88e660926895ec1ee7fc3abd92134253500e2e68252cda733d44f）第 3 点；计划 `cl95_0001_residual_acceptance_prep\SERVER_PLAN_ACCEPT_0001_v3.md`（4182b767ca8cad17e0985a2c5fc362ae17be64c6cc6966166878a584bd297ee0）的 G2 节；补充勘误附言 `APPROVAL_NOTE_CL_v0_95_erratum_plan_rev.md`（2c0ebf8dd75f26e6789434e68ff71ea34426b919d9504e38beb472a0857e5997）第 4 点（预检加入当前 0.h5 完整 SHA 比较）。

目的：制作一份只读预检工具（远端 stdin 脚本 + 本地 runner），供日后单独批准的一次 G2 SSH 使用。本任务只到本地工具、夹具与 SHA 为止。

## 0. 边界

- 新文件只建在 `D:\Codex\2026-10-23\task-5\cl96_g2_preflight_tool\`；其余目录只读，一律不改。
- 不调用 `accept_residual`、ACCEPT_EXPECT、ACCEPT_VERIFY 或驱动的任何写入路径；不部署 G1 候选配置；不改残留、账本、驱动、验证器或判据。
- 远端脚本只读：不写服务器文件，不开写模式，不初始化 CUDA，不 import torch / h5py / 驱动模块（如需复用驱动的计算口径，按源码在脚本内重写为纯读取实现，并在 diff / 说明中逐行对照源码出处；不能复用的部分标「口径未复现」，不猜）。
- **读取边界沿用已审规则，不重新发明**：以 `cl90_c2r_0001_readonly_check\remote_c2r_0001_readonly_fix2.py`（607087f1483259261265a16f218738fa5db30866bfe0c8ca2cea9d9bea39c40b）与 `run_c2r_0001_readonly_fix2.py`（ae3def295893001c7ddd61b30e9661fc5ed1abb29466b0d38408a5424ea5ab46）为底派生——白名单按文本比对后逐级 lstat、任一级为链接即拒绝、打开后核 inode、读取以打开前大小为界且按实际读取量计费、读后复核、四态 present / confirmed_absent / read_failed / not_checked、有界输出、未知不写成不存在、无 timedatectl、先 nvidia-smi。派生交 diff。
- 时间与状态措辞：所有读数只表示「该次观测」；不宣称运行期间不变。

## 1. 依据（先核完整 SHA；只有前缀或无期望值的实算后标「本次首次登记」）

- 计划与裁定：上列三份；`cl95_0001_residual_acceptance_prep\APPROVAL_NOTE_CL_v0_95.md`（0495dc0f…）、`RULINGS_2026-10-31_1047_budget_withdrawn.md`（cafd7bcb0db85ba5fb739bc9570d185993a684511d01c490ea694511919c08c6）。
- **服务器既有配置**：`cl88_1_c2r_tools\config\SERIAL_CONFIG_C2R_v4_1_B.json` 0dc9a6528161def3216bc3e011b4660b24007f50f4ace45e236d458fcfe0b9e2（服务器上为 `serial_config_c2r_v4_1.json`，远端实读核 SHA）。
- **本地候选配置**：`cl95_0001_residual_acceptance_prep\SERIAL_CONFIG_C2R_v4_1_ACCEPT_0001_DRAFT.json` 629c34730bef8e2bc186ffc88a54b88fee7f13ccd1be55d2b19dfd01e8daeea2。只在本地 runner 内存中核验（SHA、结构差异只为 `$.acceptance[1]`、batch_id 不重复），**不为预检落盘到服务器，不声称它已部署或已通过服务器路径型 `load_config`**；远端脚本若需其中字段，只能以 stdin 内嵌的常量形式携带并在报告中标「候选值，未部署」。
- 驱动与预算代码：`cl83_driver_v4_1\serial_driver.py` 4ef75682df94664a36b240d25438eba19868f3da462b02ad60da1b2997d4fd70；`cl76_supplement_6_7\deploy\task_CL76_supplement_v1\shared_budget.py` 69d650f2bc327bb638a092f662dfe29052483f15addf8ccb8d01ba40d3d973b4；`d_parent.py` 1f6d777b9ee3aa4209fa339c72ee06cd87f7e4d3b70b94a34e184410fbe7dc03；其余入口相关代码按 CL95 `INPUT_INVENTORY.md`（67fac205d84bc860c4b27b33fc1f6f709049792482d870db8fdc45779d6c097c）所列完整路径与 SHA 绑定（含 `common_utils.py`、`cross_stage_ledger.py`）。
- 第 0001 批固定值（从已绑定文件取，不凭记忆）：产物根 `/mnt/disk1/thsxw/unitraj_av2_v1/data/h5/train-s02-batch-0001-autobot-full`；token 675f6a5dba724b13a7c382cb01884083；历史 close_receipt `…/runtime/task_CL75_h5_serial/train-s02-batch-0001/run-1793357096154027779/BATCH_RECEIPT.json` c8a2e2e08e4bf44a468ed1373bce69beb8943194e3dbad649d78ace16e6af8f1；历史 close_held 树值 25a1e50d071e7ad4f3c81e647ca3f5eca0f082b21ccb257f83a98dd5708ae6a0（证据层级：SHA 绑定历史回执中记录的树值，非当前实测、非已批准期望）；`checker_plan.json` 7e71010ca16f0c9d18a8b41f05df88f3c5256b9af2d95d223aaf486e1b7fff22 及其 `target_artifact.sha256` 0f6540fe243dd08166e2a895f85b325506fcae6a913d11bf77d2d1b64e262486（来自 writer 的历史计算，不是独立验收结论）。

## 2. 远端须实读的项（读取清单 `READ_LIST_CL96.md` 逐项列出路径、上限、四态）

1. 服务器时间、boot_id、`nvidia-smi` 查询（先于其他读取）。
2. 服务器既有配置的完整 SHA 与 `acceptance` 段（确认当前只有 0008）。
3. 历史 BATCH_RECEIPT（核 SHA = c8a2e2e0…）与 `checker_plan.json`（核 SHA = 7e71010c…）。
4. **当前树**：按驱动计算 `tree_state_sha256` 的同一口径（执行方在源码中定位函数与行号，写入说明）对产物根做只读计算，与 25a1e50d… 比较；口径无法在不 import 驱动的前提下忠实复现时，标「口径未复现」并停在报告中，不自行改定义。
5. **当前 0.h5 完整 SHA**：全文读取（约 10.79 GB，单文件上限按此文件实际大小加注明的余量预先写定），与 `target_artifact.sha256` 比较，不一致即在报告中标停止条件。读取遵守上述有界、读后复核与实际字节计费规则。
6. **进程引用**：按驱动检查「无进程引用产物目录」的同一口径（源码行号写明）做只读扫描；记录扫描范围与限制（只能看到本账号可见进程等）。
7. **账本**：只走 RPC `status`，取 token 675f6a5d… 的行与 `autobot_h5` 汇总；用绑定的 `shared_budget.evaluate` 口径在本地 runner 中只读计算两道闸（next = 0、future = 0，理由限于本次评估范围：残留验收不新增产品预占，本次验收任务无后续产品写入义务，C-2R 清单 0001 后无批次；不推出「没有其他已批准但未预占的写入」）。报告中区分磁盘闸的 inflight（ACTIVE / HELD 未写入量）与阶段闸的 reserved（这些记录的完整预占）；CLOSED_RESIDUAL 已计入 committed，不重复扣除或混称。
8. **验收控制目录现状**：驱动将为验收建立的控制目录路径（按源码确定）是否已存在（四态），不创建。
9. 服务器端绑定代码文件的 SHA（与 §1 驱动 / 预算代码比对）。

**不读**：H5 内容的解析（只做字节哈希）、`file_list.pkl` 反序列化、`provenance.jsonl` 全文、其他批次产物、其他用户的任何东西。

## 3. 本地 runner

- 启动行由本任务定义并写死在 runner 中（建议「批准 CL v0.96：G2 只读预检」），批准时须逐字一致；runner 绑定 stdin 完整 SHA，旧版工具不可替代。
- 两步：不带 `--confirmed` 只做本地扫描（退出码 5，不建 attempt 目录）；带 `--confirmed "<用户原话>"` 才发起一次 SSH。一次尝试，无重试。
- 本地在内存中核验候选配置（§1），结果写入本地证据，不上传。

## 4. 夹具

至少覆盖：链接拒绝（根、产物文件、配置）；0.h5 读取途中增长 / 截断 / 失败；树口径复现与已知样例一致（用合成目录，标为合成）；进程引用扫描的命中与不命中；RPC 失败；候选配置结构差异不止 `$.acceptance[1]` 时拒绝；stdin SHA 不符时 runner 拒绝。附变异检查。

## 5. 交付后停

`READ_LIST_CL96.md`、远端脚本与 runner、`DIFF_from_cl90_fix2.diff`、`FIXTURE_RESULTS.md`、`TOOL_NOTES.md`（源码口径对照与未复现项）、`DELIVERY_MANIFEST.sha256`、最终 stdin / runner SHA。不连接服务器，不登记 SSH 尝试，不部署，不调用验收。G2 执行须在工具交付并审阅后单独批准。
