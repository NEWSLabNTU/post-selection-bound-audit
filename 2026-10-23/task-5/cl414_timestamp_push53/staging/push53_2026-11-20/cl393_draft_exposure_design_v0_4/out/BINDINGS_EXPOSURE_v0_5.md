# nuPlan 暴露设计 v0.5 来源绑定

派发书与用户给值比对。开工前按派发逐一重算九份指定输入，全部匹配。表内 SHA-256 均以完整文件字节计算，行号从 1 起。文件身份与研究结果的现场验收分开记录。

## 本轮派发、九份绑定输入与交付正文

| 简名 | 完整路径 | SHA-256 | 行号 | 用途 |
|---|---|---|---|---|
| 派发398 | `D:\Codex\2026-10-23\task-5\cl398_gate_three_reviews\DISPATCH_CODEX_REVISE_EXPOSURE_DESIGN_v0_5.md` | `4c429e79aa9ca4cafb920339d89af5315df0b6368fc64f8981b53105e8cbe6a5` | 3–16,19–55 | 用户给定的本轮范围、冲突与待确认处理、12 项改动、交付物 |
| D04 | `D:\Codex\2026-10-23\task-5\cl393_draft_exposure_design_v0_4\out\EXPOSURE_TEST_DESIGN_v0_4_DRAFT.md` | `a052139053bfbb07479e8c08bf7c50920210b16d8eab53a2269f7a45e94afb3a` | 1–219 | 修订底本与改动表的旧行号 |
| 本轮复审 | `D:\Codex\2026-10-23\task-5\cl395_reviews_three_drafts\REVIEW_EXPOSURE_DESIGN_v0_4.md` | `8e7f9c3d75eec503d1bb7feb336a3f41981557ce45f24ccc174a9617ea4ffdcd` | 3–29,58–108,110–114 | 九条 MUST、三条 SHOULD、分支与执行顺序复核 |
| 派发 | `D:\Codex\2026-10-23\task-5\cl393_draft_exposure_design_v0_4\DISPATCH_CODEX_DRAFT_EXPOSURE_DESIGN_v0_4.md` | `0770b855b6f6ff2e8aaf67d6a3eb778509fc615b526e2ea01a79b88de9ecdb7e` | 6–20,24–38,40–88 | 核对原始边界与 10:47 裁定要求 |
| 留出稿 | `D:\Codex\2026-10-23\task-5\cl365_draft_heldout_registration_v0_2\out\HELDOUT_ROUND2_REGISTRATION_v0_4_DRAFT.md` | `0a1e78010ffff288cc9a595448cb7062c366516aebeb0ec79dd20ec985509f29` | 25,74,116–120,132,140,181,247,257,267–269 | 仅为留出登记的草稿引用；独立冻结、终拟合封存、校准背景行、稀疏单位和 Q9 接口 |
| 本轮把关 | `D:\Codex\2026-10-23\task-5\cl398_gate_three_reviews\GATE_RECORD_THREE_REVIEWS_2026-11-20.md` | `84e4029c9dc2fb54d7955372d51b611971c616d7948d5c67dc812bafcfd02269` | 13–15,27,32,38–51,70–72,84 | 本轮逐条处置与跨稿接口 |
| 问项 | `D:\Codex\2026-10-23\task-5\cl398_gate_three_reviews\QUESTIONS_FOR_LEAD_2026-11-20_1204.md` | `07486342044f709265206f614b607b368f7fc151e6183b65b8e8cc38507c03d6` | 3,17–28 | Q5b、Q6、Q7、Q8 建议及 Q9 文档归属 |
| 11:36 | `D:\Codex\2026-10-23\task-5\cl396_rulings_six_items_and_gate_cl250_seed3\RULINGS_2026-11-20_1136_six_items.md` | `5e3a161a4e0c3e12dfac4d987f6c383582c2e966bcd00c1e952d0e6b7a2b1c5b` | 5–14,18–23,29–32,38–39 | 既定端点、盲态标志、PCG64、整数种子及第 7 型分位数 |
| 裁定 | `D:\Codex\2026-10-23\task-5\cl390_rulings_rounds_29_31\RULINGS_2026-11-20_1047_rounds_29_31.md` | `09d7a48693e3f3f36f1e523a821b65384c2ea60a027146b590374d5fd843de23` | 5–14,30–42,54,59–63 | 原数值规则、层的范围和封存次序 |
| 草稿把关 | `D:\Codex\2026-10-23\task-5\cl395_reviews_three_drafts\GATE_RECORD_THREE_DRAFTS_2026-11-20.md` | `57ed4436ed077ebe8ff2e7ba9e4fb4a29d2fa802e2ead45a433d8e9dfbd5a747` | 31,35,37–52,77 | v0.4 的门、分块、保护及 E1/E2 在 11:36 之前的状态 |
| 原绑定表 | `D:\Codex\2026-10-23\task-5\cl393_draft_exposure_design_v0_4\out\BINDINGS_EXPOSURE_v0_4.md` | `16a53caad0ac0019c9cf26a1860043d9ac3dba39985549f811a7ff9bcfafb6b7` | 5–51 | v0.4 来源的完整文件及引用定位，以下续表承接其旧简名 |
| D05 | `D:\Codex\2026-10-23\task-5\cl393_draft_exposure_design_v0_4\out\EXPOSURE_TEST_DESIGN_v0_5_DRAFT.md` | `1ed4030f6e41450abf89c520fc8978763d4d595e9a031c0e7cdce90a7bfd40ab` | 1–264 | 本轮设计正文；改动表、待确认清单与回报按此文件定位 |

## 本轮另行打开的原文

| 简名 | 完整路径 | SHA-256 | 行号 | 用途 |
|---|---|---|---|---|
| cl149_gate.py | `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\cl149_gate.py` | `3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8` | 264–269 | F3 的完整分数文件和标准输出 |
| scoring.py | `D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\tools\cl131\scoring.py` | `3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231` | 28, 119–129, 159–179, 193–194 | T6、可写输出目录、全量评分的输出和标准输出 |
| ego_scorer.py | `D:\Codex\2026-10-23\task-5\cl100_f3_scorer\ego_scorer.py` | `2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5` | 174–183, 232–248 | 门对象内的均值、上界、通过条件与分组汇总 |
| Stage2 | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` | 79–81, 218–225, 369–370, 377–383, 438–440 | F3、四情形、无标签检查、B10 对照失败与扰动差异的不同处置 |
| F30 | `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND30.md` | `88307c53c8386388eff638a228a6ffc3095158f550c4bf4f5b0a842e49bded3d` | 76–85, 125–136, 153–161, 238–243, 272–278 | 城市子集、重抽、a_s 与种子对、T2 可选百分比、四模型共同支持 |
| CL173 | `D:\Codex\2026-10-23\task-5\cl173_label_converter\REPORT_CL173.md` | `b14fbb8e5fa46828bf47d9d2d28159cb8bcfff3f7d7ee48980e7297289354f9a` | 29–37, 113–116 | 每臂标签切片输入及身份、正式组装器限制、同臂合法动作核对 |
| SPEC253 | `D:\Codex\2026-10-23\task-5\cl253_swap_information_final_and_cg_f1\SPEC_CL253_v1_1.md` | `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154` | 11–13 | 冻结 C-med 基线及修正臂的增量定义 |

## v0.4 沿用的引文

以下行号为 D04 原绑定表中的引用范围。派发、裁定和 D04 已在第一表列出；Stage2、F30、CL173 在上一表另列这次直接核查的段落。原绑定表所列 28 个文件身份（含 D04）在此次修订中亦逐个重算匹配。表内历史 SHA 和安全键说明是文稿依据，不表示已经核验运行环境或数据。

| 文中简名 | 完整路径 | SHA-256 | 原稿所用行号 | 所支持内容 |
|---|---|---|---|---|
| D03 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_3_DRAFT.md` | `79ed18c0216391b0c2e91aa7945a53824efe3a5dff39c17b58a61ea423ab3493` | 1–7, 9–166 | 修订起点，旧稿位置与当时披露 |
| 复审 | `D:\Codex\2026-10-23\task-5\cl367_review_exposure_test_design_v0_3\out\REVIEW_EXPOSURE_TEST_DESIGN_v0_3.md` | `8d4c31ee4a56d440ae56f42ea8fdda2bd941a2d58fe3f1d8fb3692a24f70bbf9` | 3–7, 11–48, 50–63, 65–118, 120–143, 145–165, 169–179, 181, 192–193, 198–200, 203–204 | 意见等级、代数、解封次序、历史计数、P1–P7 及历史输入的比对散列 |
| 把关 | `D:\Codex\2026-10-23\task-5\cl369_gate_cl367_review\GATE_RECORD_CL367_REVIEW.md` | `40f2f6c9451105b99f95fe601e1fc7aed9f204f115194ea008bd13b7892fa87f` | 7–16, 25–38, 42–44 | 复审已通过把关，N1 的准确出处 |
| 读后 | `D:\Codex\2026-10-23\task-5\cl389_reading_rounds_29_31\READING_ROUNDS_29_31.md` | `6d02433045af209aebec1ef83af1250ef3cbc324091f3a53aee282868ed0b575` | 5–7, 52, 56, 61–76, 96–97 | 裁定所指建议栏，含 O14、D1–D8 及 T1–T4 |
| F30 | `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND30.md` | `88307c53c8386388eff638a228a6ffc3095158f550c4bf4f5b0a842e49bded3d` | 17–24, 43–57, 59, 76–85, 100–113, 125–136, 153–161, 171–174, 193, 213–221, 238–243, 263–290, 292, 302–310 | 仅取派发点名的规则；D1 与 D8 的分歧按裁定覆盖 |
| C30 | `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\response_codex\RESPONSE_ROUND30.md` | `36d0ec111620d2ad0f0ff931da73e8301257c1802d5b80419819fb910a0f12e8` | 16, 124 | 两个留出增量及原生 J、H；层侧显示、未知与三系统处理 |
| F29 | `D:\Codex\2026-10-23\task-5\cl387_external_view_rounds_29_31\response_fable52\RESPONSE_ROUND29.md` | `48d9240e7c61cb718c8a9a84a8edef97e22b969bb5215034ff9e6ea743e8c92e` | 534–536 | 只提取 527–539 行供核对，仅采用 534–536 的单一单位侧规则 |
| Stage2 | `D:\Codex\2026-10-23\task-5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md` | `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd` | 70–82, 94, 104–107, 111–127, 133–143, 170–173, 212–225, 228, 234–241, 247–248, 269–271, 361–365, 368–383, 424–430, 438–440 | 冻结的聚合、F3、数值与动作、带、接受范围及 7b 前提 |
| Policy | `D:\Codex\2026-10-23\task-5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md` | `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de` | 13–15, 37–43, 48–59, 61–65, 156–164, 174–177, 207–209, 213–215 | 冻结的输入、标签及折表、三级汇总和 7b 封存 |
| R2356 | `D:\Codex\2026-10-23\task-5\cl234_prereg_drafts_before_cl231_results\RULINGS_2026-11-16_2356_four_followups.md` | `4871d7831ed9d45accd79e6418c5ca43150ad940b34a576434d47564559e3e97` | 15 | 起始科学问题 |
| R0021 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0016_0021_noise_controls_and_retraining.md` | `9aaf5a8fc34fb28dee02851b314649e9b58f23a848d5336ea73965a4fb4416cb` | 5–8, 14–24, 28–31 | 两项噪声对照另案；重训与保护正式件 |
| R0026 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0026_four_layers_and_backup.md` | `5cab3cf3aebef0983cd6eb8a64cbb273f836d627b7cb43017dab4c0968a801be` | 6–22 | 四层和备份的初始授权 |
| R0031 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0031_backup_repo_and_three_items.md` | `214f5f6feff3730ebff3497a46e763634586445824c8879e6d4030237e1a393d` | 3–10 | 三项确认及中间件备份 |
| R0036 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\RULINGS_2026-11-17_0036_checkpoint_repo.md` | `9ec613637333e66667f9a7eea390c7fc6534d35d0ff487c01ee3d20b422212f6` | 3–6 | 专用私库取代原拟登记仓库 |
| R0940 | `D:\Codex\2026-10-23\task-5\cl238_post_policy_rulings_and_B\RULINGS_2026-11-17_0940_external_round11_layer3_confirmation.md` | `0c8ab8058869c78ce38eddbfd63489e66385c0ac5fdc2cd2e7f49f9518f193ff` | 4, 9–10 | 第三层可选，留出在 dev 后评一次 |
| R1040 | `D:\Codex\2026-10-23\task-5\cl240_placebo_truth_and_round2\RULINGS_2026-11-17_1037_1040_round2_start.md` | `3c50351bcd94a32392f76edf9bee76a12f9d48a84130b52dfb1b9c120d362533` | 15–17 | 第二轮策略与安慰剂真值核对的起点 |
| R2152 | `D:\Codex\2026-10-23\task-5\cl265_womd_addendum04\RULINGS_2026-11-18_2152_endpoints_after_cl290.md` | `270ede6a291824db251debd28a9ce030622917c1c840eb35423a59e60956c5d4` | 15–19 | dev 关闭、主次终点、已见结果及描述臂范围 |
| R1546 | `D:\Codex\2026-10-23\task-5\cl336_rulings_rounds25_26\RULINGS_2026-11-19_1546_rounds25_26_and_nuplan_pending.md` | `0dff0c85c01dbeba53f2a5a2f9971a37da2dd9455f6db3669e4cdc63d7578f3e` | 23–28, 45–51 | 三个全集对比与原四参数、dev 安排与重训排程 |
| D02 | `D:\Codex\2026-10-23\task-5\cl236_followup_registration_drafts\EXPOSURE_TEST_DESIGN_v0_2_DRAFT.md` | `fe0b8b9e11bf758a95af375be5bfc57bfc1c570a1121375002a607be9a901297` | 75 | 七编号及 3 个未认证日的原始措辞 |
| REPORT_CL135.md | `D:\Codex\2026-10-23\task-5\cl135_seed2_formal_labelfree\REPORT_CL135.md` | `0f5ac15aa2dfee736d65f3f20d948a76fdbc5445ab0cfb9ba13969dd08a5d974` | 219 | 账本固定批大小 128（N1 的直接出处） |
| CL237 | `D:\Codex\2026-10-23\task-5\cl237_checkpoint_backup\REPORT_CL237.md` | `cbc98d511c543afb364e5802f98e953f4555a280f99d240eea415ef6488fdc44` | 5, 9–28, 47–55, 61–69 | 三地逐文件 SHA／字节、路径、只读状态、回执和提交 |
| CL149 | `D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\REPORT_CL149.md` | `64de5d732b754d70a4fa7900e7940aed835167f33509d0e32ae34044cbf9b639` | 14–21, 91–107 | F3 门、配对重抽和门用途的历史核验 |
| CL151 | `D:\Codex\2026-10-23\task-5\cl151_seed2_dev_scoring\REPORT_CL151.md` | `94d77ab9f065f38fdec9d0881fa837686654a753d7c290fb15b29efcd4061f36` | 42–55 | 冻结打分入口、副本与评分用途 |
| CL165 | `D:\Codex\2026-10-23\task-5\cl165_seed3_formal_labelfree\REPORT_CL165.md` | `0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc` | 34–43 | 缓存、工具包及补充 T3 的绑定 |
| CL173 | `D:\Codex\2026-10-23\task-5\cl173_label_converter\REPORT_CL173.md` | `b14fbb8e5fa46828bf47d9d2d28159cb8bcfff3f7d7ee48980e7297289354f9a` | 33–50, 113–115 | 标签组装、行序、来源、H 与合法删除核对容差 |
