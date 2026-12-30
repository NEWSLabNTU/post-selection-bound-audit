# 辅助实验接办与核收　28H [C13][C1090]

Tier 1 - 工程与行政核收。正式评分、科学例外、标签、封存、永久删除、推送的权限不变 [C13][C1090]。
Action: none
台北 2026-12-28 17:50。接续依据为负责人在主线总表（二）的原问答，已核本人原答与原统筹职责。上次我交完四表就结束了该回合，没有把仍可并行的本机事项接上。这是统筹遗漏。没有证据据此判断现场停机。本轮只处理原范围的本机工程与纸面材料，未重开四表、读取研究输出或启动现场任务 [C13][C1090][C1272][C1943][C3012]。

[筛选总表](AUX_BOARD_20261228_r11.html)　辅助项 75 条，按本行范围已收 24 条，未结 51 条。相邻主线另列 12 条，其中 6 条未结。每个未结项都列了对口人和下一次接收条件。各分支凭据到一件核一件，不等同批其他模型；下列专用入口仅核本机手例，保留正式实现与验收缺口。对口人不表示该岗仍在占机 [C3002][C3040][C3042]。

首批 17:23 和 17:25 两单，六岗实际接办。17:32 另发 MTR 计划表头订正，后续核补 Wayformer 字段和七行源码。第一批与字段补件共有九份正式报告。受理、初交和独核分列于[接办凭据](records/received_roles28h.json)、[终交记录](records/closed_roles28h.json)、[回执核对](records/intake_route_and_teams_28h.txt)。七行源码另记。未把交接稿、旧停报或接口定义计为新实测 [C1091][C1092][C1093][C1094][C1944][C1955][C1956][C1957][C1958][C2912][C2914][C3015][C3016]。

## 一　噪声入口与历史归属 [C1091][C1943]

- Wayformer WOMD 原岗交 W05。三颗各有 N1 四档、N1b 四档、N2 两档，独立核 114 次非空批调用、12 个入口错误与 5 个出口错误。完成的是符号入口。下一次接收逐颗核实物十件与窗、槽、动作、输入、原权重及批界。小幅和曲线如何分读、允许保留的中间量及读数授权由本人另定，不能照搬别的模型 [C2000][C2001][C2027]。
- DenseTNT 原保管岗交 W10。内存消费端 3 正 27 反通过，确认失败后的重入也拒绝。同一内存对象外的一次性核销和真实回执须接原端。W11 等本格三门、全清单与本颗正式 B、可用性、U32、授权齐。W12 不挡 W11，曲线读取 W13 才等小幅通过和具名封存等条件 [C2400][C2401][C2511][C3000]。
- W09 和 W12 由统筹与原保管岗分查。两份起跑包和原准备件只指向训练准备（2）拟交科研（8），科研（10）的收货职责不含额外噪声。未把现岗认作原放行岗。W09 收到原生产、登记同号交接即分别核 N2 零幅实退、V 三颗原检和基准裁定的实写版本。W12 另收具名预记、实际发令与终态，未证不能当作未跑 [C1664][C1942][C1943][C2600][C2612]。

## 二　MTR 两份缺口单 [C2700][C2701]

- [W21 逐颗表](../../cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_28h/w21_sources_28h.tsv) 由原噪声岗和正式账岗分别接。06 补量及同机、混机版本，07 全段覆盖和后件，08 满批异常的处置单。三颗均需正幅的实际精度、批长、尾批和到正式 F 的全序对应。旧基准 medium，F 要求 highest，不能推定正幅的实用精度。固定窗 H 不能证全量。R 仍未过，例外须本人决定 [C2700][C2702][C2719]。
- [A03 接口表](../../cl829_mtr_formal_training_entry/exec/cl1330_mt/range_a04_28h/a03_sources_28h.tsv) 仅定位输入。共用响应岗交第五格成表签收和列清单后，正式账岗对同批 F 版本与原序。A05 缺对照行和分母，另收。Wayformer 开发 N04–06、N12 与 MTR 开发 N08–10 各岗已有行政目次均无新增独立签收，不重新查旧拒件 [C2100][C2200][C2500][C2703][C2719][C3000]。

## 三　A04 每格接什么 [C1093][C2914]

- 科研（11）交共用选择、AutoBot 与 NDPNet 的 WOMD 适配和 AutoBot 开发适配。另五岗分别交两个 Wayformer、两个 MTR 和 DenseTNT 正式 B 的适配。八格均用虚构键。DenseTNT 手表 33 项，MTR WOMD 64 项比较含 24 项单改例。逐格真实全窗、顺序、同池、合法动作和纯历史来源仍须本格原岗独证。槽外历史、速度缺失及资格未知都单列 [C2100][C2200][C2300][C2500][C2600][C2700][C2511][C2612][C2719]。
- 原共用选择器仅列两个模型，第三格由科研（11）另补 Wayformer。三格各有 24 个表一计数向量可列为复用候选，按六个对象档和四种资格状态，每个向量为三档锚速及缺速。父档和子档不可相加。原有同证列优先。未核实际批次、原序、主视图、完整池、锚速来源、缺失、相应资格和独立签收前不抵扣。公共交集及十层不接。Wayformer 条件四保留。另五格不接这三格的数据 [C1957][C2100][C2102][C2110][C2900][C2901][C2914]。
- 严格近静止、历史动态、距离、分位和各量有效分母另列，不能从三档边际推回。WOMD 用同帧，开发集用锚点固定原点。真实汇总仍沿本格原权源与停点，未为补缺而接站 [C2100][C2200][C2300][C2500][C2600][C2700][C2914]。
## 四　已查的相邻分支与未结条件 [C3000][C3015][C3040]

- 统筹先按台账和本机交接分出七行，科研（11）随后按普通源码补到函数和行。A09 的拟合供体与安慰剂抽号不同。A10 的五臂参数和效用候选分开核，特征样例不能作全量拟合列序。A11 的原生上界与校准菜单上界须分列。原程序有出口只能说明定义，不能当作成表凭据 [C730][C3015][C3016][C3018][C3030][C3031]。
- A24–27 无相互计算前序。首步固定后余六席才随机；G 补只在掩码、符号、对照、分母和配对抽号一致时复用，双开的直接配对差仍须另核；共同与其余两组各用自身分母；替换数三层不换成对象数。已列最小前件，不用旧区间端点相减，也未调用旧入口 [C730][C3018][C3030][C3040]。
- P09 已核阶段调用、首窗缓冲和提交接点。原父端取得已有缓冲，尚不能证明首行前已接，实际写一次、独立回读、持有到释放和规模内存需受托端证明。本轮只作语法与行段核对。N02 仍要 CL286 的原派单或 D1–D5 签收目次。未打开保护报告 [C1942][C1943][C1298][C1900][C3040]。
- NDPNet 与 MTR 原零幅失败、开发 08 装批和槽序、既有保管和速度停点不解。本人暂缓三项不重提。多换扩展、开发判定与评分、正式分读、例外和逐格原域验收按现有边界分别等本人决定。已有窄批不重问。没有为本单取用现场资源；后续已授权任务按足够的实际可用显存及未兑现增量调度，不等空卡 [C13][C1090][C3040][C3042]。

## 五　差错、依据及底单 [C27][C1800]

- MTR 计划首稿表头缺同行引证被拒。另名只补引证与绑定，原拒保留，核对程序只改计划名。另留编辑助手语法和扫描路径漏项的订正。Wayformer 开发岗订正自检工具目录，DenseTNT 订正把内存集合操作看作文件删除的扫描误报，科研（11）订正扫描摘录表达式多余右括号。均保留首次记录，不重跑原验收或改变判据 [C1955][C1956][C2200][C2400][C2700][C2719][C2900][C2914]。
- 统筹早期查看摘录时引用了尚未装入的本机文本缓存，JS 报 TypeError。确认缓存缺项后按原路径载入并核原摘要与回执。没有调用被审程序、改变输入或重试一次性操作。该错误只在会话显示，不算独立落盘原证。纸面协查的指定对照说明中夹有历史计数，未摘入、使用或转交。未开研究输出 [C1942][C1943][C3012]。

[七行交接](../../cl1329_keyan11/aux_b3_map_28h/HANDOFF_B3_STATIC_H.md) 的接办、发回和[独核](records/review_scope_b3_28h.txt) 另附。对 A11 限定范围，原程序第 1005–1007、1200–1203 行的 I4_MINUSH 仅 DenseTNT 分支印 C 或 CG 减 H，不能推广到别格。A10 的 TEN 不含 S 和 Sdonor，不能凭其认定五臂效用齐全。A26 旧分组用四格共同窗，28G 三格资格不可直接套用 [C3030][C3031][C3036][C3037][C3038][C3018][C1020]。

- 第 07 版两技能与 v4 适用。前提按[统筹首段](records/coord_28h_ops.jsonl)、[首段扫描](records/scan_coord28h.txt)、[续段](records/coord_b3_delta28h.jsonl)及[续段扫描](records/scan_coord_b3_delta28h_e1.txt)逐项对应。统筹本回合可见的命令和文件变更至总表复核，首段 105 条命令、20 项变更，续段 31 条、10 项，编号无交集。清单所列破坏或直连词未命中。首段归为工具的 Wayformer 父端报告对应第四节，首批核收工具对应第一、三节。外部会话只核原答、执行交接，脚本内部和各岗自记另列。没有应补的现场读数或服务器调用 [C27][C1800][C3010][C3011][C3012][C3050][C3056][C3057][C2912][C3036]。
- 续段扫描工具首版用字典首项，误选了首段而被交集检查拦下。按 E 先保留[首错](records/scan_coord_b3_delta28h.txt)、[原值诊断](records/diag_delta_input_28h.txt)和[修正依据与差异](records/scan_coord_delta_reason_28h.diff)，再另名仅明指续段键；同两份转录、全部预期不变，复扫一次，交集为空。截点后手列工具为本续段底单及首扫、诊断与修正、本文生成与回读、第六版文证及相邻回执、技能计数。均为本机工具，不涉及研究程序重跑 [C1800][C3050][C3051][C3052][C3053][C3054][C3055][C3056][C3057]。

SUPERSEDED-OK AUX_BOARD_20261228_r10.html 仅作七行补交的前版和初次收件记录，现行用第十一版，已核其余行不变及筛选、搜索和跳转 [C3000][C3002][C3040][C3041][C3042]。
SUPERSEDED-OK AUX_REGISTER_20261228_r3.md 仅作任务编号和原依赖定位，最新进度见总表 [C1900][C3040]。
本稿接替未通过替代检查的首稿。首稿未把两份首次证据明标为只证旧错，工具在替代检查处拒绝。保留首稿和[首拒原输出](records/first_refusal_28h.txt)，本版只说明证据用途与版本关系，正文判据不变。截点后工具另含首稿替代检查、原件摘要回查与本版文证 [C3060][C3061][C3055][C3057]。
SUPERSEDED-OK RECEIPT_AUX_28H.md 只证初稿原文，交付采用本修订版 [C3060][C3061]。
SUPERSEDED-OK scan_coord_b3_delta28h.py 只证第一次扫描的键选择错误。有效脚本为 scan_coord_b3_delta28h_e1.py [C3051][C3055][C3056]。
SUPERSEDED-OK scan_coord_b3_delta28h.txt 仅作首错原证。有效续段输出为 scan_coord_b3_delta28h_e1.txt [C3052][C3057]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C730 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C1090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C1091 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_PC_28H.md | 12ccc770847bee68cf10895cfe640ada4fecc2ac04e910269b4cac6ec7c8cfd8
C1092 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_PC_28H.txt | 186d65453aee160b752511c2b787a3ba45935c217cf03042b8292561d53b15f4
C1093 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C1094 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C1272 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_matrix28.json | 1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b
C1298 | sha | T5\cl1331_wf_nuplan_142\pc_parent_1228\REPORT_WF_PARENT_PC_20261228.md | 9ec598bc33369953dca7e44c250b29b06a5a0c4b3be149fd63d782e0a51a5544
C1664 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_w09_origin28\W09_W12_HANDOFF_28C_r3.md | aa3d37ff3ceec5c1c82b0d05024c4d5495d91100c2073fef1a048622c53a81ca
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_REGISTER_20261228_r3.md | 7eda3b6e6b11f958e31435579448e8510af800a70184c4e298ccc2a99d5c2001
C1942 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_edges_28h.py | e0ba6ba65efc06420d09cbc992b8b3dace226b438f54358379b33de12b633440
C1943 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_edges_28h.txt | 108f19679ad08252715661b7e5bfea14223058b665183e927c1275662090ec03
C1944 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\received_roles28h.json | adf3bd2d179ae98895b2380dce7d0f6d9cb21f6dd7d26aa9d81fd5c840ad1303
C1955 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ENGINEERING_MTR_PLAN_LABEL_28H.md | c9c459b1b23317efc17f4adb8925492186223bd572203b132084c0703fd8a8ac
C1956 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ENGINEERING_MTR_PLAN_LABEL_28H.txt | fab908fb38757ae8339fe959340ea57f171a634dd48931271a25dce9c48c8a74
C1957 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_WF_REUSE_CHECK_28H.md | 939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18
C1958 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt | 14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a
C2000 | sha | T5\cl1328_wf_origin\aux_W05_28h\HANDOFF_W05_28H.md | 1030b60a7e49afbce8d65cc49fc31adc489746085c485212942cdfe7a25b3e2d
C2001 | sha | T5\cl1328_wf_origin\aux_W05_28h\CLAIMS_HANDOFF_W05_28H.txt | 39160c24789138b1ba96a56599c6cfc052d3e2e0217f70ab719e79813257fe42
C2027 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\intake_w05_28h.txt | bf5f0ae661179caf2f548ea5aa2943ea224020fc18cfd7ab4b39731a26a8ca1a
C2100 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C2102 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C2110 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C2200 | sha | T5\cl1331_wf_nuplan_142\range_a04_28h\HANDOFF_NW_A04_28H.md | 32ca4d46569749e6c93d8904412f723bafc20dc621be7600b4ed0c750e00c837
C2300 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C2400 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_W10_28h\HANDOFF_W10_PORT_28H.md | 0a26731a18b69ba1b540d4f02200587323366dd3c012e42bf5675e84c641af4c
C2401 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\aux_W10_28h\CLAIMS_HANDOFF_W10_PORT_28H.txt | a1a66254a10620f65ddd7bad2ea10a144675fa32c30d2f61b25a73a735568bd3
C2500 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\HANDOFF_NM_A04_28H.md | 657ba6e3fe52fb624e9f55669cd15e4f461a09d65eafe79aec1c7a32c795d54f
C2511 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_first_batch_28h.txt | bc93b40ad9b99db19e65358929ed1f8a0f7146faa01eb8b931aaa974f02d7c2f
C2600 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\range_a04_28h\HANDOFF_DENSE_PORT_28H.md | ac4096d403be29d16357b3bddac7b416ea63f8d14e180ec36e88410254277b6a
C2612 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\intake_dense_28h.txt | a9aa4dc8fa6cbe231ca02d267e320d1f650b57a97305d1b8d6b7f3200ac4053e
C2700 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\DELIVERY_MTR_WOMD_28H.md | debcfc3341bab79e99ec08cd47b7ba707f3366bf44f931ca4e5826b111966e11
C2701 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\CLAIMS_DELIVERY_MTR_WOMD_28H.txt | 5486f1cdb0142a348704d988bb573ab53811dddbd6321faf0d8a67d48ea92ac8
C2702 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\w21_sources_28h.tsv | d39500f64d4a2b252948ec89e93def77a4ff9165e5a0c01d205b128c403a416f
C2703 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\range_a04_28h\a03_sources_28h.tsv | 38a99b13cb321ce0f512b129da59e695dd7f6bc28a82f60609cf8b86999db503
C2719 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\intake_mtr_28h.txt | 16600f12a7a35bb9353a1c6060b725ac7ec4ee8f2ee2f3e3afcc29d13de74f57
C2900 | sha | T5\cl1329_keyan11\range_a04_28h_wf\HANDOFF_WF_ROUTE.md | 6da0cfc5a4aaa7de41fd824e668c93d709b66f849642024392124b483927b6ea
C2901 | sha | T5\cl1329_keyan11\range_a04_28h_wf\CLAIMS_HANDOFF_WF_ROUTE.txt | 91daba92e4fe779cdcd7ab4c7cfe89beb9e9d49a604f417e101b4846f81dd3ab
C2912 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\closed_roles28h.json | f7d940ba03c910dc6cf0ad4b6016c7172e761605afeb52629e97b1b4f40c6d14
C2914 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\intake_route_and_teams_28h.txt | a22d841764be598f24c58829021c4cef58ac9a1f0336d8c514b79e713f8bbd11
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r10.html | 8983347b742589d4fb9d4f8861f4a0d3115f4c12239586dc64501379b175b565
C3002 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_board_r10.txt | 134235e8aec7cfb913acc5d776fed37cf0873dc6d3f2ad8728ce8d5dcc32f425
C3010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_28h_ops.jsonl | 7eddbf5b07cce50e60d63b0d870f88e00238d3948c33819923e40d2b295ff4ce
C3011 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord28h.py | 8cbbfd604cb63123d52e2ea45c4a35f5c5226630b201018a7092354eaa5e8382
C3012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord28h.txt | 797dd8ab129ab6df5833934de5907e0152ba5a0c6b5852379e315c37a5aae2f6
C3015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_B3_STATIC_28H.md | 5e2f7c49c250c1de560e44aaf5b3c297e38f6ab119ad03e817eb65d502ddec8d
C3016 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_B3_STATIC_28H.txt | b5af5ba9de539a6f6c5311ebf8b7e0862e11953c160136afa345ee1d989068ef
C3018 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_seven_sources_28h.txt | eac2b4b502de3d1cb1b5792e4ee4e089191f8faf41dacf36a3995d026db13d3c
C3030 | sha | T5\cl1329_keyan11\aux_b3_map_28h\HANDOFF_B3_STATIC_H.md | ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f
C3031 | sha | T5\cl1329_keyan11\aux_b3_map_28h\CLAIMS_HANDOFF_B3_STATIC_H.txt | 26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f
C3036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\last_role_b3_28h.json | 9729f120bde9d06b7dcbd6601809f62a7a8727d6099b1119d719dcdae7415082
C3037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_scope_b3_28h.py | 2ed8960a647df5998dc3122e794e842bb7b4c4d6753117148d036ea7ab088751
C3038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_scope_b3_28h.txt | 616d461e7145ba966d69b002b3209981a5f932395a55c4c9ac2115f7e038c151
C3040 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C3041 | sha | T5\cl_mainline_coord_resume_20261226\takeover\check_board_r11.py | 59f26c32872618b123153497db13cedb8b917990f38e13659b44de8141d8a9c7
C3042 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_board_r11.txt | 1d5ad591e9e8820671241147e45ba6c9ff0e72234115492302474730f3705468
C3050 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_b3_delta28h.jsonl | 9967451575a096d203e263751c4badeb9f460750f9e807967611d8fc7505fbcd
C3051 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord_b3_delta28h.py | e51c1b3a5736323a5923e134e0181278b64d76b9708c6cb5c6754e31268dafc0
C3052 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord_b3_delta28h.txt | 77da42a378f7f0b62cb39c6794763f76a0377ad54e03314ca4d927e0fe0d9579
C3053 | sha | T5\cl_mainline_coord_resume_20261226\takeover\diag_delta_input_28h.py | ef5ddfeb2a17733cf09824398c88363a5fd183db51ec86efad903376462f9c29
C3054 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\diag_delta_input_28h.txt | 5eb4db787ed57f31ec12ebb21cdaaa4d3ddfb3ac39a265d365dab9ddd78efb23
C3055 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord_delta_reason_28h.diff | a21a112beddf6b57e7814cc6a5ce0aa12589470c1c96c41674e0681cc1de29ed
C3056 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord_b3_delta28h_e1.py | 56a1bc0324c13356d93bf2c5792200ef9710b6d64c0d670a72437f35ac474805
C3057 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord_b3_delta28h_e1.txt | 87f34124a85ac2c5b5dc4a6775413a6b980a55427542b5a963948174c706b534
C3060 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28H.md | 85a96e5204f3e4b86e17a3330a409432ee8f0a212fd5e6820b419e301ce91120
C3061 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\first_refusal_28h.txt | eccc0ffffd95a9d1f8a4eeccd239ff71fbf2014b8c8fc5982223a891f815e401
```
