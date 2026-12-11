# CL373 起草派发：第 29–31 轮问询材料包

写于 2026-11-19 23:29 之后（UTC+08:00）。

分工：
- 派发方：审查方（Claude），负责派发与把关。
- 执行方：新开的 Codex 会话，负责起草。
- 流程：起草 → 另一个新开 Codex 会话独立预审 → 审查方把关 → 发给新开的 Codex 会话与 Fable 5.2 作答。

**不用 workflow skill，不开子代理，不做多代理编排。** 一个会话从头做到尾。

路径记号：
- T5 = `D:\Codex\2026-10-23\task-5\`
- NL = `D:\Codex\NewsLab RTX5090\`

输出目录：`T5\cl373_draft_packets_rounds_29_31\out\`。

## 0. 任务

用户要对三份文件里的待定事项做裁定，裁定前先问询两个独立的回答方。本任务起草三份中立的英文材料包，每份自成一体：回答方看不到任何本地文件，只看材料包。

| 材料包 | 主题 | 题目 |
|---|---|---|
| 第 29 轮 | nuPlan 留出集第二轮登记 | O1、O3–O21，共 20 题 |
| 第 30 轮 | nuPlan 训练暴露检验设计 | D1–D8、T1–T4，共 12 题 |
| 第 31 轮 | WOMD 补充说明 04 | P3.1、P3.3、P4、P5、P6、P9，共 6 题 |

WOMD 的 P1、P2、P3.2、P7、P8 不问询，不进材料包。它们是用户对自己裁定的解读、对核对方文字的采用，或记录上的事。

## 1. 边界（硬性）

1. **写入范围：** 只写输出目录，不改任何已有文件。
2. **不连服务器：** 不 SSH，不远程执行。
3. **以下内容不读、不列：**
   - nuPlan 留出集（confirmation）与 sealed 的清单条目、数据与结果；
   - `NL\数据集\split_registration_v2\splits\` 下的任何清单（需要的计数都在已列文件里）；
   - WOMD 评估真值；
   - 任何逐窗结果文件与日志里的逐窗值，包括各任务 `results\`、`remote\`、`wave1\` 下的文件；
   - **审查方的看法：** `T5\cl372_reviewer_views_pending_items\` 整个目录；
   - **在线的索引与台账：** 只用第 2.6 节的 21:47 本地快照。在线版里有审查方 23:25 写下的初始判断，读了会锚定材料包。
4. **不写代码，不跑程序。** 只允许计算 sha256、比较文本（diff）、打印行。
5. **中立：**
   - 不写推荐，不暗示倾向。
   - 不写某个做法由谁提出：不写"Codex 建议""Fable 建议""审查方建议"，改用 Option A、B、C。
   - 不写用户的倾向。
   - 措辞对各做法对称：后果写清代价与收益，篇幅相近。
   - 往轮回答的原文不引用；需要的事实改写为中性陈述，并在来源清单里注明出处。
6. **只陈述已核的事实。** 每条事实都回原文核，在来源清单里给 file:line 与原文摘句。核不到的写进"未知事实"一节，不写成事实。
7. **遇到以下情形停下回报：**
   - 列出的文件缺失，或重算的 SHA 不符；
   - 两条裁定在同一题上互相冲突；
   - 某题必须读第 3 条禁止的内容才能写。

## 2. 输入（先逐个重算 SHA，不符即停）

### 2.1 待定事项的来源（题目以这三份为准）

- `T5\cl365_draft_heldout_registration_v0_2\out\OPEN_ITEMS_HELDOUT_ROUND2_v0_3.md` `4ee5e4e52098e5bda6a88359edd35ba1c56355d64e409f1efd30da5450762496`
- `T5\cl367_review_exposure_test_design_v0_3\out\REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md` `8d4c31ee4a56d440ae56f42ea8fdda2bd941a2d58fe3f1d8fb3692a24f70bbf9`（第 5 节 D1–D8、T1–T4；第 2 节的意见与估计量核算）
- `T5\cl366_draft_womd_addendum04_v0_11\out\PENDING_ITEMS_v0_11.md` `5399d672cac576c5af46ab152b7f8aa3df9fc2c65ff4fa0ef542f4adc4caf458`

### 2.2 被登记的草稿与把关记录

- `T5\cl365_draft_heldout_registration_v0_2\out\HELDOUT_ROUND2_REGISTRATION_v0_3_DRAFT.md` `142013f3510e29b976893e76c874c63b1b7c810fa6a9382d3d7d02bb02699f12`
- `T5\cl365_draft_heldout_registration_v0_2\out\BINDINGS_HELDOUT_ROUND2_v0_3.md` `fe0ce669173a9b849231f536e5711685f6ba49567b845ae2b710660888cc007e`
- `T5\cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493`
- `T5\cl366_draft_womd_addendum04_v0_11\out\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md` `233a4916f90f810a9a781f981acd09dc346d2c2ecf282b3ef84cfa539e02c774`
- `T5\cl370_gate_cl365_v0_3\GATE_RECORD_CL365_DRAFT_v0_3.md` `bc445dc35782c3f16dada260f44e4b5c43f68167d2ae1717de911263371a61c9`
- `T5\cl369_gate_cl367_review\GATE_RECORD_CL367_REVIEW.md` `40f2f6c9451105b99f95fe601e1fc7aed9f204f115194ea008bd13b7892fa87f`
- `T5\cl371_gate_cl366_womd_v0_11\GATE_RECORD_CL366_WOMD_ADDENDUM04_v0_11.md` `9e41e5d6989e6f9d42f0c113de0edf5ffd9ed8442dc78216ce32a9aa9022e5f6`

### 2.3 用户裁定的记录

nuPlan 留出集与第 27 轮：
- `T5\cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4`
- `T5\cl265_womd_addendum04\RULINGS_2026-11-18_2250_three_confirmations.md` `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9`
- `T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`
- `T5\cl363_rulings_round27\RULINGS_2026-11-19_2115_round27.md` `7546d378aba821f25c72028255e966d3536e0e68376802cb7648a10299eea5ec`
- 均在 `T5\cl364_rulings_round27_matching_unit\` 下：
  - `RULINGS_2026-11-19_2126_matching_unit.md` `5ef13900fe31b9885b4974bf925c0fe8d3d00f0b05b4ec98a87779dfba9d3257`
  - `ERRATUM_01_rulings_2115_2126_reviewer_additions.md` `a7f491c5e910b4b0b7c79c35650168dbd2c21cce7d01bd3147ed8a94ca81be97`
  - `RULINGS_2026-11-19_2139_erratum01_items_adopted.md` `bb3ce7673283cc42e7afd8a6abbe835c48f9a19338376ce1fd589632dffcdf85`
  - `ERRATUM_02_more_reviewer_additions.md` `40c9153830fcae468907e87906efecc7caba33af6f7a590af171116365267464`
  - `RULINGS_2026-11-19_2143_erratum02_items_adopted.md` `04a1edcb9269cfb80d0e834e059089f06de96d7d93628f0183fd4ee376796c91`
  - `ERRATUM_03_heldout_one_recording_per_day.md` `3f9d143e7a83235aa09a410ec2cd9d4daf3f0dd35a1a61f92812d7426e21d5d8`
  - `RULINGS_2026-11-19_2246_erratum03_confirmed.md` `e318789315f576e34185998815819887110177ef59782a0f4f1a39cc2a39f86d`

暴露检验：
- 均在 `T5\cl236_followup_registration_drafts\` 下：
  - `RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md` `9aaf5a8fc34fb28dee02851b314649e9b58f23a848d5336ea73965a4fb4416cb`
  - `RULINGS_2026-11-17_0026_four_layers_and_backup.md` `5cab3cf3aebef0983cd6eb8a64cbb273f836d627b7cb43017dab4c0968a801be`
  - `RULINGS_2026-11-17_0031_backup_repo_and_three_items.md` `214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d`
  - `RULINGS_2026-11-17_0036_checkpoint_repo.md` `9ec613637333e66667f9a7eea390c7fc6534d35d0ff487c01ee3d20b422212f6`
- `T5\cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md` `0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff`
- `T5\cl240_placebo_truth_and_round2\RULINGS_2026-11-17_1037_1040_round2_start.md` `3c50351bcd94a32392f76edf9bee76a12f9d48a84130b52dfb1b9c120d362533`

WOMD：
- `T5\cl320_rulings_round24\RULINGS_2026-11-19_1222_items9_10_level_and_P13_P14.md` `57310db7877abaf5fdb598f4b1b936ac9353242946fa346e45cea06898bb8468`
- `T5\cl323_verify_audit_musts\RULINGS_2026-11-19_1304_reasks_and_must_verification.md` `09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0`
- 均在 `T5\cl336_rulings_rounds25_26\` 下：
  - `RULINGS_2026-11-19_1553_option_C_and_round27.md` `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`
  - `RULINGS_2026-11-19_1644_branch2_diagnostic_literal.md` `d578998f5f364eb870d1481dad116bd06803341dd14eae51391651e26133daac`
  - `RULINGS_2026-11-19_1658_addendum03_freeze.md` `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc`

### 2.4 冻结文本

- `T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
- 均在 `T5\cl156_policy_stage_registration\` 下：
  - `POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`
  - `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md` `6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef`
  - `POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md` `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc`
- `NL\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md` `87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac`
- `T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- `T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504`
- `T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`

### 2.5 规格、报告与代码

- `T5\cl234_prereg_drafts_before_cl231_results\POLICY_ADDENDUM_05_DRAFT_v0_1.md` `5a819ce91b11107e15048525559ae12adc1e4b32e6012eb3c99346580017a540`
- CL290：
  - `T5\cl290_own_swap_override\DESIGN_CL290_v0_1.md` `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`
  - `T5\cl290_own_swap_override\SUPPLEMENT_01_CL290_PART1.md` `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`
  - `T5\cl290_own_swap_override\part1\CODE_FREEZE_CL290_PART1.md` `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3`
  - `T5\cl290_own_swap_override\part1\REPORT_CL290_PART1.md` `16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`
- CL259：
  - `T5\cl259_direction_prior_selection_controls\SPEC_CL259_v1_2.md` `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`
  - `T5\cl259_direction_prior_selection_controls\code\cl259_run.py` `f3b87a557afe080549f728d010978fec9ac8da18dcf4baa017b46599265a2291`
- CL254：
  - `T5\cl254_training_split_bias\SPEC_CL254_v1_1.md` `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`
  - `T5\cl254_training_split_bias\REPORT_CL254.md` `b0e80f726d0e209629aeb7a31ce1ad296714a2082088a37d76d08a8f9621651d`
- CL298：
  - `T5\cl298_womd_one_forward_port\SPEC_CL298_v0_2.md` `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487`
  - `T5\cl298_womd_one_forward_port\REPORT_CL298.md` `8371a071a31dc48d6e95e2ec8e7a0d7753a69eeeac871bb89c2830ded4194739`
  - `T5\cl298_womd_one_forward_port\exec\code\cl298_core.py` `a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6`
- WOMD 噪声对照的承接与执行：
  - `T5\cl337_noise_addendum03\WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md` `d481a2e1c5be74fe0534f2415c18d18fd18f14197830647f527a2993004b2057`
  - `T5\cl337_noise_addendum03\SPEC_CL286_AMENDMENT_01_v1_0.md` `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85`
  - `T5\cl168_cross_seed_s2_s3\cl168_cross.py` `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902`
  - `T5\cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`
  - `T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1.md` `4e2547800305274843fef7cf4d92b3a5c4c4bd4c2122493b254074d3d8e28fd9`

暴露检验复审第 7 节另列的报告（CL107、CL135、CL149、CL151、CL165、CL173、CL175、CL181、CL231、CL233、CL237、CL131B），用复审第 7 节给的 SHA，用到哪份核哪份。

### 2.6 往轮问询（只取事实与格式，不引回答原文，见第 1 节第 5 条）

- 第 25 轮，均在 `T5\cl334_external_view_round25\` 下：
  - `PACKET_ROUND25.md` `9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad`
  - `response_codex\RESPONSE_ROUND25.md` `ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992`
  - `response_fable52\RESPONSE_ROUND25.md` `6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555`
- 第 26 轮，均在 `T5\cl335_external_view_round26\` 下：
  - `PACKET_ROUND26.md` `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`
  - `response_codex\RESPONSE_ROUND26.md` `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb`
  - `response_fable52\RESPONSE_ROUND26.md` `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0`
- 第 27 轮，均在 `T5\cl362_external_view_round27\` 下：
  - `PACKET_ROUND27.md` `9022640097e2ebb1e580eef1ca77b32843aab6a50507ac3f1159be9d372c31e1`
  - `response_codex\RESPONSE_ROUND27.md` `f6dfa05b0152bd584f35b5263a1f78acb86ee1dd4ce83aedd458a9b5cef85372`
  - `response_fable52\RESPONSE_ROUND27.md` `7ae5ba48de47cb9fb645d2e52bff873d8f42422f1d45ec0dd0d0d4473ce0e48c`
- 索引与台账的本地快照（只作查找线索，以原文件为准）：
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\INDEX_SNAPSHOT_2026-11-19_2147.md` `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457`
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\LEDGER_SNAPSHOT_2026-11-19_2147.md` `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319`
  - 台账快照第 35 行"第 26 轮四问照现稿"有误：15:46 记录只写第 1、2 问照现稿（第 21–31 行）。以记录为准。

## 3. 每份材料包的结构

1. **背景（共用一节）。** 研究问题、两个数据集、冻结的四参数族与关闭的正式推断、终点层级、"只读一次"、读真值前必须冻结。写到回答方能独立理解各题为止，不写结果数字之外的评价。
2. **已定、不重开的事项。** 逐条写，附裁定时间。例如：
   - 主终点 N6 − C-med、关键次要 S − N6、描述量 S − C-med；
   - 两条名义 98.75% 带与宽带的四种情形；
   - 21:52 关闭 nuPlan dev 上选择与一次前向修正的新实验；
   - 第 27 轮的追加（P_diff、W-N6、W-S、A-S、B1–B3）一律标为"看过 dev 收益之后设计的次要描述"；
   - 15:46 已准许普查与安慰剂先做；
   - 补充说明 03 冻结版的英文句。
3. **每一题。** 依次写：
   - (a) 要定的是什么；
   - (b) 相关的冻结原文与裁定原文，逐字引用，并在来源清单里注明 file:line；
   - (c) 已核的事实；
   - (d) 可选做法与各自的后果，至少覆盖 2.1 节来源文件已列的全部做法。起草方另想到的做法可以加，标"added by drafter"；
   - (e) 与其他题的关联，例如 O18 与 D1、O14 与 D8、O12 与 O20 的呈现一致性；
   - (f) 对回答方的要求：选哪个、理由、什么事实会改变选择、缺什么事实。
4. **阈值类的题（T1–T4，以及其他题里的数值门槛）。** 要求回答方给出具体数值、等号的归属、触界与无法计算时的处理，并说明依据。
5. **回答格式。** 每题一节，先给选择，再给理由；全文最后一节列出"缺失的事实"。回答用英文。
6. **长度。** 每题不超过约 900 个英文词，每份材料包不超过约 15,000 个英文词。为长度删的内容，记进起草说明。

## 4. 必须写进去的已核事实（逐条回原文再核一遍）

以下事实在往轮材料包里漏过或写错过（台账型态 ⑧），这次必须写对：

1. 留出集每个车日恰有一个录制：243 个录制对 243 个车日；确认侧另有 631 个录制未入选（切分报告第 33、39–40 行）。dev 是 146 个录制对 40 个车日（Stage 2 第 111 行）。勘误 03 已于 22:46 确认。
2. dev 的 OOF 分组单位是车日；分折规则见策略阶段登记第 39–40 行。
3. Stage 2 第 323 行的显示规则：层内窗口少于 30 个或 vehicle-day 少于 5 个，只报窗口数与天数。
4. 第 27 轮的 P_diff 不读任何 dev 结果，包括自身的 dev 精度（21:39 记录）。
5. 第 26 轮第 4 问"固定 95% 加旁列 98.75%"只对 WOMD；nuPlan 的同类读法未定（O12）。
6. 已知同城同日的 dev 车日为 5 个，不是 8 个；编号内交替分折一折最多 14 天，得不到 16/10；训练 H5 没有录制键。见暴露检验复审第 4.1 节，与 CL369 把关记录核对表第 4–10 项。
7. 两个重训臂删去的是车日、录制与分片，不是样本数：M_X 删 22／69／1,006，M_Y 删 23／81／1,184（复审第 4.1 节）。剩余样本数未核。
8. WOMD 的第 2 支诊断句是 16:44 逐字批准的；补充说明 03 冻结版只管 nuPlan（第 7 行）。

## 5. 交付物（都放在 `out\`）

1. `PACKET_ROUND29.md`、`PACKET_ROUND30.md`、`PACKET_ROUND31.md`：三份英文材料包。
2. `SOURCES_R29_R31.md`：材料包里每条事实与引文 → file:line 与原文摘句。
3. `CONSISTENCY_CHECK_R29_R31.md`：
   - 每题对应哪一项 O、D、T、P；
   - 来源文件已列的做法是否全部覆盖；
   - 相关裁定是否都已引用；
   - 中立核对：有没有推荐、提议方名、对称性问题。
4. `NOTES_R29_R31.md`：起草说明。核不到的事实、为长度删去的内容、对题目本身的疑问。
5. 交付时在回复里用一个代码块给出全部文件的完整路径与 SHA，每个文件一行，路径与 SHA 在同一行。

## 6. 交付前自查

- 三份材料包的题目与第 0 节的表一一对应，没有多，没有少。
- 没有读第 1 节第 3 条禁止的内容。
- 每条事实在来源清单里都有 file:line 与摘句。
- 没有推荐，没有提议方名，没有审查方或用户的倾向。
