# CL365 起草派发：nuPlan 留出集第二轮登记 v0.2（草稿）

写于 2026-11-19 21:44 之后（UTC+08:00）。派发方：审查方（Claude），负责派发与把关。执行方：新开的 Codex 会话，负责起草。

**不用 workflow skill，不开子代理，不做多代理编排。** 一个会话从头做到尾。

路径记号：
- T5 = `D:\Codex\2026-10-23\task-5\`
- NL = `D:\Codex\NewsLab RTX5090\`

输出目录：`T5\cl365_draft_heldout_registration_v0_2\out\`。

## 0. 任务

1. 起草 nuPlan 留出集（confirmation）第二轮登记 v0.2 草稿：
   - 把第 3 节列出的已裁定内容逐条写成可冻结的登记文字；
   - 每条绑定到原文 file:line；
   - 裁定没有覆盖的选择列为 OPEN，不替用户决定。
2. v0.2 是重写，不是在 v0.1 上修订。v0.1 是 `T5\cl240_placebo_truth_and_round2\ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md`（`5638c20f3db291cffae8ea4db19c905bffbdc0b65fe7e953cf63b4d36e76e5bf`），其中以下内容已被 11-18 21:52 与 11-19 15:46 的裁定取代，只在版本沿革里引用：
   - R2-A 至 R2-E 选择器族；
   - 按 dev 嵌套 U 取挑战者；
   - 挑战者对原生的总收益为主量；
   - 挑战者 − G_direct 为次量。
3. 草稿用中文。论文句子保留英文原文。

## 1. 边界（硬性）

1. **只写输出目录。** 除 `out\` 外不写任何文件，也不改已有文件。
2. **不连服务器。** 不 SSH，不远程执行，只用本机 T5、NL 下的文件。某个事实只能在服务器上核实时，标"未核"或列为 OPEN，不去连。
3. **以下内容不读、不列：**
   - confirmation（留出集）的任何数据、清单条目与结果；
   - sealed；
   - WOMD 评估真值；
   - 任何逐窗结果文件，包括各任务 `results\`、`remote\` 下的逐窗表，以及日志里的逐窗值。

   只读规格、冻结记录、报告、裁定、问询材料与代码。留出集的计数只引已列文件写明的数字（第 27 轮材料包第 27 行；暴露检验设计 v0.3 第 1 节），不打开切分 JSON 与 `splits\` 目录。冻结的 Stage 2 修订稿第 440 行规定，7b 获批之前不读取、不列出 confirmation 的数据与结果。
4. **不写代码，不跑程序或测试。** 只允许计算 sha256。
5. **不替用户决定。** 第 3 节没有覆盖的选择一律写成 OPEN：
   - 写出可选做法、各自的后果、是否与冻结规则冲突，以及哪些已列文件与它相关；
   - 不写推荐，以免锚定。
6. **不加本派发没有要求的东西。** 分析、臂、终点、检验、章节都不加。确有必要的，写进报告的"建议补充"一节，不进草稿正文。
7. **遇到以下情形停下来回报，不要继续：**
   - 列出的文件缺失，或重算的 SHA 不符；
   - 两条裁定在主终点、关键次要终点、解封顺序或数据边界上互相冲突；
   - 完成某条要求必须读第 3 条禁止的内容。

## 2. 输入（先逐个重算 SHA，不符即停）

### 2.1 裁定（权威，按时间排列）

同一事项以较晚的裁定为准。各记录正文里的"用户原文"与"裁定的内容"才是依据。勘误列出的、经用户采纳的内容，以对应的采纳记录为准。

- `T5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0031_backup_repo_and_three_items.md` `214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d`
- `T5\cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4`
- `T5\cl265_womd_addendum04\RULINGS_2026-11-18_2250_three_confirmations.md` `42b51b549749c6dd2ace963a720d9e17127655900be029ca2f4a6b1514c819e9`
- `T5\cl323_verify_audit_musts\RULINGS_2026-11-19_1304_reasks_and_must_verification.md` `09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0`
- `T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`
- `T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`
- `T5\cl363_rulings_round27\RULINGS_2026-11-19_2115_round27.md` `7546d378aba821f25c72028255e966d3536e0e68376802cb7648a10299eea5ec`
- `T5\cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2126_matching_unit.md` `5ef13900fe31b9885b4974bf925c0fe8d3d00f0b05b4ec98a87779dfba9d3257`
- `T5\cl364_rulings_round27_matching_unit\ERRATUM_01_rulings_2115_2126_reviewer_additions.md` `a7f491c5e910b4b0b7c79c35650168dbd2c21cce7d01bd3147ed8a94ca81be97`
- `T5\cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2139_erratum01_items_adopted.md` `bb3ce7673283cc42e7afd8a6abbe835c48f9a19338376ce1fd589632dffcdf85`
- `T5\cl364_rulings_round27_matching_unit\ERRATUM_02_more_reviewer_additions.md` `40c9153830fcae468907e87906efecc7caba33af6f7a590af171116365267464`
- `T5\cl364_rulings_round27_matching_unit\RULINGS_2026-11-19_2143_erratum02_items_adopted.md` `04a1edcb9269cfb80d0e834e059089f06de96d7d93628f0183fd4ee376796c91`

### 2.2 冻结的登记

- Stage 2 修订稿 v1.0 冻结版：`T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`
  - 正式总体推断保持关闭、"关闭版是主结果"的写法：A12 节第 197–201 行、第 212–213 行；
  - 两条名义带：A12 节（约第 196–230 行），以及第 246–247 行；
  - 四种情形措辞与双向聚类带的范围：第 214–227 行（范围在第 225 行）；
  - 丙部"何时定"表：约第 399–432 行，其中第 424、427、430 行的事项定在 7b 或 confirmation 开放之前；
  - 7b 之前的禁读：第 440 行。
- 策略阶段登记 v1.0 冻结版：`T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`
  - 补充说明 01：`1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712`
  - 补充说明 02：`6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef`
  - 补充说明 03：`91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f`
  - 补充说明 04：`68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc`
  - 四个补充说明同在 `cl156_policy_stage_registration\` 目录下。
- 切分登记 v2 的报告：`NL\数据集\split_registration_v2\SPLIT_REGISTRATION_V2_REPORT.md` `87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac`。只用于切分规则与留出单位的定义。

### 2.3 策略与参照的定义

- **C-med（P10 中位数修正）：**
  - `T5\cl244_correction_cheap_spi_ensemble\SPEC_CL244_v1_0.md` `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef`
  - `REPORT_CL244.md` `69b7c0576744bed5f03262f6dcd5af02649049b993cef60de90aec848b099a49`
- **N6(F0)、S(F0)：**
  - N6 见 CL259 规格 v1.2 第 2 节第 52 行。
  - S(F0) 是 CL259 第 1 节复现的 CL253 臂，λ 网格到 2.0，不是 S⁺（CL259 规格第 77 行）。原始定义在 `T5\cl253_swap_information_final_and_cg_f1\` 下：
    - `SPEC_CL253_v1_1.md` `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`
    - `REPORT_CL253.md` `45a7877da5dd5fcc331547c113f956865200e2e4a8fe45e67590c86a08f28540`
  - CL259 的文件均在 `T5\cl259_direction_prior_selection_controls\` 下：
    - `SPEC_CL259_v1_2.md` `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`
    - `AMENDMENT_01_CL259.md` `bffa1dc5f0a60a5ed559d3180f6ace9e697dfc6edba8987ef5e3c5ce09d9e6eb`
    - `AMENDMENT_02_CL259.md` `2f69d45d3096773cc091b16a7b294f9e5510710c2de4ddb969080f4b2cd2ef69`
    - `CODE_FREEZE_CL259.md` `e6cfbd9bad1329f9ea07665b65f5ec4f3986f9256f7b0d081638ad36ef6129a2`
    - `REPORT_CL259.md` `0704f6c6d00fc6920986f97abd2e89a294503786270033a348566a30b95cfb37`
    - 代码在 `code\` 下，以冻结记录所列为准。
- **M1、M2：** CL290 设计第 2 节；N6 的记号见报告第 7 行。均在 `T5\cl290_own_swap_override\` 下：
  - `DESIGN_CL290_v0_1.md` `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`
  - `SPEC_CL290_PART1_v0_1.md` `5ea0a50c3c4216e4faa27fbf1ae285f44556f560849c2ccff10e49d72a2dfbb6`
  - `SUPPLEMENT_01_CL290_PART1.md` `048ed675dcf4ba26cf77ffa75c65c44f138d748a3a3159391e55733d99e1e5bd`
  - `part1\CODE_FREEZE_CL290_PART1.md` `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3`
  - `part1\REPORT_CL290_PART1.md` `16dcb2a1b88653cb1c08fe5bf0ae41d5e31c96b6daaedac099f0e63e49c9ffa0`
- **N6-1se：**
  - 定义见 22:50 裁定第 1 条。
  - WOMD 草稿的写法见 `T5\cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`，第 6 节，第 178–200 行附近。该稿未冻结，只作写法参照。
  - 共享核心里的实现见 `T5\cl298_womd_one_forward_port\` 下的文件。注意 CL298 的 nuPlan 回测只核对了九个有独立参照的臂，N6-1se 不在其中（CL298 报告第 268 行："N6-1se 在 B 中按规格不计算，没有 nuPlan 参照"）；它只做了合成例手算（规格第 134 行）。所以 N6-1se 在 nuPlan 上没有任何已验证的实现。21:52 记录第 4 条另规定，N6-1se"写定后不在 nuPlan 开发集上验证"。文件：
    - `SPEC_CL298_v0_2.md` `ee74e296d142c1caca09cea2a0499a535e42fcbdb4d079703f5994dcfab0c487`
    - `CODE_FREEZE_CL298_v3.md` `83e952e98ef3cd8101a5f37bf1e2ae476c0937d364daeafa73c3c844fdf5b33c`
    - `REPORT_CL298.md` `8371a071a31dc48d6e95e2ec8e7a0d7753a69eeeac871bb89c2830ded4194739`
- **训练集偏差表（只供 OPEN 项 O1 引用）：** 均在 `T5\cl254_training_split_bias\` 下：
  - `SPEC_CL254_v1_1.md` `a3828752ca8c4c3929af4e9a4affb68d9f4900c7c72cfc139c01fe61fdfabefb`
  - `REPORT_CL254.md` `b0e80f726d0e209629aeb7a31ce1ad296714a2082088a37d76d08a8f9621651d`

### 2.4 问询材料

- **第 26 轮：** 均在 `T5\cl335_external_view_round26\` 下：
  - 材料包 `PACKET_ROUND26.md` `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`
  - Codex 回答 `response_codex\RESPONSE_ROUND26.md` `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb`
  - Fable 5.2 回答 `response_fable52\RESPONSE_ROUND26.md` `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0`
- **第 27 轮：** 均在 `T5\cl362_external_view_round27\` 下：
  - 材料包 `PACKET_ROUND27.md` `9022640097e2ebb1e580eef1ca77b32843aab6a50507ac3f1159be9d372c31e1`
  - Codex 回答 `response_codex\RESPONSE_ROUND27.md` `f6dfa05b0152bd584f35b5263a1f78acb86ee1dd4ce83aedd458a9b5cef85372`
  - Fable 5.2 回答 `response_fable52\RESPONSE_ROUND27.md` `7ae5ba48de47cb9fb645d2e52bff873d8f42422f1d45ec0dd0d0d4473ce0e48c`
- **策略补充说明 05 草稿 v0.1（B1–B3 的原始定义）：** `T5\cl234_prereg_drafts_before_cl231_results\POLICY_ADDENDUM_05_DRAFT_v0_1.md` `5a819ce91b11107e15048525559ae12adc1e4b32e6012eb3c99346580017a540`

### 2.5 暴露检验与核对清单

- 暴露检验设计 v0.3：`T5\cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493`。未冻结。第 7 节（第 140–145 行）是 7b 的分层报告。
- 审计 MUST 核对：`T5\cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c`。第 191–206 行（21.3 项，第 205 行是处理意见）列出留出集登记应写明的事实，第 306 行是解封权威与双向聚类带的范围。把这两处当作完整性清单，逐项核对草稿是否覆盖。

### 2.6 索引与台账（供自查）

- 研究设计与规则索引：https://docs.google.com/document/d/1uQWkVkE57HdsivvotU6FUyIr_w2QH1W5Qsh8a_KVUHM/edit
- 假设与推理台账：https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit
- 本地快照：本目录 `inputs\` 下，文件名与 SHA 见本派发末尾。

两者只作查找线索：
- 规则以原文件为准；
- 快照或链接与原文件不一致时，以原文件为准，并在报告里列出不一致之处；
- 打不开链接就用快照。

## 3. 已裁定、必须写进 v0.2 的内容（R1–R14）

每条写进草稿时都要标出依据：裁定写到"记录 + 条号"，其余写到 file:line。

- **R1 定位与时间披露。**
  - v0.2 写于看过 dev 上第一轮（CL231）与 CL243–CL290 全部结果之后。
  - 终点层级定于 11-18 21:52，在 CL259、CL290 之后（Fable R26 第 25 行）。审计提出重问后，11-19 15:46 又经第 26 轮问询重新裁定（1304 记录；15:46 记录第 26 轮第 3 问）。
  - N6 是同一批 dev 天上六个一次前向对照里最好的一个，S(F0) 是三个里最好的一个（Fable R26 第 25 行）。
  - 第 27 轮新增的参照与分层一律标为"看过 dev 收益之后设计的次要描述"（21:15 记录第 2 条）。
- **R2 总体与权重。**
  - 留出单位是录制（R27 材料包第 27 行；Fable R26 第 54 行）。
  - 总体是合格的 confirmation 录制；合格日等权，日内录制等权，录制内窗口等权；不合格日记 NA；不出手或不可用记 0；取三系统平均（Fable R26 第 34 行；R27 材料包第 13 行）。权重与资格规则须同时绑定到冻结登记的原文。
  - Δ = 3.18523 mm。数值引 R27 材料包第 13 行；草稿须同时绑定到它的冻结出处。
  - 计数照 R27 材料包第 27 行原样写：243 个车日（资格过滤前）；27 个车辆 ID 中 26 个在预测器训练集、14 个在 dev；86 个日期中 44 个在训练集、29 个在 dev；合格日数未知。
- **R3 冻结的策略。**
  - C-med、N6、S 在全部 40 个 dev 天上重新拟合后冻结并打时间戳，不用任何留出集标签（Fable R26 第 33、44 行；Codex R26 第 11 行；15:46 记录第 26 轮第 3 问最后一点）。
  - 定义照 CL244 与 CL259 v1.2 原样，"N6 照开发集上拟合的做法原样"（21:52 记录第 2 条）。
  - 重新拟合的具体程序（内层折、网格、调参次序）以冻结代码为准。冻结代码里没有现成的全 dev 拟合写法时，列为 OPEN（O6）。
  - 重新拟合的授权来自 15:46 记录，不属于 21:52 关闭的"新实验"。重新拟合是否会在 dev 上产生、报告新的数值，以及怎样与 21:52 关闭相容，没有裁定，并入 O6。
- **R4 终点层级。**
  - 主终点 N6 − C-med，关键次要终点 S − N6（21:52 记录第 2 条；15:46 记录第 26 轮第 3 问）。
  - 描述量：S − C-med（15:46 记录同条）。C-med、N6、S 各自对原生的总收益是否也作描述量，没有裁定，见 O11。
  - H_cv、G_direct、P_del 只作描述。冻结的四参数族不动。只读一次（15:46 记录同条）。四参数族的措辞规则也不动（Fable R26 第 41 行），与 Stage 2 原文一致。
  - 写明 v0.1 的主量（挑战者对原生的总收益）与次量（挑战者 − G_direct）作废（15:46 记录同条），挑战者规则一并作废（Fable R26 第 37 行）。
- **R5 三个新对比的带。**
  - N6 − C-med、S − N6、S − C-med 配两条名义 98.75% 带：城市分层的日级学生化重抽带，以及车辆 ID / 日期双向聚类带。照 Stage 2 原写法延伸（15:46 记录第 26 轮第 3 问）。
  - 标"名义、对这些对比未验证"。措辞按四种情形，以较宽的一条为准；不用显著性、p 值、置信区间的说法（15:46 记录同条）。
  - 正式总体推断保持关闭，主结果是事先冻结、只开一次的测量的点估计；与 0、Δ 的比较写成"超过 / 未超过"（Stage 2 A12，第 197–201 行、第 212–213 行）。
  - 带算不出来时，照 Stage 2 原有的规则处理（Codex R26 第 11 行称之为 unavailable-band rules），并绑定到 file:line。Fable R26 第 43 行提出"某个城市层合格日 ≤ 1 时只报点值"。Stage 2 里没有对应规则的，列为 OPEN。
  - Stage 2 原文把双向聚类带限于四个确认性参数。草稿须明写这次延伸是对该范围的改动及其依据（VERIFY_AUDIT_MUSTS 第 306 行）。
- **R6 描述臂。**
  - M1、M2、N6-1se 作描述臂，不进入判定（21:52 记录第 4 条）。M1、M2 照 CL290 设计第 2 节。N6-1se 照 22:50 记录第 1 条移植到 nuPlan，写定后不在 nuPlan 开发集上验证（21:52 记录第 4 条）。
  - 不带 T1、T2，也不带偏移库。
- **R7 两个描述对照：只登记对照本身，读法与带的水平留作 OPEN。**
  - N6 − M1 与 M2 − C-med 在 nuPlan 留出集上作描述对照（21:52 记录第 4 条）。
  - **不得移用 15:46 记录第 26 轮第 4 问。** 那一问只针对 WOMD：R26 材料包第 123 行的标题是"Which bands should select the two descriptive sentences on WOMD?"，写法是 M2 − C-eval。nuPlan 上这两个对照配不配读法句、用什么水平的带，都没有裁定，见 O12。
- **R8 第 27 轮的取舍。**
  - G_direct 的分解（D1–D3）在 dev 与留出集上都不做，论文中披露（21:15 记录第 2、4 条）。
  - 实验 B 不做，论文中披露（21:15 记录第 1 条）。若在全部实验完成后做 B，须另立登记，并由用户解除对应的关闭（21:43 记录第 2 条）。
  - 不设 N6 的符号平均参照（21:15 记录第 2 条）。
- **R9 P_diff：21:52 关闭的窄例外。**
  - 每个系统在全部 40 个 dev 天上拟合一次。用草稿的 20 个输入，目标为原生 J/100，固定 3,000 步，不做内层搜索（21:15 记录第 2 条；21:39 记录第 3 条）。网络与拟合程序照 R27 材料包第 35 行所述 G_direct 的做法。注意：第 35 行里"在四折天上拟合、给第五折打分"是原 dev 版的写法。按裁定，留出集版改为在全部 40 天上拟合一次，再给留出集窗口打分，草稿里要写明这一差别。
  - 不在 dev 上读取 P_diff 的任何结果，包括它自己的 dev 精度。拟合结果在解封前封存。
- **R10 难度挑窗参照（21:15 记录第 2 条；21:26 记录第 1–4 条；21:43 记录第 1、3 条）。**
  - 动作：用该策略去掉门槛后的动作。N6 用带符号的步，S 用打分最高的替换。
  - 打分：P_diff 用 R9 冻结的拟合结果，在留出集窗口上不看标签地打分。
  - 两种匹配单位都登记。
    - 系统级整批匹配是标题对照：每个系统在整个留出批里，从候选池中取 P_diff 最高的 n 个窗口，n 是该策略在该系统留出批中的出手数。论文中"胜过难度挑窗"的说法以它为准，读作"在相同干预次数下"。
    - 录制内匹配是分解对照：每个系统、每个策略、每段录制内取 P_diff 最高的 n_r 个窗口，n_r 是该策略在该录制中的出手数。只有它可以写"在匹配的开窗率下"。
    - 报告录制内参照减系统级参照的差，解释为录制间分配带来的差别。
    - 不按日匹配。
  - 候选池：只在策略去掉门槛后的动作存在的窗口里挑。N6 要求投影非零且训练分位桶非空（R27 材料包第 19 行）。S 为全部可替换窗口。S 除门槛外是否还有其他弃权条件，须照 CL259 v1.2 规格与冻结代码核实并给 file:line，核不清列为 OPEN。
  - 其他规则：
    - P_diff 同分时按窗口 ID 字节序；
    - 挑窗不看标签；
    - 参照的选择与策略的动作一起，在接入标签之前封存。
  - 同时报告两种开窗率（R27 材料包第 48 行）、按系统的选窗分歧率（只报数，不设阈值），以及解封后零投影与空桶出现的频率。
  - 对照共 5 个：N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）、S − A-S。
- **R11 A-S。** 在 S 自己出手的窗口上，取全部合法替换的精确均值（21:39 记录第 4 条）。
- **R12 参照对照的带与分层。**
  - 5 个对照配两条名义 98.75% 带与宽带规则，标"名义、对这些对比未验证"。带跨零记为"未定"（21:39 记录第 5 条）。
  - 主分层为 P_diff 五分位 × L 档（1–26、27–52、≥ 53；21:15 记录第 2 条；L 档定义见 R27 材料包第 60 行）。分层格子只报点值。
  - 实际原生误差五分位 × L 档只作描述（21:39 记录第 1 条）。
- **R13 B1、B2、B3。**
  - B1、B3 在留出集上做，照补充说明 05 草稿 v0.1 的定义（第 46–55 行；R27 材料包第 54–58 行的转述），只报点值（草稿第 55 行）；B1 的调整变量加入自车速度（21:15 记录第 2 条；Fable R27 第 20 行）。
  - B2 改写为针对 N6、S：标签为是否出手；分数两种，实际原生 J 与 P_diff 分数；层级窗口权重；并列记半分（21:39 记录第 2 条）。
- **R14 暴露检验与解封顺序。**
  - confirmation 的解封排在暴露检验 dev 部分完成之后（00:31 记录第 3 条；15:46 记录第 26 轮第 3 问）。7b 获批之前，不读取、不列出 confirmation 的数据与结果（Stage 2 第 440 行）。
  - 解封前须冻结、须完成的内容逐项列出，来源有两处：
    - 两份 R26 回答的并集（Codex R26 第 11 行；Fable R26 第 44–48 行）；
    - Stage 2 丙部"何时定"表里定在 7b 或 confirmation 开放之前的全部事项（至少第 424 行第三个模型的方案、第 427 行 D2 的执行与审定、第 430 行 confirmation 的账本保留内容与预算）。

    每项注明当前状态（已完成、未完成、未核），只写已列文件能证明的状态。
  - 解封的步骤按已裁定的规则写成顺序：
    1. 7b 获批（Stage 2 第 440 行）；
    2. 在留出集上做不看标签的输入、前向与账本；
    3. 策略动作、P_diff 分数与参照选择一起封存（21:26 记录第 4 条）；
    4. 接入标签，只读一次（15:46 记录第 26 轮第 3 问）。

    各步具体由谁执行、怎样做，不属本草稿，不要设计。
  - 解封后先报全集结果，再报暴露分层；做共同观测普查与去掉命中窗口的敏感性分析；暴露比较只作描述（Codex R26 第 11 行；Fable R26 第 49 行；暴露检验设计第 7 节）。

## 4. 已知的 OPEN 项（草稿里写成 OPEN，不要替用户定）

- **O1 训练集偏差表臂。** nuPlan 留出集上是否加一条描述臂 C-train，即训练集拟合、双门的偏差表，与 WOMD 的 W3 对应。台账 11-18 有"须写进第二轮登记 v0.2"的说法，但没有用户裁定。相关文件：CL254 报告、补充说明 04 v0.10。
- **O2 S 的弃权条件。** 见 R10。仅在核不清时列为 OPEN。
- **O3 N6-1se 在 nuPlan 上的写法。**
  - WOMD 写法里 SE 按"内层留出场景"计算，nuPlan 上对应哪个单位（窗口、录制或日）没有裁定。CL298 共享核心的 nuPlan 分支怎样处理，可以作参考，但 N6-1se 在 nuPlan 上从未验证过。
  - N6-1se − N6 在 nuPlan 上怎样呈现，也没有裁定。WOMD 草稿 v0.10 第 285 行写的是"只报点值与带"。
- **O4 五分位的切点。** P_diff 五分位与实际原生误差五分位的切点在哪里定：dev 还是留出集上不看标签的分数。要写明与 R9"不读 P_diff 在 dev 上的任何结果"、与 21:52 关闭的关系。补充说明 05 草稿 B1 的五分位原本是在 dev 的实际 J 上定的，也要列出。
- **O5 稀疏格子。** 最小格子数与稀疏格子的处理属于阈值类。
  - B1 在补充说明 05 草稿里已有规则："少于 30 个窗口的格不计，并报告被排除的窗口数"（草稿 B1 第二点）。这条随 B1 照草稿沿用，不是 OPEN。
  - P_diff × L 主分层与实际误差分层的格子没有规则。Codex R27 第 4 行提出 30，没有裁定。
- **O6 全 dev 重新拟合。** 程序见 R3。重新拟合是否在 dev 上产生、报告新数值，以及与 21:52 关闭的关系，也在这一项。
- **O7 B1 的具体写法。** B1 的秩回归权重未定（Fable R27 第 92 行）；加入自车速度的具体写法（秩、分档或连续）未定。
- **O8 速度分档描述。** CL231 三个速度分档的描述分层（Fable R27 第 17 行后半）未裁定。
- **O9 两条论文句子的英文措辞。** 两家写法不同（Fable R26 第 35 行，Codex R26 第 11 行），并列写出。
- **O10 P_diff 的留出集排序精度。** 是否在封存动作之后报告 P_diff 在留出集上的 Spearman（R27 材料包第 35 行；Codex R27 第 5 行），未裁定。
- **O11 对原生的总收益。** C-med、N6、S 各自对原生的总收益是否作描述量。两份 R26 回答都这样提议（Fable 第 36 行，Codex 第 11 行），没有裁定。
- **O12 N6 − M1、M2 − C-med 的读法与带。** nuPlan 上配不配读法句、带用什么水平。见 R7。CL290 在 dev 上的写法（设计第 3 节）与 WOMD 的 15:46 裁定都只能作参考。
- **O13 分层报告哪些量。** 裁定只定了分层的维度（P_diff 五分位 × L 档；实际误差 × L 只作描述），没有定格子里报哪些量，例如各策略的出手率、增量、headroom、兑现比，以及 5 个参照对照。相关原文：补充说明 05 草稿 B2（第 51 行），Codex R27 第 4 行，Fable R27 第 15–17 行。
- **O14 v0.2 与 7b 的关系。** v0.2 是否就是 7b 的一部分；7b 还需要哪些内容（暴露检验设计第 7 节、Stage 2 丙部表、第 440 行）。

起草中发现其他没有裁定覆盖的选择，接着编号 O15 起。

## 5. 草稿的结构（按此顺序，不加章节）

0. 状态、定位与版本沿革（含 v0.1 作废的部分）
1. 总体、数据边界与解封顺序
2. 冻结的策略与参照
3. 终点层级与可写的句子
4. 带与措辞
5. 描述臂与两个描述读法
6. 难度挑窗参照、A-S 与分层
7. B1–B3
8. 暴露检验的前置条件与解封后的报告顺序
9. 解封前须冻结、须完成的清单（含状态）
10. 披露清单。至少包括：
    - R1 的时间与选择历史；
    - N6 收益集中在 67 个窗口（Fable R26 第 55 行；R27 材料包第 21 行）；
    - 只留出录制（R2 的重叠计数）；
    - B 未做；
    - G_direct 分解未做；
    - 带对新对比未验证。
11. OPEN 项索引

**写法：**
- 已有冻结定义的，正文写一句概括，加"文件 + 节 + SHA"引用，不整段照抄。
- 第 27 轮新增的内容与 N6-1se 的 nuPlan 写法要完整写出。
- 正文每一条末尾都要标来源，三种之一：〔裁定：记录 + 条号〕、〔定义：file:line〕、〔OPEN-编号〕。没有标签的条目不许出现。

## 6. 交付物（都放在 `out\`）

1. `HELDOUT_ROUND2_REGISTRATION_v0_2_DRAFT.md`：草稿正文。
2. `BINDINGS_HELDOUT_ROUND2_v0_2.md`：
   - 逐条列出"草稿条目 → 来源 file:line → 原文摘一句（不超过一行）"；
   - 末尾列出全部输入文件重算的 SHA。
3. `OPEN_ITEMS_HELDOUT_ROUND2_v0_2.md`：每个 OPEN 项写清：
   - 要定的是什么；
   - 可选做法；
   - 各自的后果；
   - 是否与冻结规则冲突；
   - 相关文件的 file:line；
   - 不写推荐。
4. `REPORT_CL365.md`：
   - R1–R14 → 草稿条目的对照表，每条注明"已写入"或"未能写入及原因"；
   - VERIFY_AUDIT_MUSTS 第 191–206 行清单与第 306 行的逐项覆盖情况；
   - 发现的来源冲突与不一致（含索引、台账快照与原文的不一致）；
   - "建议补充"（不进正文）；
   - 前三个交付文件的 SHA。

交付前自查一遍：R1–R14 每条都有对应条目；草稿里每个数字都与所引原文一致；没有未标来源的条目；草稿里没有把 WOMD 的裁定移用到 nuPlan。

交付时在回复里用一个代码块给出四个文件的完整路径与 SHA，每个文件一行，路径与 SHA 在同一行。

## 7. 本派发附带的快照

均在 `T5\cl365_draft_heldout_registration_v0_2\inputs\` 下，约 21:47 取得，已包含 21:39、21:43 的裁定与两份勘误：
- `INDEX_SNAPSHOT_2026-11-19_2147.md` `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457`
- `LEDGER_SNAPSHOT_2026-11-19_2147.md` `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319`

同目录下的 `*_2137.md` 是较早的快照，已被取代，不要用。
