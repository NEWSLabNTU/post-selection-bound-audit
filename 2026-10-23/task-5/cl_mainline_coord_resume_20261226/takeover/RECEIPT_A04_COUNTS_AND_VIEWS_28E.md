# 28E　对象数与车速交叉计数、模拟诊断增页核收 [C13][C680][C704]

Tier 1 - 漏计缺速、误算可换资格或混用各颗目标会改变范围与诊断。按第 07 版 research-core、research-analysis 和核对纪律 v4 分开核本机实现和原域前件 [C13][C27][C681][C1800]。
Action: none
台北 2026-12-28 13:14。已核收科研（11）的本机计数增量及条件登记。更新[五模型辅助实验总表 r6](AUX_BOARD_20261228_r6.html)，点「本轮更新」查看 A04、P12。未取得真实交叉计数，未启动原域模拟 [C702][C704][C705][C707][C709][C710][C712]。

## 一　受理与交接 [C680][C681][C685]

核对主线总表（二）转来的两项本人原答及上次六岗交接，未见矛盾。只派科研（11）补共用程序与登记，不重复派八格。已对照[28E 原单](DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md)、前次核收、两轮同岗记录和原验收顺序。科研（11）于台北 13:11:26 交齐。交接所列 41 项摘要、相邻回执及填时正文相符 [C13][C625][C660][C675][C676][C680][C681][C682][C688][C689][C699][C704][C705][C707][C708][C709]。

第零步前，原岗写入助手的模板和留证命令先后解析出错。首错据原岗留存文本，第二次有原命令、错误与退出。统筹按[工程处理单](ENGINEERING_RESUME_PC_WRITER_28E.md)改为检查路径后逐文件新增。原岗核两份派单和回执后才进入首次手例验收。未改原范围和预期 [C685][C686][C687][C689][C694][C695][C696][C699][C704][C724]。

## 二　A04 只收本机增量 [C690][C695][C704]

共用岗交[程序及使用条件](../../cl1329_keyan11/range_a04_28e/HANDOFF_COUNTS_28E.md)。全窗和实际可换窗分列。按截断前非自车对象数，取锚速 [0,0.5)、[0.5,5)、≥5 m/s，缺速另计，资格未知与确认不可换分开。WOMD 三粗档的两组旧计数取自同批原汇总。只在 >31 内分 32–44、45–64、≥65，细档合回父档后不再计入总数。nuPlan 仅开发集，按实际对象数，不套 WOMD 档。距离口径不变 [C570][C585][C650][C651][C658][C680][C690][C704]。

1. [事前计划](../../cl1329_keyan11/range_a04_28e/PLAN_A04_COUNTS_28E.md)先通过文证，原入口及核对进程均退出 0。15 个新手例共用五个 WOMD、三个 nuPlan 开发模型标识。用独立程序直接读样本常量，逐组取速度区间和资格，核原始输出与手表，未导入执行程序。资格互换、未知改为否和跨速界等单处错误均被识别。只证共用分支 [C690][C691][C692][C695][C696][C697][C698][C699][C723][C724]。
2. 任一速度列含缺速，三细档合回 >31，三粗档合回全体及可换边际。开发格对十个实际对象数独核。漏窗、重复计父档、错档和多带身份字段均拒。两域各七个反例。八份合成基准的原汇总规范字节与输入保持不变。见[独立核对](records/check_synthetic_e_e1.txt) [C691][C692][C695][C698][C704][C724]。

**各格可并行。** 原岗沿上次八格分工，在本格已有权限内核历史来源、原窗序、同批身份及完整合法菜单。已有完整计数优先核用。只有粗档无法反推细档，边际相等也不能证明同批。缺项单列，不新增实读，不以对象数替代资格 [C675][C680][C681][C690][C704][C710]。

## 三　P12 只登记 [C616][C680][C702]

[条件增页](../../cl1329_keyan11/range_a04_28e/CONDITIONAL_REGISTER_28E.md)与 28D 原登记并用。四种模拟分别用本格正式主视图 F0 造信号，NDPNet、DenseTNT 用 F0-29。每格同一世界同窗共用目标和原锚。沿原排折和最低三层、其余七层分组。只用本轮模拟示范。模仿降幅、戊/甲、丁和同权重 F−V 均逐颗与合并并列。合并核同景支持一致后先景内三颗等权，再按景分别归约分子、分母。分母非正只缺对应比值，不据此改正控或扣真实差额 [C181][C183][C185][C187][C616][C617][C680][C702][C703][C709]。

已核条文未见生成规则冲突。视图名称不能证明原矩阵宽度与列序。各格另有原域模拟许可时才随原批做，须核实际视图绑定、生成器、共同目标与原锚。若与已锁规则冲突，只将冲突处交科学裁定。MTR 独立。未开真实输入、真值、留出或受限件 [C683][C684][C689][C702][C704][C706][C709]。

## 四　总表、前提与扫描 [C710][C712][C713]

[总表核对](records/check_board_aux28_r6.txt)逐行比较前后两版，仅 A04、P12 变化。前 71 项已收 20 项、未结 51 项，另 12 行为主线跟踪。原有八格分工和其他行证据时间未变。离线核筛选，不含浏览器视觉验收 [C636][C710][C711][C712]。

**统筹自用工具两项更正。** 首次独核按显示文本比字典，原验收比较的是完整映射。原行的两键次序相反。另名版核唯一键、完整值及数组次序，同批原输出仅复核一次通过。保留[原输出](records/check_synthetic_e.txt)、[仅打印诊断](records/raw_fields_28e.txt)及[差异](records/parse_28e_e1.diff)。扫描首版解析第 31 行时报编码错误，原行可完整按 UTF-8 解码。仅将长行按元组拆行，保留[首错](records/scan_coord28e.txt)、[诊断](records/raw_scan_decode_28e.txt)、[差异](records/scan_parse_e1.diff)，对原记录重扫一次通过。两处均不改原验收，不重跑实验 [C692][C698][C700][C701][C714][C715][C720][C721][C722][C723][C724][C725][C726][C727][C728][C729][C1800]。

[本岗底单](records/scan_coord28e.jsonl)及[扫描输出](records/scan_coord28e_e1.txt)含截点前可见的 62 条命令、14 条文件变更。扫描词无命中，唯一非零是上述映射首错。各节前提见同段凭据。另核背景旧便条与旁支四格字段交接，原岗另附底单。补列会话接口、原答、同岗交接、并行静核、截点后的底单和扫描本身、诊断更正、核收正文、文证和本机计数账。未扫描解释器或绑定工具内部，无本轮站点命令 [C570][C680][C683][C685][C699][C706][C707][C709][C713][C714][C715][C725][C726][C727][C728][C729]。

SUPERSEDED-OK AUX_BOARD_20261228_r5.html 只作前版基准，本次采用 r6 [C636][C710]。
SUPERSEDED-OK check_synthetic_e.py 只作原解析首错依据 [C700][C723]。
SUPERSEDED-OK check_synthetic_e.txt 首错，依差异复核 [C701][C724]。
SUPERSEDED-OK scan_coord28e.py 旧版读入失败，另名仅拆行 [C714][C728]。
SUPERSEDED-OK scan_coord28e.txt 首次错误，另版记录为准 [C715][C729]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 主文与指定补件并用 [C185][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md 补充 01 并用 [C186][C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 仅补充 02 第九版 [C187]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本人与附页一并签定 [C181][C183][C188]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C186 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C188 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_r16_decisions_28.json | bc7068e34aa62d1fdfbd29c9e7fc2b2465c4d232e3100be91667532bed7aa41d
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C616 | sha | T5\cl1329_keyan11\range_a04_28d\CONDITIONAL_REGISTER_28D.md | 2af617c23992da218ebb11344f02f732b862c0cfe79ef5964b4b4f8306e8f819
C617 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_CONDITIONAL_REGISTER_28D.txt | b32b2efa9f7203ae065772d4def73a5f6adb2625ba133ffc0171b35fbeb90eeb
C625 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/completion_28d.json | e7542b6e2b1a44534d4e87fa4ec21a80103f3c7353b0a4ee426cab01583918e8
C636 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r5.html | ac54751ee8ea0179be1b28e951a94cc4b3765d7925a7bc3b3a2cf78fc49bf7f2
C650 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C651 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C658 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C660 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/completion_distance_28d.json | df1066a25fc91df67c41f4794465f7f1fd58578fe6db351493475cc03c908900
C675 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C676 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C680 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_28e.json | ba7a10376cba9fe000901bf6dd950619cbf56454c770175af843183f7c8d0d12
C681 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.md | bb0ef784a45d06cd6e2009f9cd1217809023ba74416f712afd366e682cc82b7f
C682 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_COUNTS_AND_VIEW_REGISTER_28E.txt | 74570f8737dd50f7b5297316418d0a5ba6ad38dd620e61bbb76a54946101e7a4
C683 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C684 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\CLAIMS_HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.txt | 39404c34845d77ace4414c72caef5e519cef1f2461586b5843adeffce66f5285
C685 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/pc_writer_stop_28e.json | 44c35529051714f1d610e9e32859b78860cf2870c2ea5b19527659dd41ef8391
C686 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_RESUME_PC_WRITER_28E.md | 5f2ff8816dde86efa6092f1a32fe1edb5ef3c8c5f3823fc43aed0c21287df98b
C687 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_RESUME_PC_WRITER_28E.txt | 5fce38619e110890914b9e141a2e1ef31f8936d0c084b3a9a8f95015da14da54
C688 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_predecessors_28e.py | d0573af4f31d24cf976dbf5eb77d2a4eb3f3f5cb664ad6294d7abfbf3b71a449
C689 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_predecessors_28e.txt | c1428878474b100aeaea9e33cf527e26fad35afdf5be77cf8969b1f9be7fccd1
C690 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C691 | sha | T5\cl1329_keyan11\range_a04_28e\cases_e.py | 593f7f659a15c10c107a370bc1b331130c4ef129fc5284b37dc907b51914e629
C692 | sha | T5\cl1329_keyan11\range_a04_28e\verify_e.py | 7eebce2ed6ffd903fae3ea37eb87a4442efc3b0a70b101928375587fe1071d2d
C694 | sha | T5\cl1329_keyan11\range_a04_28e\records\writer_change_e.txt | f14fff4db43502906523871a26ffd78da7ec61b2505ef726a7bbfcb7cf73bcbb
C695 | sha | T5\cl1329_keyan11\range_a04_28e\PLAN_A04_COUNTS_28E.md | e859fca9943a5ecfc36a63b5d753433cf26f418e9e66c87f3069d46d8fabf5ea
C696 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_PLAN_A04_COUNTS_28E.txt | 7dc4155a8628cd3322678f951817966a07693b29a55b2bc14f903f4df971a5bb
C697 | sha | T5\cl1329_keyan11\range_a04_28e\run_e.py | 58abba93a28f12fc33166cb3dacf97e19908bbd50bbee7a63ee8677b02687f9a
C698 | sha | T5\cl1329_keyan11\range_a04_28e\records\run_e.txt | 11dbaba0f340a20f6a538d42ef4dd68630556b80592505fe336ba0ab5c781a49
C699 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/steps_28e.json | 4e68745616484b318bfd5920829056068897a74eda97830e4d670b96a812c666
C700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_synthetic_e.py | b434183307a939dec407c4ddc3be262f2f0392957208d53eed8ecb962aca7652
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_synthetic_e.txt | 20865b6075b08a1b03667bb80fe0e9cec10b6c00d3b2c16d4c915eac3986bbf9
C702 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C703 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_CONDITIONAL_REGISTER_28E.txt | 3317776fca300010a95ddb9c623a09b99d5007520d05a6647d2f2eac87c858dd
C704 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C705 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C706 | sha | T5\cl1329_keyan11\range_a04_28e\records\audit_e.txt | 31063a6e7864edcfd5c66a1eb32e522ce992199f3ef84eebe5f2db4a3fcf8ac1
C707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/received_28e.json | abb59dccf637e35321fb59c0d13ef8e43583dc6f4e15b8841c3f58734b679262
C708 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_receipt_e.py | e0aeb80fa455f7d8187a9cca160a16c975faebeeb043458a0b8159c29d02c4f2
C709 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_receipt_e.txt | 9eeb3265f35a6198e45e4f81623466cf93ed1a09aabf1d8fb004eb7faaffd188
C710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r6.html | 21bb498cabdcbab2879bcd206fb46799623d30378ba6a9f52229531bc37bbe37
C711 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_board_aux28_r6.py | 81f48adb1e281aa00268d4aec36246c6d206411019357adb566d234610605146
C712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_board_aux28_r6.txt | 2c53ce195d4585f22f07f633bf0bd4eb3f467e7328b1e22641aace63e9fd04d3
C713 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/scan_coord28e.jsonl | 53a3576fc9fb872d8ffacd822dfe661cba69511ac240a0e95343688dd06e978b
C714 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord28e.py | 98f3fce59d6fc7ee3412598c39eff80014276e37d9a7d44519c8efd4c987e4cf
C715 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord28e.txt | 8ee54a4cfc670b8f2701440ce76c8693786e56a98e7b3190abb2d00bf3f31b96
C720 | sha | T5\cl_mainline_coord_resume_20261226\takeover\print_raw_fields_28e.py | 6661a78b346363acf8c376e0340433a5f77aeca6f0f22869234e38c16664fd93
C721 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\raw_fields_28e.txt | ee5d8aa34a62e348bd5bc68abb2e242dd25cbee6d96ca286f93bdf7e7b2d07bc
C722 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/parse_28e_e1.diff | 6fd063e81e1c2ad55445c656eed63bc2d745fe4381a7321ec6f95cd4dfc6f532
C723 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_synthetic_e_e1.py | 35e0468b2ee5d40a36c61aca9432adb71b066f78ee5c05cedfc501e0347c02d2
C724 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_synthetic_e_e1.txt | 99f72dee07b4802c3ef31b8bd1371cb1af4c1df6b93e4a45af41dabae6d5db5a
C725 | sha | T5\cl_mainline_coord_resume_20261226\takeover\diag_scan_source_e.py | 5ce3524048c4df6460e438affe5e2e65ae9439b4bc9777a628dcb35d33cbd56a
C726 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\raw_scan_decode_28e.txt | f8b369621d737d6fa2be833a053d984ad362f889d032150602d49fd6bf860e3d
C727 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/scan_parse_e1.diff | 470b6aa22f442ffd83ce86ad9e0223bdcc1f1ec6c47606e7b116b8f4eae7081f
C728 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord28e_e1.py | d2ddd236a679e4bd246948d639dfe48049a438791fa9677a3340e2a6d4acca8e
C729 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord28e_e1.txt | 349f4e10f319f452faa1053e1a3452376833ead53c4f9f5c415b63b3b9b10052
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
