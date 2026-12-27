# 科研（11）原岗 · WOMD 四格已有字段只读清点 [C13][C1801]

Tier 1 - 将收益、动作号或候选误认成实际执行位移会使排期依据失真。只核有出处的字段，未证留缺 [C1801][C1808][C1810]。
Action: none
台北 2026-12-27 20:58。研究规范第 07 版，沿核对纪律。原负责人已明确同意现在代转只读清点。本单由统筹交科研（11）原承接岗，限 NDPNet、AutoBot、Wayformer、DenseTNT 四个 WOMD 格。已办格只补证据差额。不是设计放行，不涉及 MTR，不读私人判断件 [C13][C27][C1800][C1801]。

## 一　范围 [C1801][C1802]

先核本件、相邻回执、既有签收和理由有无矛盾。仅在本机查列，接办后直接完成交接。以本单明列的原交付字段节、正式程序的可核副本、表头定义与行政说明为限。用途清单只读第 30–33、43–54、160 行，原第五版第 32、100、103、159–169 行及已签补充 02 第九版第 37–52 行，邻件仅核身份。用途稿中提到可先计算的事项均不做。原稿、科学意见、私件不转 [C1802][C1803][C1804][C1805][C1806][C1807]。

原第 1 步只取表头、字段、出处与恢复路径，旧补位交接只取行政说明和软件依据。不得从引用跳开实物，不做目录检索，不看研究数字、研究汇总文件、逐窗、日志载荷、原始输入、真值、标签、封存判断或受限件。不得接站、取件、拟合、模拟、计算、改任务、登记或签署。此前 A6、A7 的停点继续有效，不补看旧错误目标、同名件或沿其他路径补查。权限、正式版本或原件不足，只报缺口，不要为补证另找入口 [C1808][C1809][C1810][C1811][C1812][C1813][C1814][C1815][C1816][C1817][C1818][C1819]。

## 二　交付要求 [C1801][C1802][C1804][C1806]

- 按格、按臂列 S、CG(F0)、N6、C(F0)、S_donor。分别标同一校准起点的实际执行位移、真门位、动作和参数所处状态，逐颗差异有证则列。状态限已存并核实、由既有输入可按原程序确定恢复、仅有汇总、缺列或证据未齐。逐项列最短出处及依赖。程序有分支但输入、版本、身份、顺序或原候选未证时不能升格。非零收益不能当真门位。独立 C(F0) 和 CG 自选参数只去门的 p_G 分列，门前赢家不从未执行序号倒取。两轴、方向、步长与尺度、阈值、折和速度组的依据与缺口可共用索引 [C17][C18][C19][C20][C21][C22][C23][C24][C25][C105][C1804][C1808]。
- 逐格核场景与有序键、动作物理编号、可替换支持、共同校准和七代表所需全菜单、原选、最近代表、重选与重新过门依据。区分原留存字段和获准后才能同次形成的量，尤其底、直接部分、组合与折外排除。只记是否能接及排期影响，不设计或计算新量。NDPNet 首颗身份接口与独立实证分开。不得引用别格实现替代 [C13098][C13152][C13044][C216][C507][C1802][C1806][C1810][C1812][C1814]。

## 三　交回 [C1800][C1801]

本机仅新建 T5 下 cl1329_keyan11/b2_1226/pc_fields_four_1227 及其 records。交结构清单、缺项原据及影响、前提与命令底单和有效相邻文证。只做纸面源核与行政文证，不新增验收试验。已办结或缺据处直报，交后停。不转数值或私件。统筹负责核收和统一答复 [C13][C27][C1800][C1801]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 按本轮明确点名核原定义，补充 02 用第九版，补充 03 第十版仅作查列用途 [C1802][C1804][C1806]。

```claims
C105 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C13044 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C13098 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C17 | sha | T5\cl1329_keyan11\b2_1226\b2_sec2_01.py | 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4
C18 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_WOMD_FOUR_FIELDS_20261227.json | 81e57fa9121a4758fbcda4570e678cd25a3470165367d641d64ac430564b553f
C1802 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.md | 3f840ce0e47efcffb85c73ddaa187c6d02b0dd4bd1080fc9e08a1a646b7c468e
C1803 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r10_THREE_TABLES.txt | 42980a9c0fa39502fdd3dbf72b5e51034113706cbc993eedc20db8c7cb1653bd
C1804 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C1805 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt | 8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c
C1806 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C1807 | sha | T5\cl_mainline_second_use_20261226\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.txt | e5cc1661b790058f460bb18bcc7f2a32d0affc3b4508a524e7f2dd8c91d48fd4
C1808 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C1809 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_STEP1_WOMD_R5_20261226.txt | 783bea99242a19a63297bb0ef17e00c8b006c40123beafb26b8bb33c33a2619b
C1810 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\FALLBACK_COLUMNS_HANDOFF_20261226.md | 7bf6445eae0e9946925370f1f0950eca45cb212d729bfe9849a7dd870025dd22
C1811 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\CLAIMS_FALLBACK_COLUMNS_HANDOFF_20261226.txt | b6b4ab10bfe2c4a1fb35a5757be04e6208ae675406c908f0a1100885a76c2574
C1812 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\HANDOFF_CUSTODY_PC_20261227.md | c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769
C1813 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\CLAIMS_HANDOFF_CUSTODY_PC_20261227.txt | f96e137f52463518117e43833dcfba41262bf57c5b570eba4d715921418ff37d
C1814 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\HANDOFF_NDP_FIRST_BINDING_PC_20261227.md | a3edc87c3987c263240ef1a98ee72253184fdb6ea88b756ebf00d1d543be3d5a
C1815 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\CLAIMS_HANDOFF_NDP_FIRST_BINDING_PC_20261227.txt | e090d231d3c02ac56d9c771284b45d4b3f29636c490f3f640ac4aecffed17ecc
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1817 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_CLOSE_CUSTODY_PC_20261227.txt | 2ad1e58f082c64b67cfc8de11421c87ae810a62750830d95941b4015104603a5
C1818 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NDP_FIRST_BINDING_PC_20261227.md | 20dd18416efa7cd12e81b108c5fd5ad0745f79500e36504f0c84a8dc24fc0560
C1819 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NDP_FIRST_BINDING_PC_20261227.txt | 467c938f56000bf3a449d9554b5e74ff4fb3ddbd5119a832e4adbd038fa14777
C19 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C20 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C21 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C22 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C23 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl243_core.py | ffe00148341ee8612e986268d5478116f0e4bbe630a3517702bbe8092921a8f6
C24 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C25 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C507 | sha | T5\cl1329_keyan11\b2_1226\pc_ndp_first_binding_1227\bind_first.py | a4b21e4be3baf5da7cf6de9cc6f429d89649d498b08190eccd8005db58c4627a
```
