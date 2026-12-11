# CL366 起草派发：WOMD 补充说明 04 v0.11（草稿）

写于 2026-11-19 22:07 之后（UTC+08:00）。

分工：
- 派发方：审查方（Claude），负责派发与把关。
- 执行方：新开的 Claude Code 会话，负责起草。
- 冻结前另交一个新开的 Codex 会话做独立复审，由用户裁定冻结。

**不用 workflow skill，不开子代理，不做多代理编排。** 一个会话从头做到尾。

路径记号：T5 = `D:\Codex\2026-10-23\task-5\`。
输出目录：`T5\cl366_draft_womd_addendum04_v0_11\out\`。

## 0. 任务

在 v0.10 的基础上写 v0.11。
- 只做第 3 节列出的改动（A1–A9），其余文字逐字保留。
- 每处改动都绑定到原文 file:line。
- 没有裁定覆盖的选择，列为待确认项，不替用户决定。
- 草稿用中文，论文句子保留英文原文。

背景：本补充说明必须在读取任何 WOMD 评估真值之前冻结并打时间戳（v0.10 第 0 节第 2 条）。13:04 的裁定把它的冻结暂缓到第 26 轮与 MUST 核对有结果之后，这两件事现在都已完成。

## 1. 边界（硬性）

1. **写入范围：** 只写输出目录，不改已有文件，包括 v0.10。
2. **不连服务器：** 不 SSH，不远程执行，只用本机 T5 下的文件。只能在服务器上核实的状态，写"未核"。
3. **以下内容不读、不列：**
   - WOMD 评估真值；
   - 任何逐窗结果文件与日志里的逐窗值，包括各任务 `results\`、`remote\`、`wave1\` 下的文件，以及封存的正幅预测；
   - confirmation 与 sealed。

   只读规格、冻结记录、报告、裁定、问询材料与代码。
4. **不写代码，不跑程序或测试。** 只允许计算 sha256 与比较文本（diff）。
5. **不改定义与规则。** 任何臂、终点、状态判据、区间水平、重抽规则或数值规则都不改，除非第 3 节某条明说要改。发现 v0.10 有错，或与裁定不符，写进报告的"发现的问题"，正文不动。
6. **只用适用于 WOMD 的裁定。** 只用针对 WOMD 的裁定，或明说两个数据集共用的裁定。nuPlan 专属的裁定一律不搬进本稿：第 27、28 轮、CL168 写表区间、桌面端门槛、nuPlan 留出集登记（cl365）等。
7. **遇到以下情形停下回报：**
   - 列出的文件缺失，或重算的 SHA 不符；
   - 两条裁定在终点、层级、水平或真值读取安排上互相冲突；
   - 完成某条要求必须读第 3 条禁止的内容。

## 2. 输入（先逐个重算 SHA，不符即停）

### 2.1 起点与冻结版

- v0.10：`T5\cl265_womd_addendum04\WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md` `3f1734a8e25c109a8b6d1f30fb71beb7b438cced6a836a10a00ae8a95b00daa9`
- WOMD 登记 v1.0 冻结版：`T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md` `9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313`

### 2.2 v0.10 之后的裁定（v0.10 写于 12:24）

- 13:04 重问与 MUST 核对：`T5\cl323_verify_audit_musts\RULINGS_2026-11-19_1304_reasks_and_must_verification.md` `09e8bb2bca3774f1fc5a270ed7d173964892d2351b809f55786fa945d91542a0`
- 13:17 ML 课：`T5\cl325_ml_course_womd_hold\RULINGS_2026-11-19_1317_ml_course_womd_hold.md` `704fe96c3a8a614a307c4105f58d5e7789ed505db6c70d24789bb1d7ebfdcba2`
- 14:49 CL308 第一波停止：`T5\cl329_cl308_stop_and_cl286b\RULINGS_2026-11-19_1449_cl308_wave1_stop_and_cl286b.md` `5634f7cf50ac1bbe7cfdca1302683a529bd826f7fb4e9dad61bbd316d01aaf89`。只用于第 9 节的状态。
- 15:46 第 25、26 轮：`T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e`
- 15:53 方案 C：`T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1553_option_C_and_round27.md` `9f80de30087e9d58545132750f86f7eef374aedd28c07351d088b8927c9c2301`
- 16:44 第 2 支诊断句：`T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1644_branch2_diagnostic_literal.md` `d578998f5f364eb870d1481dad116bd06803341dd14eae51391651e26133daac`
- 16:58 补充说明 03 冻结：`T5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1658_addendum03_freeze.md` `e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc`

v0.10 已写入的 11:42 裁定只作对照：`T5\cl265_womd_addendum04\RULINGS_2026-11-19_1142_endpoint_level_and_gpu_rule.md` `88b08b5cd32950f1da8de50495970d9717120a16535deac4f458e2182d444154`。

### 2.3 第 9、10 项的承接

- **承接清单 v0.2（主要依据）：** `T5\cl337_noise_addendum03\WOMD_CARRYOVER_FOR_ADDENDUM04_v0_2.md` `d481a2e1c5be74fe0534f2415c18d18fd18f14197830647f527a2993004b2057`。清单里的行号指 v0.10。它是供修订用的清单，不是裁定；各条以它所引的裁定与冻结文本为准。
- 噪声对照登记 v1.0 冻结版：`T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md` `b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79`
- 补充说明 01 冻结版：`T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md` `ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89`
- 补充说明 02 勘误：`T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md` `9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820`
- 补充说明 03 冻结版：`T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md` `ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504`。英文论文句与第 2 支诊断句以它为准。
- 承接清单引用的其他文件：
  - `T5\cl337_noise_addendum03\DISPATCH_CODEX_DRAFT_NOISE_ADDENDUM03_AND_CL286_AMENDMENT.md` `f8f6f3c7064370263d3c28ad4320fec9aa44187117a884483f4393067bdaaad1`
  - `T5\cl337_noise_addendum03\SPEC_CL286_AMENDMENT_01_v1_0.md` `c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85`
  - `T5\cl341_gate_cl337_review\GATE_RECORD_CL337_REVIEW_AND_CL307.md` `a4c2b38855ded6d57166b7ae1eaa38d9f4685423c2c73d69cbe428b2cfa6beb3`
  - `T5\cl345_gate_cl337_final\GATE_RECORD_CL337_FINAL.md` `c59762d992a6b1430e3d969b66cde2a458890f0ff60c7b823c85159bdb79c50e`
  - `T5\cl168_cross_seed_s2_s3\cl168_cross.py` `ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902`

### 2.4 问询材料

- **第 25 轮：** 均在 `T5\cl334_external_view_round25\` 下：
  - 材料包 `PACKET_ROUND25.md` `9d7f20864eb4c878eebdd6b0db938728ff2f6266215e6248129ac1b77d2046ad`
  - Codex 回答 `response_codex\RESPONSE_ROUND25.md` `ad7ae5bd85fc36cf8a8c9a4bda89b18fb5ecc6f0e91e9804d5c85e8dcbf76992`
  - Fable 5.2 回答 `response_fable52\RESPONSE_ROUND25.md` `6bb1ef2611787aa3140fd93b3ce6f79bd11061e9d7a3e7cf3b0b63680a3e9555`
- **第 26 轮：** 均在 `T5\cl335_external_view_round26\` 下：
  - 材料包 `PACKET_ROUND26.md` `f09c60e96ab008aa27575708cbf384c25c9f18b048429edcaaf9d11fa08f89c0`
  - Codex 回答 `response_codex\RESPONSE_ROUND26.md` `54670998b32d6c71c71f4e77e17c499cc134edb3beb43df5b83e99f0fd5420fb`
  - Fable 5.2 回答 `response_fable52\RESPONSE_ROUND26.md` `27fe8820fef4f2f4fdcb401568b6b77624373fa1d49325cac0e4ca51d4adf2a0`

### 2.5 披露文字的来源

- 审计 MUST 核对：`T5\cl323_verify_audit_musts\VERIFY_AUDIT_MUSTS.md` `ead3ab16fa1c7e3a854a5b9ee32bff4201852ac2bc39811da504dcfcddd1728c`
- 其中处理为"在补充说明 04 里披露"的共 8 条，"Handling" 所在行如下：

| 条目 | 结论 | 行号 |
|---|---|---|
| 16.2 | MUST | 第 36 行 |
| 16.4 | MUST | 第 52 行 |
| 20.1 | MUST | 第 174 行 |
| 21.4 | SHOULD | 第 220 行 |
| 22.1 | MUST | 第 235 行 |
| 22.3 | MUST | 第 250 行 |
| 23.1 | MUST | 第 265 行 |
| 23.5 | MUST | 第 296 行 |

  总表见第 311–333 行。

### 2.6 第 9 节"冻结前要完成的事"的状态来源（只读报告与冻结记录）

- `T5\cl307_womd_independent_recomputation\REPORT_CL307.md` `2ac070ac257c8f418976cef68572010ef2c2dcf55bee0d8aa9cf67dee37a0a73`。第 5 行是结论句。
- `T5\cl308_womd_noise_controls_presealing\SPEC_CL308_v0_2.md` `5e17c74b63200563d022682f3b3bcd22d02fe2ac136e584b7d89c6e81d43c88b`
- `T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1.md` `4e2547800305274843fef7cf4d92b3a5c4c4bd4c2122493b254074d3d8e28fd9`
- `T5\cl298_womd_one_forward_port\CODE_FREEZE_CL298_v3.md` `83e952e98ef3cd8101a5f37bf1e2ae476c0937d364daeafa73c3c844fdf5b33c`
- `T5\cl268_womd_training_ego_bias\REPORT_CL268_STAGE1.md`（重算 SHA 后记入报告）

CL308 续跑（16:37 派出）与第三颗种子是否训完，在本机没有记录可以证明。写"未核"，不要推测。

### 2.7 索引与台账（供自查）

- 研究设计与规则索引：https://docs.google.com/document/d/1uQWkVkE57HdsivvotU6FUyIr_w2QH1W5Qsh8a_KVUHM/edit
- 假设与推理台账：https://docs.google.com/document/d/10Gp9ISPRjDkLHQgAeH4K-lFnHNSqGpf4rc4UEgaKFKU/edit
- 本地快照（约 21:47）：
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\INDEX_SNAPSHOT_2026-11-19_2147.md` `af3f643673545c4255e3a2b88dbaec0de878dac9ab1ec65f3aa14e25d8259457`
  - `T5\cl365_draft_heldout_registration_v0_2\inputs\LEDGER_SNAPSHOT_2026-11-19_2147.md` `0dcfc2b9352722104a855da133be985a67fbbc38cbedbe32a4391ad28e3a5319`

两者只作查找线索，以原文件为准。不一致处列进报告。

## 3. 要做的改动（A1–A9）

每处改动在 CHANGES 文件里都要写明：v0.10 行号 → v0.11 行号、改了什么、依据（file:line 或"记录 + 条号"）。

- **A1 版本沿革与改动说明。**
  - 版本表加 v0.11 一行，"写于"留成"[起草时间]"，由审查方定稿时填。
  - v0.10 一行的留档状态（"随第 50 次推送（计划）"）：能在索引快照或推送记录里核到就改，核不到写"未核"。
  - 新增"v0.11 相对 v0.10 的改动"一段，逐条列出本稿的改动与依据。
  - "哪些内容是看到 nuPlan 开发集结果之后定的"一节：照承接清单第 1 条补上第 25 轮与方案 C 的由来，并写明补充说明 03 的冻结身份与时间（16:58 记录）。
  - 承接清单第 1 条要求更新 v0.10 第 134 行的 nuPlan 进度。只写已列文件能证明的内容；清单里"最终状态须由执行记录核实"的部分，核不到写"未核"。
- **A2 第 9、10 项。** 照承接清单第 2–7 条逐条改写：
  - 第 9、10 项的总引与读法；
  - 聚合与带，包括 T′、S′ 和 H̄′/H̄；
  - 动作、方向与零分母；
  - 三颗种子的可用性、缺数与逐支判读；
  - 读取与存储；
  - 读取器与冻结交接。

  具体要求：
  - 英文论文句（搜索句、重测各支）逐字取补充说明 03 冻结版。WOMD 加上"假定场景彼此独立"的限定，即 "treating scenarios as independent"，依据 15:46 记录第 25 轮第 1 条与承接清单第 2 条。
  - 第 2 支的诊断句逐字照 16:44 记录与补充说明 03 冻结版。
  - 方案 C 的判读照 15:53 记录第 1 条。
  - 承接清单与这些裁定或冻结文本不一致时，以裁定和冻结文本为准，并把不一致列进报告。
- **A3 第 26 轮第 1、2 问（15:46 记录第 26 轮第 1、2 条，均为"照现稿"）。**
  - W1 = S(F0) − C-eval 与终点层级（W4 主，W2 关键次要，W1、W3 次要）的正文不改。
  - 只在第 10 节与改动说明里记下：这两项经第 26 轮重问后维持原稿。
  - 正文与 15:46 记录有出入时，列进"发现的问题"，不在正文里改。
- **A4 第 26 轮第 4 问（15:46 记录第 26 轮第 4 条）。** 只针对 N6 − M1 与 M2 − C-eval 两条描述读法：
  - 保持固定 95%；
  - 旁列同一批行的 98.75% 带；
  - 两个水平给出的读法不同时，标"取决于水平"。

  改第 7 节描述量带的那条，以及这两条读法的写法。P13、P14 的判分规则不变（12:22 裁定）。其他描述量不加 98.75% 带。
- **A5 ML 课约束（13:17 记录）。**
  - 把第 1–3 条的内容写进第 8 节"先后顺序"，作为事先的防护措施，并在第 0 节提一句。
  - 13:17 记录第 4 条允许写在"先后顺序"或"约束"一节；本派发定为第 8 节。
- **A6 第 10 节"已裁定"。** 在原有条目之后按时间追加，每条一两句，附记录文件名：
  - 13:04（重问与 MUST 核对；补充说明 04 的冻结暂缓到第 26 轮与核对之后）；
  - 13:17；
  - 15:46：第 25 轮第 1、2 条（两个数据集共用的句子改法），第 26 轮第 1、2、4 条；
  - 15:53；
  - 16:44；
  - 16:58。

  原有条目与日期不动。
- **A7 披露附录。**
  - 在文末新增"附录 A：披露"。原有节号一律不动，因为正文里有"第 8 节""第 9 节"这类互相引用。
  - 逐条列出第 2.5 节的 8 条：条目号、结论（MUST / SHOULD）、VERIFY_AUDIT_MUSTS 中 "Handling" 行引号内的英文原文（逐字，不改写）、来源行号。
  - 本节标题下注明："披露文字为核对方拟稿；用户是否逐字采用，待确认。"审查方没有找到用户逐字采用的裁定记录。
  - v0.10 正文里已有内容相同或相近的说明的，在报告里逐条列出重叠处，不删正文。
- **A8 第 9 节"冻结前要完成的事"。**
  - 表头改为"状态（写 v0.11 时）"。
  - 每一行只按第 2.6 节的文件更新，并给出 file:line。核不到的写"未核"。
  - 承接清单第 7 条要求补的事项（T′、S′ 的取数接入跨种子包装与"每颗一次"的整合读取器，以及替身验证），按清单原意加成新行，状态写"未写"或"未派发"。
  - "时间戳推送"行按核到的写，核不到写"未核"；"用户裁定冻结"写"未做"。
- **A9 其他一律不动。** 起草中觉得还需要改的，写进报告的"建议"一节，不进正文。

## 4. 已知的待确认项

- **P1：** 披露附录的文字是否逐字采用（A7）。
- **P2：** v0.10 的推送状态与 nuPlan 进度里核不到的部分（A1）。
- **P3：** 承接清单与裁定或冻结文本不一致的地方（A2）。

起草中发现的其他待确认项，接着编号 P4 起。每项写清：要定的是什么、可选做法、各自的后果、是否与冻结规则冲突、相关 file:line。不写推荐。

## 5. 交付物（都放在 `out\`）

1. `WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_11.md`：完整的 v0.11。
2. `CHANGES_v0_10_to_v0_11.md`：
   - 逐处改动表（见第 3 节开头的要求）；
   - 末尾给出与 v0.10 的文本比较结果，证明表外的文字逐字未变。
3. `PENDING_ITEMS_v0_11.md`：待确认项。
4. `REPORT_CL366.md`：
   - A1–A9 → v0.11 位置的对照表，每条注明"已做"或"未能做及原因"；
   - 承接清单第 1–7 条的逐条覆盖情况；
   - 8 条披露的逐条覆盖情况；
   - 发现的问题；
   - 建议；
   - 全部输入文件重算的 SHA；
   - 前三个交付文件的 SHA。

交付前自查：
- A1–A9 每条都有落点；
- 英文句子与冻结文本逐字一致；
- 表外文字与 v0.10 逐字一致；
- 没有把 nuPlan 专属的裁定搬进来。

交付时在回复里用一个代码块给出四个文件的完整路径与 SHA，每个文件一行，路径与 SHA 在同一行。
