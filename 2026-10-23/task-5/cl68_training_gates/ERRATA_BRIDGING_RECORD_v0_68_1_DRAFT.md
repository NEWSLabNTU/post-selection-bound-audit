# 两份勘误的衔接记录 v0.68.1（DRAFT_NOT_FROZEN，批准后另存文件并自计 SHA）

状态：**DRAFT_NOT_FROZEN**，由 CL v0.80 P2 生成，本身不具登记效力。
- 正文（§1）照录 `cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md`（v0.79.1，SHA `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6`）§8 的四段：第 55、57、59、61 行。
- 授权链（§2）与条件句二的核对（§3）由执行方从文件核出：
  - 逐条写路径、SHA、日期、状态原文；
  - 找不到的写"未找到"，不推断。

## 0. 绑定

| 项 | 路径 | SHA-256 | 核对 |
|---|---|---|---|
| 步长勘误原件 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md` | `542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f` | 已核（与指定值相同；内容不改） |
| "至少一个合格目标"勘误原件 | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\docs\ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md` | `59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066` | 已核（与指定值相同；内容不改） |
| 修订 v0.74（确切版本） | `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md`，首行"H5 执行合同修订 v0.74（修订版 12:00，按 §10 分阶段批准）" | `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005` | 已核 |
| 修订 v0.74 增补 13:05 | `…\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_ADDENDUM_1305.md`，首行"修订 v0.74 增补 13:05（事实更新，规则不变；APPROVED 文件 b1022060… 保持不动以维持配置绑定）" | `c9c6e58ef3e5ab482368d1c637d51484be4652232f29a4d4ab309d765b8432a1` | 已核 |
| 协议 V1.2 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` | 已核 |

修订 v0.74 中被引用的条款位置：§2.3 在 APPROVED 第 26 行；§2.6 在第 29 行；§8 起于第 78 行。

## 1. 正文（v0.79.1 §8 四段，原文照录）

> 本次登记保留两份勘误原件及其 SHA-256：`PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`（542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f）与 `ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`（59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066），内容不改。2026-10-23 的训练锚点存在性筛选及其统计（3,891 / 0.64%，Cap500 前）采用 Task A 当时的资格实现，是历史 A 口径，不是按 E_stored 的重算，也不是 A 与 E_stored 的差异数量。依据修订 v0.74（修订版 12:00，b1022060…；增补 c9c6e58e…）§2.3、§8.1，A 与冻结场景 E_stored 的 ego 输入参考点不同，A 目标数不再作为精确应有目标数。依据 §2.6，既有锚点名单及 Cap500 结果保持冻结，不回补、不重排；名单内应有目标按 E_stored 枚举，实际 H5 覆盖另行核验。上述勘误不豁免锚点内部的目标遗漏，也不改变 dev / confirmation 的评估总体。
>
> 条件句一：若某锚点的全部非 ego 轨迹在 A 与 E_stored 两套判定下均不合格，且该锚点的 ego 在两套判定间翻转，则该锚点的存在性条件判定会随之不同；非 ego 轨迹的判定若有差异，同样可能改变锚点是否入选。本记录不对这类锚点的数量或方向作任何陈述。
>
> 条件句二：Task A 各候选步长"从未封顶的 2 秒映射/资格缓存按该步长的 epoch 相位格点独立派生"（REPORT.md 第 40 行），与勘误 §2 的"从原始时间轴独立生成名义网格"，在以下条件成立时可据此证明等价（这些是充分的审计条件，不主张每一条都是必要条件）：候选步长为 2 的倍数且同相位；缓存逐名义点保留映射、资格与身份，并按名义时间筛选；筛选前未做任何会丢失候选信息的跨点去重；各候选筛选后再独立去重与 Cap500。"未封顶"不自动等于"未丢失去重前信息"，该等价性以执行方对缓存与代码的核对为准。
>
> 时间登记：步长勘误 §3 的实质要求（s* 与锚点 manifest SHA 在构建全量模型训练 H5 之前固定并绑定）由 `task_E\v0_7\DECISION_RECORD.md`（7237dede…，"已选择并固定 s*=2 秒；仅记录决定，不授权正式转换"）与随后的转换/H5 批准所绑定的 manifest（355221cd…）支持——具体批准文件、日期与 SHA 由执行方从文件核出后填入；勘误 §6 的形式要求（正式冻结先于任何真实 DB 语义读取或转换）在 2026-10-23 的 Task A DB 读取与 2026-10-24 至 10-27 的转换之前未满足，登记为程序性缺口；本次批准自批准之日起生效，不倒填，不因此重跑任何数据。

## 2. 授权链（执行方从文件核出；时间登记段的填入项）

缩写：`NL` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`，`T5` = `D:\Codex\2026-10-23\task-5`。

### 2.1 s* 决定记录

| 项 | 内容 |
|---|---|
| 路径 | `NL\task_E\v0_7\DECISION_RECORD.md` |
| SHA-256 | `7237dedebcae29d10a6c9a851b1cdb4a1608758ed3a68e91e1562b95db0b20b8`（已核，与 7237dede… 相符） |
| 日期 | **未找到**：文件正文无日期字样。同目录 `DECISION_RECORD.json`（`b73cc3de8953085efc8ff27841245f7271a900515a44ccb16a68bcc3e59ac025`）亦无日期字段。仅供参考：两文件的本机文件系统修改时间为 2026-10-23 22:44（本机时钟，不作登记日期） |
| 状态原文 | 第 3 行："状态：**已选择并固定 `s*=2 秒`；仅记录决定，不授权正式转换。**"；JSON `"status": "SELECTED_AND_RECORDED_NO_EXECUTION_AUTHORIZATION"`，`"formal_conversion_authorized": false`，`"training_authorized": false` |
| 绑定内容 | 第 7 行："69,149 个训练锚点，AutoBot 和 Wayformer 各 705,826 个目标"。名单 SHA 不在本文件内：**未找到**本文件对 `355221cd…` 的直接引用 |

### 2.2 10/24 转换批准（v0.27 计划）

| 项 | 内容 |
|---|---|
| 计划文件 | `NL\task_D_v0_27_production_contract\outputs_final\MACHINE_PLAN_V0_27.json`，SHA `29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47`（已核，与 29da9469… 相符）。同 SHA 的副本：`NL\task_D_v0_28_production_launch_batch2\bindings\MACHINE_PLAN_V0_27.json` |
| 计划对 manifest 的绑定 | 计划 `relocations` 中有键 `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3`，指向 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_D_continuation_v0_27/inputs/355221cd…/train_anchors_stride_02s_cap500.csv.gz`（已核） |
| 待批模板 | `NL\task_D_v0_27_production_contract\outputs_final\PRODUCTION_APPROVAL_PENDING.json`（v0.28 bindings 下同名副本 SHA `8b52bde6c9bd57c8335ea10521ce2f74146df1204a850d32bdfef6730b3a5fde`）；`"approved": false` |
| 执行批准文件 | `NL\task_D_v0_28_production_launch_batch2\bindings\PRODUCTION_APPROVAL.json`，SHA `09d2d5b4c2a66efcae85b49e186bf0309ef3f7e0969d8817625db194c7877ee2` |
| 执行批准状态原文 | 第 2 行 `"approved": true`；第 35 行 `"plan_sha256": "29da9469…"`；`"mode": "PRODUCTION"`，`"full_h5": false`，`"training": false`，`"wayformer": false`；批次 `train-s02-batch-0002` … `0020` |
| 日期 | 批准文件内**无日期字段（未找到）**。`NL\task_D_v0_28_production_launch_batch2\REPORT.md`（`98dd1319e8995f952edad95d46354d90c183e5d8b9d7af16448d489a9b1ecdfa`）第 108 行记证据快照时间 "`2026-10-24 16:59:34 +08`"；第 22 行记"`approved: false` → `true` is the only pending-template field change" |
| 范围说明（原文事实） | 该批准覆盖第 2–20 批的转换与 AutoBot 抽样门；`full_h5: false`，不含全量 H5 与训练 |

### 2.3 H5 合同批准（CL v0.61 / v0.62）

| 文件 | SHA-256 | 日期（原文） | 状态原文 |
|---|---|---|---|
| `T5\cl61_h5_contract\H5_EXECUTION_CONTRACT_v0_61_DRAFT.md` | `96ed5b5ca7bb15e3cfae1824e2aef52af825f9407a35c8b617f9436f37de486f` | 文内无日期（未找到） | 第 3 行："状态：草案。用户批准后改名为 `PROMPT_CL_v0_61.md` 交给执行方。批准前不执行任何一步。" |
| `T5\cl61_h5_contract\PROMPT_CL_v0_61.md` | `c5c97cf274fa481104a826432c465fd3c7d80468838d02cbbdaea5dec17ebb78` | 第 3 行"用户于 2026-10-27 18:36 …" | 第 3 行：四项待定事项"委托给审查方决定"；第 4 行："**本提示只授权阶段 0** … 本提示不授权任何生产写入" |
| `T5\cl61_h5_contract\PROMPT_CL_v0_62_stage1.md` | `15a36756a8980ffbea78fb9e11f81d9dcf62e3c8dde19ae4aa03c2bb1d202e0d` | 第 5 行"审查方于 2026-10-27 读完阶段 0 报告后放行阶段 1" | 第 5 行："**本提示授权的生产操作只有一项：第 6 批一次全量 H5 写入**"；第 28 行期望目标集合为"A 名单（`355221cd…`）中第 6 批 3,532 个锚点的全部登记目标" |
| `T5\cl61_h5_contract\stage0\STAGE0_REPORT.md` | `b0df6bc34e32a0cec0abbf4f4f9da3bf2a39b99bc19f22ef109f202baf41094d` | 第 21 行提及"用户 2026-10-27 消息" | 第 5 行："**结论：阶段 0 各项均已通过。**" |
| `T5\cl61_h5_contract\stage1\STAGE1_REPORT.md` | `be06ed070057dd5f2edf4bc2194ca0b6073f894190a5a539b06e3e875adf9739` | 文首无日期（未找到） | 第 3 行："**状态：HELD_CLOSED**" |
| `T5\cl61_h5_contract\stage1r2\STAGE1R2_REPORT.md` | `88cc319069d21fba2cd15229fb7d5c82ed0413138c89d1ac81405d34c25b1644` | 第 51 行"本机 UTC 2026-10-27 13:23"（只读预检时刻） | 第 3 行："**状态：COMMITTED（第 6 批 r2 已提交，token `c8f9bda2…`）。**" |

**未逐条核出**：第 7–20 批、dev、第 1–5 批的后续 H5 批准（CL v0.72、v0.75 等）不在本条要求范围内，本记录未核。

### 2.4 由上述文件可读出的时间顺序（只列原文日期，不作判断）

| 日期 | 事件 | 来源 |
|---|---|---|
| 2026-10-21 | 步长勘误草案（状态 `DRAFT_FOR_REVIEW`） | 勘误原件第 3–4 行 |
| 2026-10-23 | 名单随附勘误（标题日期） | 勘误原件第 1 行 |
| 日期未找到 | s* 决定记录 | §2.1 |
| 2026-10-24 16:59:34 +08 | v0.27 计划下的转换执行证据快照 | §2.2 |
| 2026-10-27 | CL v0.61 / v0.62 的 H5 合同放行 | §2.3 |

## 3. 条件句二的核对（Task A 缓存与代码；只登记，不下结论）

**核对对象**

| 文件 | SHA-256 | 来源核对 |
|---|---|---|
| `NL\task_A\REPORT.md` | `0f3269f6db53eebe356fbcfaee1f135f1cedea21ad8406b411370a3b184d2d76` | 第 40 行即条件句二所引原文（已核） |
| `NL\task_A\code\scan_training_candidates_v1_0_2.py`（全量运行入口） | `c81c59b071b5e3f91fdbecedc4c77eb58866f918b4cbd94e8c2dcf57cf822dca` | 与 Task A `SHA256SUMS.txt` 第 17 行相同 |
| `NL\task_A\code\scan_training_candidates_v1_0_1.py`（v1_0_2 以 `import … as base` 引入，第 22 行） | `3f8d6b7b7540e06dbf2b81ed3b012c0b5fddffc06b2aa1a05276aa892848db0f` | 与 `SHA256SUMS.txt` 第 16 行相同 |
| `NL\task_A\outputs\full_v1_0_2_final\stride_counts.json` | `889bf0e664fa94c1055474fdebca14782967a3dfff1d7fcebefe56219a41f01b` | — |

下表中 "v1_0_1" / "v1_0_2" 均指上表中的两份代码。

| 条件 | 核对结果 | 依据（行号） |
|---|---|---|
| 候选步长为 2 的倍数且同相位 | **成立** | v1_0_1 第 27 行 `STEPS_S = (2, 4, 6, 8, 10, 12, 16, 20)`；第 141–142 行名义点 `nominal = j * 2_000_000`（epoch 起算）；第 282–283 行各步长以 `nominal_grid_timestamp_us % stride_us == 0` 取点，同一 epoch 相位 |
| 缓存逐名义点保留映射、资格与身份 | **成立** | 缓存行字段：v1_0_2 第 25–30 行 `CACHE_FIELDS`，含 `grid_index_2s`、`nominal_grid_timestamp_us`、`actual_anchor_timestamp_us`、`actual_anchor_token`、`anchor_eligible`、`eligible_vehicle_track_ids_json`、`cache_key`、`model_timestamps_sha256`。逐窗口写行：v1_0_2 第 215–230 行。映射行逐名义点记录状态（含未覆盖者）：v1_0_1 第 147–151 行、第 190–193 行 |
| 按名义时间筛选 | **成立** | v1_0_1 第 282 行（mapping）、第 283 行（eligible），按 `nominal_grid_timestamp_us` 取模 |
| 筛选前是否存在跨点去重 | **存在** | v1_0_1 第 140 行 `seen_identity = set()`；第 156、160–161 行：同一 `(recording_id, actual)` 已被较早名义点占用者记 `DUPLICATE_IDENTITY`，不进入窗口与缓存；第 176 行加入集合。该去重在 2 秒层、步长筛选（第 282–283 行）之前执行 |
| 上述跨点去重是否会丢失候选信息 | **成立（未丢失）** | 名义点映射只接受 \|actual − nominal\| ≤ `HALF_US`（v1_0_1 第 29 行，25,000 µs；第 146 行），两相邻 2 秒名义点相距 2,000,000 µs，不可能映射到同一 actual。全量产出 `stride_counts.json` 中八个步长的 `mapping_status_counts` 均无 `DUPLICATE_IDENTITY` 项（2 s：`NO_ELIGIBLE_VEHICLE_TARGET` 3,891、`NO_OBSERVATION_WITHIN_HALF_INTERVAL` 116,410、`NO_SINGLE_SHARD_81_FRAME_COVERAGE` 21,251、`WINDOW_COVERED` 606,918） |
| 各候选筛选后再独立 Cap500 | **成立** | v1_0_1 第 284–296 行：每个步长按 vehicle_day 分组、各自排序后取 `cap_indices`（第 269–275 行） |
| 各候选筛选后再独立去重 | **不成立（字面）** | `emit_stride_outputs`（v1_0_1 第 278–330 行）中没有去重步骤；同一步长内 `(recording_id, actual)` 的唯一性继承自 2 秒层第 160 行的去重 |
| 缓存 / 名单是否覆盖 2 秒层以外的名义点 | 无法判断是否需要；事实如下 | 2 秒格点范围为 `[ceil(first/2 s), floor(last/2 s)]`（v1_0_1 第 137–138 行）。任一步长 s（2 的倍数）在 `[first, last]` 内的名义点都在该范围内 |

本节只登记核对结果与行号；条件句二所述等价性是否成立，由审查方据此判断。

## 4. 批准前不生效

本记录批准后另存文件并自计 SHA。批准自批准之日起生效，不倒填，不因此重跑任何数据（正文第四段）。
