# 两份勘误的衔接记录 v1（可签版草稿；DRAFT_NOT_FROZEN）

状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条第 1 道门"7a 数据计数与共同步长登记"中的步长部分。由 `cl68_training_gates\ERRATA_BRIDGING_RECORD_v0_68_1_DRAFT.md`（`2985a425f520bb313d972512c3a54238ed1ecee347c287ea786e6627f1faa914`）改写（提示 P3 第 47 行）；原稿不动。批准后另存文件并自计 SHA。

**本稿无法落实的两处（如实报告阻点，不现场放宽；附言第 5 行）**
1. 提示要求把"等价性结论与适用条件（用户 10/28 19:00 对 #9 的裁定原文）"写入正文。该裁定原文（研究日志 §47.14）**本机未找到**。因此 §1 的结论栏留空，标「待核」，不代填。适用条件与附件的核对结果照登，并保证正文与附件一致（见 §1 末段）。
2. 时间登记按"#10 裁定"写。该裁定的原文同样**本机未找到**。§2 依提示第 47 行列出的四个要素落实，四项都是保守写法：批准日留空、s* 文件无日期如实保留、10/23 作带来源的历史记载、不宣称已独立证明。这些要素只有提示的转述，原文待核。

## 0. 绑定（2026-10-30 本机重新实算，均与指定值相同）

| 项 | 路径 | SHA-256 |
|---|---|---|
| 步长勘误原件 | `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md` | `542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f` |
| "至少一个合格目标"勘误原件 | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_A\docs\ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md` | `59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066` |
| 修订 v0.74（修订版 12:00） | `D:\Codex\2026-10-23\task-5\cl74_contract_revision\H5_CONTRACT_REVISION_v0_74_APPROVED.md` | `b1022060a1adb66e87be511e8bb704ac4bda384154d34aaae02ff974ccd0f005` |
| 修订 v0.74 增补 13:05 | 同目录 `H5_CONTRACT_REVISION_v0_74_ADDENDUM_1305.md` | `c9c6e58ef3e5ab482368d1c637d51484be4652232f29a4d4ab309d765b8432a1` |
| 协议 V1.2 | `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` |
| 正文来源 | `D:\Codex\2026-10-23\task-5\cl77_training_approval\INTERFACE_ALIGNMENT_v0_79_1_DRAFT.md` §8 第 55、57、59、61 行 | `cdf34063614d79f62e654c4b28653f359d788965533f722a9a4e9b6bbfde44a6` |

## 1. 正文（v0.79.1 §8 四段原文照录；只在第三段后加一段核对结果的引述）

> 本次登记保留两份勘误原件及其 SHA-256：`PROTOCOL_ERRATUM_STRIDE_V1_DRAFT.md`（542c21104acf0031dbb124c33965c7e56f82d073dcbbf90bc3ae324f823fb08f）与 `ERRATUM_2026-10-23_AT_LEAST_ONE_TARGET.md`（59779de2c9a1265bbea146c69d4e0be96874b85f748b9572bbf7d54b4da54066），内容不改。2026-10-23 的训练锚点存在性筛选及其统计（3,891 / 0.64%，Cap500 前）采用 Task A 当时的资格实现，是历史 A 口径，不是按 E_stored 的重算，也不是 A 与 E_stored 的差异数量。依据修订 v0.74（修订版 12:00，b1022060…；增补 c9c6e58e…）§2.3、§8.1，A 与冻结场景 E_stored 的 ego 输入参考点不同，A 目标数不再作为精确应有目标数。依据 §2.6，既有锚点名单及 Cap500 结果保持冻结，不回补、不重排；名单内应有目标按 E_stored 枚举，实际 H5 覆盖另行核验。上述勘误不豁免锚点内部的目标遗漏，也不改变 dev / confirmation 的评估总体。
>
> 条件句一：若某锚点的全部非 ego 轨迹在 A 与 E_stored 两套判定下均不合格，且该锚点的 ego 在两套判定间翻转，则该锚点的存在性条件判定会随之不同；非 ego 轨迹的判定若有差异，同样可能改变锚点是否入选。本记录不对这类锚点的数量或方向作任何陈述。
>
> 条件句二：Task A 各候选步长"从未封顶的 2 秒映射/资格缓存按该步长的 epoch 相位格点独立派生"（REPORT.md 第 40 行），与勘误 §2 的"从原始时间轴独立生成名义网格"，在以下条件成立时可据此证明等价（这些是充分的审计条件，不主张每一条都是必要条件）：候选步长为 2 的倍数且同相位；缓存逐名义点保留映射、资格与身份，并按名义时间筛选；筛选前未做任何会丢失候选信息的跨点去重；各候选筛选后再独立去重与 Cap500。"未封顶"不自动等于"未丢失去重前信息"，该等价性以执行方对缓存与代码的核对为准。
>
> 时间登记：步长勘误 §3 的实质要求（s* 与锚点 manifest SHA 在构建全量模型训练 H5 之前固定并绑定）由 `task_E\v0_7\DECISION_RECORD.md`（7237dede…，"已选择并固定 s*=2 秒；仅记录决定，不授权正式转换"）与随后的转换/H5 批准所绑定的 manifest（355221cd…）支持——具体批准文件、日期与 SHA 由执行方从文件核出后填入；勘误 §6 的形式要求（正式冻结先于任何真实 DB 语义读取或转换）在 2026-10-23 的 Task A DB 读取与 2026-10-24 至 10-27 的转换之前未满足，登记为程序性缺口；本次批准自批准之日起生效，不倒填，不因此重跑任何数据。

**条件句二与附件核对结果的对应**（核对细节见 §4。正文不主张等价已成立，与附件一致）

| 条件句二所列条件 | 附件 §4 结果 |
|---|---|
| 候选步长为 2 的倍数且同相位 | 成立 |
| 缓存逐名义点保留映射、资格与身份，并按名义时间筛选 | 成立 |
| 筛选前未做任何会丢失候选信息的跨点去重 | 存在跨点去重，但未丢失候选信息 |
| 各候选筛选后再独立去重 | **字面不成立**：没有单独的去重步骤，唯一性继承自 2 秒层 |
| 各候选筛选后再独立 Cap500 | 成立 |

**等价性结论**：____（待核）。由用户 2026-10-28 19:00 对 CL80 待裁定 #9 的裁定原文填入；原文本机未找到，本稿不代填。

## 2. 时间登记（按提示第 47 行所列 #10 要素；#10 裁定原文本机未找到，待核）

| 要素 | 登记 | 来源 |
|---|---|---|
| 本次批准日 | **留空**，待用户签署当日填写（"本次批准自批准之日起生效，不倒填"） | 正文第四段 |
| s* 决定记录的日期 | 文内无日期，如实保留。`DECISION_RECORD.md` 第 3 行状态原文"已选择并固定 `s*=2 秒`；仅记录决定，不授权正式转换。"；同目录 `DECISION_RECORD.json`（`b73cc3de8953085efc8ff27841245f7271a900515a44ccb16a68bcc3e59ac025`）亦无日期字段。本机文件修改时间不作登记日期 | `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_E\v0_7\DECISION_RECORD.md`（`7237dedebcae29d10a6c9a851b1cdb4a1608758ed3a68e91e1562b95db0b20b8`）第 3、7 行 |
| "10/23" | 作为带来源的历史记载登记，原文："依据研究日志第四十一节已核记录，564/564训练recording普查完成，s*=2秒于10/23定案"。该文件是追加台账，所引研究日志第四十一节本机未读到原件，本记录不把它当作独立证明 | `D:\Codex\NewsLab RTX5090\数据集\h5_prep_2026-10-26_v0_1\H5_start_checklist_and_reviews_20261026_v0_1\h5_prep_20261026_v0_1\sources\dataset_update_20261025.txt`（`49e79f4a0d87168b237740b2b488af0e3dbd59e2e8231dc5af08b0881cd22898`）第 4 行 |
| 历史时间要求 | 不宣称历史时间要求已全部独立证明。勘误 §6 的形式要求未满足，按正文第四段登记为程序性缺口 | 正文第四段 |

## 3. 授权链（沿用 CL80 核出的路径与 SHA；2026-10-30 本机重新实算，全部一致）

缩写：`NL` = `D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23`，`T5` = `D:\Codex\2026-10-23\task-5`。

| 环节 | 文件 | SHA-256 | 日期（原文） | 状态原文 |
|---|---|---|---|---|
| s* 决定 | `NL\task_E\v0_7\DECISION_RECORD.md` | `7237dedebcae29d10a6c9a851b1cdb4a1608758ed3a68e91e1562b95db0b20b8` | 文内无日期（未找到） | 第 3 行"已选择并固定 `s*=2 秒`；仅记录决定，不授权正式转换。"；第 7 行"69,149 个训练锚点，AutoBot 和 Wayformer 各 705,826 个目标"；文内未引用名单 SHA `355221cd…`（未找到） |
| 转换计划 v0.27 | `NL\task_D_v0_27_production_contract\outputs_final\MACHINE_PLAN_V0_27.json`（`NL\task_D_v0_28_production_launch_batch2\bindings\` 下同 SHA 副本） | `29da9469d2c5a2eeb44a07ae7df4442cb6b20f6d25a7bb65455f6f736a5f2c47` | — | 计划 `relocations` 中有键 `355221cd…`（v0.68.1 衔接记录第 50 行） |
| 待批模板 | `NL\task_D_v0_28_production_launch_batch2\bindings\PRODUCTION_APPROVAL_PENDING.json` | `8b52bde6c9bd57c8335ea10521ce2f74146df1204a850d32bdfef6730b3a5fde` | — | `"approved": false` |
| 执行批准 v0.28 | `NL\task_D_v0_28_production_launch_batch2\bindings\PRODUCTION_APPROVAL.json` | `09d2d5b4c2a66efcae85b49e186bf0309ef3f7e0969d8817625db194c7877ee2` | 文内无日期（未找到）；`NL\task_D_v0_28_production_launch_batch2\REPORT.md`（`98dd1319e8995f952edad95d46354d90c183e5d8b9d7af16448d489a9b1ecdfa`）第 108 行记证据快照 `2026-10-24 16:59:34 +08` | `"approved": true`；`full_h5: false`；`training: false`（v0.68.1 衔接记录第 53 行） |
| A 名单 | `NL\task_A\outputs\full_v1_0_2_final\train_anchors_stride_02s_cap500.csv.gz` | `355221cd865cfa03fc1959d44a4547501b1d8643c67dc0c5a2a7b20bedcc8fb3` | — | — |
| H5 合同草案 | `T5\cl61_h5_contract\H5_EXECUTION_CONTRACT_v0_61_DRAFT.md` | `96ed5b5ca7bb15e3cfae1824e2aef52af825f9407a35c8b617f9436f37de486f` | 文内无日期（未找到） | 第 3 行"状态：草案。用户批准后改名为 `PROMPT_CL_v0_61.md` 交给执行方。批准前不执行任何一步。" |
| H5 合同 v0.61 | `T5\cl61_h5_contract\PROMPT_CL_v0_61.md` | `c5c97cf274fa481104a826432c465fd3c7d80468838d02cbbdaea5dec17ebb78` | 第 3 行"用户于 2026-10-27 18:36 …" | 第 4 行"本提示只授权阶段 0 … 本提示不授权任何生产写入"（v0.68.1 衔接记录第 62 行） |
| H5 合同 v0.62 | `T5\cl61_h5_contract\PROMPT_CL_v0_62_stage1.md` | `15a36756a8980ffbea78fb9e11f81d9dcf62e3c8dde19ae4aa03c2bb1d202e0d` | 第 5 行"审查方于 2026-10-27 读完阶段 0 报告后放行阶段 1" | "本提示授权的生产操作只有一项：第 6 批一次全量 H5 写入" |
| 阶段 0 报告 | `T5\cl61_h5_contract\stage0\STAGE0_REPORT.md` | `b0df6bc34e32a0cec0abbf4f4f9da3bf2a39b99bc19f22ef109f202baf41094d` | 第 21 行提及"用户 2026-10-27 消息" | "结论：阶段 0 各项均已通过。" |
| 阶段 1 报告 | `T5\cl61_h5_contract\stage1\STAGE1_REPORT.md` | `be06ed070057dd5f2edf4bc2194ca0b6073f894190a5a539b06e3e875adf9739` | 文首无日期（未找到） | 第 3 行"状态：HELD_CLOSED" |
| 阶段 1r2 报告 | `T5\cl61_h5_contract\stage1r2\STAGE1R2_REPORT.md` | `88cc319069d21fba2cd15229fb7d5c82ed0413138c89d1ac81405d34c25b1644` | 第 51 行"本机 UTC 2026-10-27 13:23"（只读预检时刻） | 第 3 行"状态：COMMITTED（第 6 批 r2 已提交，token `c8f9bda2…`）。" |

第 7–20 批、dev、第 1–5 批的后续 H5 批准（CL v0.72、v0.75 等）不在本条范围，本记录未核（同 v0.68.1 第 68 行）。

## 4. 附件：条件句二的核对（沿用 CL80 的核对，只登记，不下结论）

核对对象（2026-10-30 重新实算，均一致）：
- `NL\task_A\REPORT.md`（`0f3269f6db53eebe356fbcfaee1f135f1cedea21ad8406b411370a3b184d2d76`）
- `NL\task_A\code\scan_training_candidates_v1_0_2.py`（`c81c59b071b5e3f91fdbecedc4c77eb58866f918b4cbd94e8c2dcf57cf822dca`）
- `NL\task_A\code\scan_training_candidates_v1_0_1.py`（`3f8d6b7b7540e06dbf2b81ed3b012c0b5fddffc06b2aa1a05276aa892848db0f`）
- `NL\task_A\outputs\full_v1_0_2_final\stride_counts.json`（`889bf0e664fa94c1055474fdebca14782967a3dfff1d7fcebefe56219a41f01b`）

| 条件 | 结果 | 依据（行号，抄自 v0.68.1 衔接记录第 95–102 行） |
|---|---|---|
| 候选步长为 2 的倍数且同相位 | 成立 | v1_0_1 第 27 行 `STEPS_S = (2, 4, 6, 8, 10, 12, 16, 20)`；第 141–142 行 `nominal = j * 2_000_000`；第 282–283 行按 `nominal_grid_timestamp_us % stride_us == 0` 取点 |
| 缓存逐名义点保留映射、资格与身份 | 成立 | v1_0_2 第 25–30 行 `CACHE_FIELDS`；第 215–230 行逐窗口写行；v1_0_1 第 147–151、190–193 行 |
| 按名义时间筛选 | 成立 | v1_0_1 第 282–283 行 |
| 筛选前是否存在跨点去重 | 存在 | v1_0_1 第 140 行 `seen_identity = set()`；第 156、160–161 行记 `DUPLICATE_IDENTITY`；第 176 行加入集合 |
| 该去重是否丢失候选信息 | 未丢失 | 映射只接受 \|actual − nominal\| ≤ `HALF_US`（第 29 行，25,000 µs；第 146 行）；`stride_counts.json` 八个步长的 `mapping_status_counts` 均无 `DUPLICATE_IDENTITY` |
| 各候选筛选后独立 Cap500 | 成立 | v1_0_1 第 284–296、269–275 行 |
| 各候选筛选后独立去重 | 不成立（字面） | `emit_stride_outputs`（第 278–330 行）无去重步骤；唯一性继承自 2 秒层第 160 行 |

## 5. 批准项（全部待用户勾选）

- [ ] 正文四段与 §1 对照表登记
- [ ] 等价性结论：按用户 #9 裁定原文填入（待核）
- [ ] 时间登记 §2 四要素（#10 裁定原文待核）
- [ ] 授权链 §3 与附件 §4

批准日期：________（待用户签署当日填写；不倒填）

## 6. 相对 v0.68.1 稿的改动

| 位置 | v0.68.1 | v1 | 依据 |
|---|---|---|---|
| 首部 | DRAFT_NOT_FROZEN，生成说明 | 加"可签版只供审阅"与两处无法落实的阻点 | 附言第 5、14 行 |
| §1 | 四段原文 | 四段原文不改；加条件—核对对照表；加等价性结论栏（待核） | 提示第 47 行 |
| 时间登记 | 正文第四段 + §2.4 原文日期表 | 加 §2：批准日留空、s* 无日期如实保留、dataset_update 的 10/23 作带来源历史记载、不宣称已独立证明 | 提示第 47 行（#10 要素） |
| 授权链 | CL80 核出 | 沿用，全部 SHA 重新实算一致；补 A 名单与待批模板两行 | 提示第 47 行 |
| 附件 | §3 核对表 | 原样沿用为 §4 | — |
