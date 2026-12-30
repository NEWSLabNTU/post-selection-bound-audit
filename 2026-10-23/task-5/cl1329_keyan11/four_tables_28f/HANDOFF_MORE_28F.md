# 28F　表二共同对象细档及表一、三、四本机交接 [C701][C734]

Tier 1 - 对象池缺员、错折或按三份独立样本合并会改变对照。先核物理池和独立层证，再按同抽重算，保留缺项 [C61][C63][C64][C68]。
Action: none

## 0　结论与范围 [C27][C41][C43][C1800]

三格本机补表程序已按新手例通过四项验收。表二总体已另交，保留原件与原回执。本件与其合读。第 07 版两技能、纪律 v4、派发、相邻回执及其填时后绑定和末行 PASS、原答及两批交接已核。原批先取四格交集，现按本次独立裁定只取三格。原计数单、Wayformer 条件四和原有停点不动。未见与派发理由相反的原证。未接站，未开实物，无任何真实统计结论 [C58][C59][C60][C701][C702][C716][C717][C730][C731][C734][C735][C736][C737][C738][C739]。

## 1　计算程序与接法 [C47][C61]

- extensions.py 第 193–220 行。总体沿 C58 独立交。若同批已获原域放行，可在一次受托调用内迭代 joint，首次产出总体，再用同一份已核菜单归约分档并交其余表。不得因等第二件阻塞总体。若只获总体，则只调 overall。additional 是同一套内存参数的补表入口，仅在已有合规输入时使用。不能拿已交总体反推分档，不能为补表擅自重读。各出口为规范汇总字节，原域负责独占落件与核回。无文件读入器或现场启动器 [C47][C58][C61][C701]。
- 表二细档。对共同可换窗按同一截断前去自车对象数取 32–44、45–64、≥65。每档在原全序套掩码，用同一抽号与原总体内核。毫米、占本格 E 比、六个方向的模型差、等量两侧与差、菜单长短关系、缺抽处理均沿总体。三细档合成 >31，不假定能覆盖所有共同窗。总体仍按完整三格交集，不附加下限 [C47][C58][C61][C734]。
- 表一。按键核自车、去自车的原池、在列和槽外的唯一性、无交集及并集相等。三格原池须逐键同成员，同数不够。逐格核实际合法对与资格，并与总体的有序菜单逐条相合。单表 table1 可独立接含未知的证据。确认一格不可换则共同不可换，其余有未知则共同未知。未知不入共同可换。全体、实际可换、不可换、未知分别列，物理速度按 0.5、5 米每秒向上归档，缺速另列。前三行对象档分全体，后面三行只细分第三行，不能六行相加。十层乘对象档只计共同可换。公共池无证则此表及依赖对象档的部分留缺，不从预算或菜单长度代填 [C61][C690][C704][C734]。
- 表三、四。各格每颗在同一尺度取 S、CG(F0)、N6，逐窗只均通过的颗，做 S 减两对照。在共同可换且对象数大于 31 的全部细档上固定目标速度权重，中档参与定权。每层作 ≥65 减 32–44，按权重合并。十层与物理三档各用自身的固定构成。每抽保留原场景重复数，按层重算两端均值与分格差，再在同抽内等权均三格，最后取名义配对 95% 带。十层合并下端严格大于零且物理合并点同为正，才可描述相应对照在三个已训系统上平均优势在高对象档更大。仅事后描述，不改登记主读，不推因果 [C47][C61][C216][C734]。
- 缺层证、缺臂、空目标、物理目标窗缺速均显式区分。正权层缺一端则列层号及两端支持，不删层或重分权。点可定而某抽失去支持，记缺抽数，带留空。主读缺带或物理点缺失，判读留空。只有表一可以在共同资格尚未全证时单列未知，不能把这个部分交接充作其他表的支持 [C47][C61][C64][C734]。

## 2　验收计划与直接结果 [C62][C63][C64][C65][C66][C67][C68]

计划与验收件先定，文证通过后只跑本次新造十二窗、三抽。run_more.py 前后核 27 件和原递推。records/run_more.txt 第 33–186 行核细档三格六列、双单位与六向等量及关系，第 187–201 行核物理池、计数、资格未知、错层源与错折，第 202–234 行核两套权重、分格点带、臂尺度及缺项，第 235–250 行核同抽等权、方向、零下端和缺抽。四项 PASS，子程序与入口实退 0。错误交接只改一处按规范字节拒，正确统计另与定稿手算对照。未执行真实抽表、原域收发和登记生产高度的入口。总体旧例未复跑 [C47][C61][C62][C63][C64][C65][C66][C67][C68][C71]。

## 3　真实前件及原岗 [C58][C701][C734]

总体最先可接的材料与未证项见 C58 第三节，仍由统筹分别接三格原出具和独立接收岗。需独立有序键、原折、逐颗门、原版产品与物理合法替换到评分的逐项映射、原场景抽表及同号凭据。绝不重开原三颗动作身份表。以下是补表另需的部分 [C17][C58][C730][C739]。

|对象 [C701]|最短定义及现缺 [C61]|
|---|---|
|共同池和原锚速 [C614][C590]|AutoBot 需原池全名单、各槽与候选映射。NDPNet 需去自车 slots 与 outside 合回原排序全集。见 C614 第 24–25 行。Wayformer 需已准 P5X 真实同源有序槽和候选、原历史窗及有效位，沿 C590 第 16、30–34 行。三格原岗还需核同一身份编码、实际完整合法对及同一锚速原列，不能按计数相等或只看锚时有效对象认定同池。未证则保留缺项 [C590][C614][C690][C704]|
|共同十层 [C730]|NDPNet 原岗按 C730 第 705–715 行原定义出具同批键、原外折及层号 0 至 9 的独立已核投影。切点来自该格原可换窗中外折以外样本，落点相等归上层。三格共用此层。不能改用三格交集拟切点，不能重建 Wayformer 层。代码只核投影声明、键、折和范围，层源签收另需核实 [C61][C730][C737][C739]|
|原臂投影 [C216][C13152]|按 C216 第 6 行、C13152 第 149–244 行核映射。AutoBot 取 S_F0_total_mm、CG_F0_total_mm、N6_F0_total_mm。NDPNet 取 F0-29 的 S、other_totals 中 CG 对应的 F0 总量及 N6。Wayformer 取原增量矩阵零基列 2、1、12。前两格同基线总量相减，后一格同基线增量相减，无须再次扣校准。各岗仍须补同批原版、折序、原门、单位和已准最小投影签收。这里只引用原列定义，不调旧整件装入函数 [C61][C216][C730][C13152]|

原域应把池、层、臂投影和分组临时内存另计在总体预算上，按真实规模核峰值、时限和并行占用。若能同批交，原统计保管岗按原保护级分开核回总体与追加件。只有经独立核回的部分可收，原号中断保全原输出，不能凭首件成功采纳后件或另发。真实接口、范围清单、守卫、资源、独占与放行仍需统筹接续。域外只回行政状态，不交逐窗、身份或受限指纹 [C47][C58][C61][C701][C734]。

## 前提底单和命令扫描 [C69][C70][C71]

records/calls_more.json 为本轮 Codex 可见实际模板和参数的调用底单，沿首交记录续记。records/audit_more.txt 原样附工具、背景、前提与所支撑节号、命令和外调点。扫描未覆盖系统和库内部、动态命令或其他会话。手工补工具 audit_more.py、其输出、本文、相邻回执和 records/gate_more.txt。本机手例所需件齐，服务器命令和服务器观测均无。现场缺证仅列上节，未追加查件 [C41][C43][C46][C58][C69][C70][C71][C1800]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.md | 4d069a5968a7f58de35e1a18e2ab23591366c299b9ca9fceac78a2e455330bb3
C702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_WOMD_THREE_TABLE2_FIRST_28F.txt | 14eb84908ab5e3e63e2369c026f2e23fbdef8b3ae21fe254de55abadef12c05f
C730 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C731 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_28f.json | 947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b
C735 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C736 | sha | T5\cl1329_keyan11\b2_1226\deliv\CLAIMS_B2_BATCH2_K115_FSTAT_ITEM4A_20261226_2.txt | 7ad69fa6ba0804949300869ff297667c958e920cd9dd7b00b0b5884437ae736f
C737 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C738 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C739 | sha | T5\cl1329_keyan11\b2_1226\pc_fields_four_1227\HANDOFF_WOMD_FOUR_FIELDS_PC_20261227.md | 23da35626dcd41920df14ec2052b0f61e5c3b3fa3c02339c3fe3b5dffd61f358
C17 | sha | T5\cl1329_keyan11\b2_1226\b2_sec2_01.py | 91014508b0067aa1f3616b367db0b20c947aeaab8a25c98002dc0655bc3923b4
C216 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_folds_1226\fallback.py | 409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C590 | sha | T5\cl1328_wf_origin\range_a04_28d\HANDOFF_A04_WF_WOMD_28D.md | 936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C690 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C704 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C716 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C41 | sha | T5\cl1329_keyan11\four_tables_28f\records\start_f.txt | 886eed552eb337c2dfc7fc3c8a1257d41c19c25a2148ae659ff4089c691c1d26
C43 | sha | T5\cl1329_keyan11\four_tables_28f\records\sources_f.txt | 9149f2ae6b49ea955b3022371ad26a64497d5330e7fcb04ac9a529db711cacb1
C46 | sha | T5\cl1329_keyan11\four_tables_28f\gate_f.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C47 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C58 | sha | T5\cl1329_keyan11\four_tables_28f\HANDOFF_T2_28F.md | e29a265e078c0d4a2b501471d2a59caabcce8fee6d0fc1efa7918b3cec8ed4c1
C59 | sha | T5\cl1329_keyan11\four_tables_28f\CLAIMS_HANDOFF_T2_28F.txt | d05c6e7f80fdf99183d72a702a50dafaaa3102ede16c2937caf80ef161577f0c
C60 | sha | T5\cl1329_keyan11\four_tables_28f\records\gate_t2.txt | 2c33cf3282aade9e8d70d17dae86f0be86724dd3a6c7445d0f4a2cbe56814d90
C61 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C62 | sha | T5\cl1329_keyan11\four_tables_28f\more_hand.py | 827e6e7e59a02d1f651ddd47040da8762d7e4757ed0b1c1ab6d3051f69f284e7
C63 | sha | T5\cl1329_keyan11\four_tables_28f\check_more.py | 8dd5063f6393b44867818031d28ef282fd7b23ecd731e78afd4132f39b8b94b6
C64 | sha | T5\cl1329_keyan11\four_tables_28f\PLAN_MORE_28F.md | 2504c876fe8f8da95c9bd834f568fc3c74f3152bac3c21eb7d61f020262d4f97
C65 | sha | T5\cl1329_keyan11\four_tables_28f\CLAIMS_PLAN_MORE_28F.txt | 490ea49077af14629138eae5b98e36710ca227dbc4abc2d85e83d3ccd95ac0b7
C66 | sha | T5\cl1329_keyan11\four_tables_28f\records\gate_plan_more.txt | 717098ea036145b0a3026b1f07580eb98c5b314293e31ef43e62dc438d09a2fd
C67 | sha | T5\cl1329_keyan11\four_tables_28f\run_more.py | 2e7b9e6f89da39a46966b75802d674b711b61d6cd239c83ec1bfc179e55f44f2
C68 | sha | T5\cl1329_keyan11\four_tables_28f\records\run_more.txt | 4d43d77c240eaf0d37c222627ed9f52499cfa219d7c4e415faed701ab9fbd2fa
C69 | sha | T5\cl1329_keyan11\four_tables_28f\records\calls_more.json | a9316b8d9ae23295bdc218be101264642163f6c70ef77c9cee65436d2d578029
C70 | sha | T5\cl1329_keyan11\four_tables_28f\audit_more.py | cc873de13bed871d7e38451a041644d53cb22255c726ca41f0308d07cf32fe08
C71 | sha | T5\cl1329_keyan11\four_tables_28f\records\audit_more.txt | 95755614caa63581277ceb7de2ba8633bb93ec0d10299b2ed0ab9f00180c6d04
```
