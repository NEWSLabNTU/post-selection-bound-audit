# CL367 复审派发：训练暴露检验设计 v0.3 的独立复审

写于 2026-11-19 22:13 之后（UTC+08:00）。

- 派发方：审查方（Claude），负责派发与把关。
- 执行方：新开的 Codex 会话，负责独立复审。
- 被审的设计由审查方（Claude）起草，所以交给另一家族的模型来审。

**不用 workflow skill，不开子代理，不做多代理编排。** 一个会话从头做到尾。

路径记号：
- T5 = `D:\Codex\2026-10-23\task-5\`
- NL = `D:\Codex\NewsLab RTX5090\`

输出目录：`T5\cl367_review_exposure_test_design_v0_3\out\`。

## 0. 任务与背景

逐条复审训练暴露检验设计 v0.3，给出可以据以修订、冻结的意见。**只审，不改写设计，不起草 v0.4。**

背景：
- v0.3 写于 2026-11-17 凌晨，早于此后的一连串决定：第二轮策略族、21:52 对 dev 新实验的关闭、留出集终点的确定等。
- 用户 2026-11-19 15:46 的裁定：暴露检验要做；共同观测普查与安慰剂校准可以先做；设计先送独立复审，再冻结；重训等 WOMD 第三颗种子训完之后再开始。
- 暴露检验的 dev 部分是 nuPlan 留出集解封的前提（00:31 裁定第 3 条）。

这次复审要回答两件事：
1. v0.3 按它自己的写法，逻辑、事实与可行性是否成立；
2. v0.3 与它之后的全部裁定是否一致。哪些地方已经过时，哪些地方与后来的裁定冲突。

## 1. 边界（硬性）

1. **写入范围：** 只写输出目录，不改已有文件。
2. **不连服务器：** 不 SSH，不远程执行。只能在服务器上核实的事实（训练 H5 能否按录制过滤、训练耗时、显卡与磁盘情况），写"未核"，并列为执行前要做的只读检查。
3. **以下内容不读、不列：**
   - confirmation 与 sealed 的任何清单或数据：`NL\数据集\split_registration_v2\splits\confirmation_recordings.csv`、`sealed20_recordings.csv`，以及 `audit\` 下混有 confirmation 的文件；
   - 任何真值；
   - 任何逐窗结果文件，包括各任务 `results\`、`remote\` 下的文件。

   confirmation 的计数只引已列文件写明的数字。
4. **允许只读计数。** 为核对 v0.3 第 1 节、第 5.2 节、第 5.3 节的训练集与 dev 数字，可以读下面三个切分清单，并做只读计数，例如按车辆编号、日期、城市计数，或数 DB 分片：
   - `NL\数据集\split_registration_v2\splits\train_pool_v2_recordings.csv` `ce7d2a1fb5bc6c0a4f7a74d00ef5b7517b9f21d29268b4a678edc533c30f387b`
   - `NL\数据集\split_registration_v2\splits\development_v2_full_recordings.csv` `8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df`
   - `NL\数据集\split_registration_v2\splits\development_v2_matched_recordings.csv` `fcbe0c2d94d85558d448c0eee92b1fbfba409a09bef02d74159d5a2fbc313c3d`

   计数命令不写入任何文件。除此之外不写代码，不跑程序或测试；sha256 可以算。
5. **不替用户做设计决定。** 需要用户裁定的选择（例如 Q 用哪些量、与 21:52 关闭怎样相容、阈值怎样定）写成"待裁定"：写出可选做法、各自的后果、与哪条裁定或冻结规则相关。不写推荐。事实错误、逻辑错误与写法问题，可以直接给出改法。
6. **阈值类不由复审定。** 第 5.3 节的 10% 停止线、第 5.6 节判读线的定法这类阈值，只评它们的写法与依据是否成立。按用户的常设规则，阈值类的选择要另行问询 Codex 与 Fable。
7. **遇到以下情形停下回报：**
   - 列出的文件缺失，或重算的 SHA 不符；
   - 完成某项检查必须读第 3 条禁止的内容。

## 2. 输入（先逐个重算 SHA，不符即停）

### 2.1 被审的设计

- `T5\cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493`

### 2.2 与暴露检验有关的裁定（按时间排列）

- 00:16、00:21：`T5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md` `9aaf5a8fc34fb28dee02851b314649e9b58f23a848d5336ea73965a4fb4416cb`
- 00:26：`T5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0026_four_layers_and_backup.md` `5cab3cf3aebef0983cd6eb8a64cbb273f836d627b7cb43017dab4c0968a801be`
- 00:31：`T5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0031_backup_repo_and_three_items.md` `214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d`
- 00:36：`T5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0036_checkpoint_repo.md` `9ec613637333e66667f9a7eea390c7fc6534d35d0ff487c01ee3d20b422212f6`
- 09:40（第三层降为可选）：`T5\cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md` `0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff`
- 10:37、10:40（第二轮开始）：`T5\cl240_placebo_truth_and_round2\RULINGS_2026-11-17_1037_1040_round2_start.md` `3c50351bcd94a32392f76edf9bee76a12f9d48a84130b52dfb1b9c120d362533`
- 11-18 21:52（dev 上这条线关闭，留出集终点）：`T5\cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4`
- 11-19 15:46：`T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`。其中"nuPlan 待办"第 1 条是暴露检验，"第 26 轮第 3 问"是留出集。

### 2.3 冻结的登记与相关规则

- Stage 2 修订稿 v1.0 冻结版：`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - A3：dev 评估总体；
  - 丙部表：约第 399–432 行；
  - 丁部：第 434–440 行，含 dev 读取与 confirmation 禁读。
- 策略阶段登记 v1.0 冻结版：`T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`。含 v0.3 第 2 节引用的 P2、P3，以及 G_direct、P_del。
- 切分登记 v2 的报告：`NL\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md` `87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac`
- checkpoint 备份：`T5\cl237_checkpoint_backup\REPORT_CL237.md` `cbc98d511c543afb364e5802f98e953f4555a280f99d240eea415ef6488fdc44`。对应 v0.3 第 5.8 节。

### 2.4 此后确定的策略与留出集要求（用于判断 v0.3 是否过时）

- N6、S 的定义：
  - `T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`（N6 在第 52 行，S(F0) 在第 77 行）
  - `T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md` `16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`（记号见第 7 行）
- 第 26 轮：均在 `T5\cl335_external_view_round26\` 下：
  - 材料包 `PACKET_ROUND26.md` `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`
  - Codex 回答 `response_codex\RESPONSE_ROUND26.md` `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb`（第 11 行）
  - Fable 5.2 回答 `response_fable52\RESPONSE_ROUND26.md` `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0`（第 44–49、56 行）
- 正在起草的留出集第二轮登记 v0.2 的派发，其中 R14 与 O14 涉及暴露检验和 7b：`T5\cl365_draft_heldout_registration_v0_2\DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md` `88099186c9071d7d91811678457c23748390ad836500e91419439cf8f306ca71`。那份草稿还在写，不要等它，也不要去读它的输出目录。
- WOMD 上不做暴露检验，见补充说明 04 草稿 v0.10 第 11 节：`T5\cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`

### 2.5 索引与台账（供查找）

- 研究设计与规则索引：https://docs.google.com/document/d/1uQWkVkE57HdsivvotU6FUyIr_w2QH1W5Qsh8a_KVUHM/edit
- 假设与推理台账：https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit
- 本地快照（约 21:47）：
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\INDEX_SNAPSHOT_2026-11-19_2147.md` `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457`
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\LEDGER_SNAPSHOT_2026-11-19_2147.md` `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319`

两者只作查找线索，以原文件为准。

## 3. 必须逐项检查的内容

第 3.1–3.4 节是必查项。必查项之外发现的问题同样要报。

### 3.1 与后来裁定的一致性

逐条对照第 2.2 节的每份裁定，指出 v0.3 中受影响的行，并判定为"一致"、"已过时（须照裁定改写）"或"冲突（须用户裁定）"。至少覆盖：

1. v0.3 第 10 节第 1–3 项标"待确认"，00:31 记录第 3 条是否已经确认了它们。
2. 第三层在 09:40 降为可选之后，v0.3 第 3、6 节和第 5.5 节对第三层产出 U 的引用该怎么处理。
3. v0.3 用的策略收益 U 来自第一轮的策略（第 0、5.5、6、7 节；第 6 节点名 G_direct 与 P_del）。留出集现在的主终点是 N6 − C-med，关键次要终点是 S − N6（21:52 记录第 2 条；15:46 记录第 26 轮第 3 问）。暴露检验的各层应该报哪些量，列为待裁定。
4. 第二层要在重训模型上算 dev 的量，第三层要在 dev 上换折表重新拟合策略。这与 21:52 记录第 1 条（"这条线在 nuPlan 开发集上不再做新实验"）是什么关系？哪些部分在关闭范围内，哪些不在？关闭范围存在歧义的，列为待裁定，并写出各种读法的后果。
5. 第 26 轮两份回答对暴露部分的要求，与 v0.3 第 7 节是否一致。要求包括：7b 获批、四个暴露指标的分层与读法、诊断、解封后的普查与敏感性，以及"只作描述"。
6. 第 5.8 节与 CL237 报告、00:31 与 00:36 记录是否一致：备份位置、243 上的中间 checkpoint、GitHub 仓库。

### 3.2 事实核对

v0.3 的每个数字与事实都要标"已核（file:line，或计数命令与结果）"或"未核（原因）"，至少包括：
- 第 1 节的表格与各条推论；
- 第 5.2 节的范围、分块规则、预算出的 X / Y 与表中五列计数；
- 第 5.3 节去掉的 vehicle-day 及其个数、正式训练集样本数 705,832；
- 第 9 节的成本与时间。

### 3.3 设计与统计逻辑

1. **第 5.5 节的估计量。** 在 v0.3 自己写明的相加假设下，是否真能消去"模型整体差"与"块的难易"。阴性对照 c 与 δ 的比较能检验什么、检验不了什么。
2. **两块的规模。** X 块 16 天、Y 块 10 天，两块不对称。这对 e 的权重、区间和"相互抵消"的说法有什么影响。
3. **第 5.6 节的安慰剂。** 三颗正式种子的训练集相同、种子不同；M_X 与 M_Y 的种子相同、训练集不同。用前者的 |e| 校准后者的精度与判读线，是否合适？有哪些替代做法？替代做法列为待裁定，不推荐。
4. **第 5.7 节的三种判读与追加规则。** 是否完备、能否执行；"是否追加只看区间宽度"能否防止看结果定规则。
5. **第 4 节第一层普查。** 两档 (R, T) 的含义；"只读锚点帧的时间戳与位置"是否算 dev 真值读取，与现行 dev 读取与访问记录规则的关系（v0.3 第 10 节第 5 项）。
6. **第 7 节第四层。** 四个二值标签在 confirmation 上的可分性；各层城市与路线构成不同时，它能说明什么（观察性）。与第 8 节"能说什么"是否一致。
7. **第 5.4 节。** 两个重训模型的评估与正式种子"流程、代码、数值设置相同"，这一条要绑定到哪些冻结的代码与容差。

### 3.4 可行性与执行前的只读检查

列出重训执行前必须先做的只读检查，以及各自卡住的是哪一步。至少包括：
- 训练 H5 能否按录制过滤（v0.3 第 5.3 节自己标了未核）；
- 训练耗时；
- 显卡的占用与 WOMD 第三颗种子的关系（15:46 记录："重训等 WOMD 第三颗种子训完"）；
- 磁盘：大型数据集不复制到 `/home`；
- 检查 checkpoint 的保护规则能否执行。

这些不连服务器去查，只写清要查什么、为什么。

## 4. 交付物（都放在 `out\`）

1. `REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md`，含以下部分：
   1. **总评：** 一段话。要冻结，最少须做哪些改动、须用户裁定哪些事。
   2. **意见表：** 每条意见包括编号、等级（MUST / SHOULD / NOTE）、v0.3 行号、证据（file:line）、问题、后果，以及改法或"待裁定"。
   3. **一致性表：** 第 2.2 节每份裁定 → 受影响的 v0.3 行 → 一致 / 已过时 / 冲突。
   4. **事实核对表：** 见第 3.2 节。
   5. **待裁定清单：** 每项写出可选做法、各自的后果、相关裁定与冻结规则；不写推荐。阈值类单独标出。
   6. **执行前的只读检查清单：** 见第 3.4 节。
   7. **全部输入文件重算的 SHA。**
2. 交付时，在回复里用一个代码块给出复审文件的完整路径与 SHA，写在同一行。

交付前自查：
- 第 3.1–3.4 节每个必查项都有落点；
- 每条意见都有 file:line 证据；
- 没有替用户做设计决定；
- 没有读第 1 节第 3 条禁止的内容。
