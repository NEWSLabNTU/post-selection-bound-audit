# 28F　共同对象细档与表一、三、四事前计划 [C701][C702][C734]

Tier 1 - 对象池、外折层号或重抽错位会改变三格配对。用新造对象池、固定抽号与手算档差分别验证 [C61][C62][C63]。
Action: none

## 0　范围与前提 [C27][C41][C43][C1800]

第 07 版两技能、v4、原单正文与回执、填时后摘要、末行 PASS、原答及旧两批文证已核。总体已有独立原件与回执。本次只用三格新造内存，不重跑先前验收。旧入口、真实材料、旧停点不动。沿旧计数分档和真实资格定义，本单增加三格同池核对和共同可换窗的外折层。已核原文未见相反裁示 [C58][C59][C60][C690][C704][C716][C717][C730][C731][C734][C735][C736][C737][C738][C739]。

## 1　新手例和独立预期 [C47][C61][C62][C63]

对象数依次 0、14、15、31、32、44、45、64、65、66、67、68。前四窗无共同可换。模拟对象先分在列和槽外，再明列合法有序物理对和资格。共同对象数按截断前池计。锚速含端点和缺失，十层凭据随外折独立给定。手例三次抽号一次全序、一次把高档低速三窗全部抽第一窗、一次全抽末窗。未过门的臂含干扰值。各窗原生误差均为 10 毫米，细档所有合法替换分别改善 1、2、3 毫米。手例抽号及三颗过门位固定在 C62，非真实计数或抽表 [C47][C61][C62][C63][C734]。

共同三细档中低速六窗、高速两窗。十层在此例分别落第 0 和 9 层，物理中档无权重。高对象档低速三窗 S 减 CG(F0) 在三格分别为 (2,4,6)、(6,4,2)、(5,5,5)，高速一窗均为 −1。低对象档两层对照均零。中间对象档不参与两端差，但占两窗权重。故各格点为 2.75、2.75、3.5。首格三抽为 2.75、1.25、4.25，第二格对调末两抽，第三格固定。分位按线性插值，前两格带均为 [1.325,4.175]，同抽等权每次为 3。S 减 N6 各格高档两层取 1、−3，低档均零，合并点和两端为零。上述均为手算预期，单位毫米 [C62][C63][C216][C734]。

## 2　验收计划 [C61][C62][C63]

每行脚本均为 check_more.py，路径和 SHA-256 见 C63。新件与总体共用 C47 内核。数值绝对误差不超过 1e−9，序、标志、字段和交接字节精确。反例每次只改一个字段。未知、缺支持与缺抽按指定留缺，不能把缺失填零 [C47][C61][C62][C63][C701]。

|性质与脚本 [C63]|必须通过及依据 [C734]|必须检出的单错 [C63]|
|---|---|---|
|1 表二细档 [C47][C63]|三档共同数 2、2、4。核每格六列毫米和比例的点带、六个有向对的等量和长短，菜单长短关系在 45 处变化 [C61][C62][C730]|仅改首档窗数为 4，交接拒收 [C63]|
|2 表一 [C63][C690]|全体、可换、不可换、未知四行核回，物理两切点归上档，缺速单列，十层只乘共同可换。单独一窗未知则高档已知低速少一 [C61][C62][C704]|分别漏在列一员、改资格、重复池成员、换自车、换层源、错外折或层号越界，均拒 [C63]|
|3 表三 [C63][C13152]|十层与物理三档权重、分格两对照点带如上。改一层号致正权层无低档则列缺，缺速或缺层证不填 [C61][C62][C730]|只把 Wayformer 的增量标成总量、错一过门位或从权重漏中档两窗，各自拒 [C63]|
|4 表四 [C63][C734]|按同抽分格再等权。两对照分别允许、禁止描述。物理点反向禁止。某抽缺端仅留点及缺抽数，缺带不判 [C61][C62]|仅把合并下端换成分格下端均值 2.05，或让零下端通过，均拒 [C63]|

## 前提与命令扫描 [C46][C58][C1800]

原证沿用表二总体底单。追加工具、前提、本机调用及扫描原输出随补表交。仅核手例，真实签收、公共池、原外折层和同版臂的可用性分开列。无服务器动作 [C17][C590][C614][C701][C737][C739][C13152]。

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
```
