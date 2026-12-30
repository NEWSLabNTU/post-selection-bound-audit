# 28H　共用汇总去重与三格适配验收计划 [C1300][C1301]

Tier 1 - 同批或资格接错会把不相同的窗口当作同一统计。先固定虚构字段及预期，实物仍待独立签收 [C1300][C1303][C1305]。
Action: none

## 1　第零步 [C1300][C1301][C1316][C1317]

本单和六份既有行政正文逐件核对相邻旁证、填时后绑定及末行 PASS。本人原答仅接已批本机工作。28D 的 WOMD 距离依续单取同帧，开发仍用固定原点。28E 细分不得重复计父档。28G 的终收没有补认历史签收。未见派单理由与文证矛盾。未下追目录或实物，既有停止不变 [C1300][C1301][C1302][C1303][C1304][C1305][C1306][C1307][C1308][C1309][C1310][C1311][C1312][C1313][C1314][C1317]。

## 2　先定手例及独立预期 [C1300][C1315][C1330]

共用核对脚本 cl1329_keyan11/range_a04_28h/verify_h.py，SHA-256 21be042f54c473e92cce77a670351821134c760adca0ec0552a9ca8c465c212a [C1330]。每行均用该脚本和下列手写常量，程序 route_h.py 及 adapt_h.py 分别绑定 [C1328][C1329]。旧接口只取类型与标量格式，不调用任何旧量算、计数或验收。脚本及计划摘要报备后，仅运行新手例一次 [C1320][C1326][C1327][C1330]。

|性质、约束及来源 [C1300]|手例与必须通过的观察 [C1330]|单改一项的拒绝或报缺预期 [C1330]|脚本及完整摘要 [C1330]|
|---|---|---|---|
|原序与全窗 [C1305][C1307][C1320]|三格均按 @z、@a 保持原历史及合同，末窗缺速仍在，早退对象不回填|单反转历史或菜单、仅留可换子集分别拒，缺原序、主视图、全窗、全池或纯历史任一凭据均报缺且无输入|[C1330]|
|菜单与缺失 [C1303][C1305][C1320]|同池第一窗可换，第二窗完整空集。单窗无证时保留其未知，已证窗不动|单改完整位、候选归属、换入方向各拒，单去资格凭据不再交布尔结论，去锚速来源不得保留速度|[C1330]|
|AutoBot WOMD [C1307][C1320]|场景 @s2、@s1 依独立映射对窗，菜单方向 @in 换 @out|单改场景、可换位或外部数各拒|[C1330]|
|NDPNet WOMD [C1307][C1311]|原槽去自车，外部单列，合法 R 对与附带资格相符，主视图 F0-29|单删自车或单改附带资格位、主视图各拒|[C1330]|
|AutoBot nuPlan 开发 [C1307][C1309][C1320]|保留录制、车日和实际对象数，21 帧、步长十分之一秒|单改车日、录制、全池数或网格长度各拒|[C1330]|
|表一分格与分母 [C1311][C1322][C1323][C1324][C1325]|两格各以六行乘四状态逐向量对照，手定三档加缺失。全窗与本格可换独立，未给的 120 项仍缺|单换公共交集、公共十层、占比、漏缺速列或异格各拒。仅可换不补全窗|[C1330]|
|签收与去重 [C1300][C1303][C1313][C1323]|同源重合只取一次，原粗档、补列和细档优先，换输入次序不改结果|单换批、原序、池或同字段绑定各拒。单缺独立回执则待核。缺资格依据时仅六条全窗向量可接，另十八条待核|[C1330]|
|近静止、动态、距离与开发分流 [C1305][C1309][C1321][C1322]|严格近静止、纵向峰值、末距和历史最近独立。仅给开发未知列时其余 51 项缺，缺速来源不误伤全窗末距|单换距离定义、近静止边界、开发粗细档或开发表一来源均拒|[C1330]|

手例表中的项数只指逻辑字段组。每个支持集各有四个结构项和八个度量项，WOMD 的四个基本支持与三档各两组共十组，另有二十四条计数向量。开发仅四个基本支持和实际对象数的四种状态。粗档速度度量将计数加缺失独立投影，余下有效数、分位和占比单列。缺项数不是窗数或研究量 [C1321][C1322][C1323][C1328][C1330]。

## 3　前提和命令扫描 [C1315][C1317][C1327][C1332]

第 1 节前提为本单、本人原答及已交普通行政文证。第 2 节前提为旧类型与原字段定义、新入口和独立手例。两技能和原代码静核输出在 records/schema_h.txt。仅新增本机程序、计划、记录和交接，使用原第六版文证工具。手例原输出、Codex 本回合命令底单、逐件分类与破坏性扫描在终交时随附。无站点操作或真实读数 [C1300][C1315][C1316][C1317][C1326][C1327][C1328][C1329][C1330][C1331][C1332]。

```claims
C1300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C1301 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C1302 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C1303 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C1304 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_A04_COUNTS_AND_VIEWS_28E.txt | c9e2e209be32797443d20ea5cad65e22cd48bbffaad62172649c9a7aa2638b36
C1305 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C1306 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.txt | d53ac3262984381817ddd73ace4228d80d9ca24a3a255b3d4e31a7c1178ebca4
C1307 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C1308 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C1309 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C1310 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_HANDOFF_A04_DISTANCE_28D_01.txt | 3c7f10cfc0660d4399e8d5de0b8ee61ed4a80916eb0254d210dc2f8fd303479e
C1311 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C1312 | sha | T5\cl1329_keyan11\range_a04_28e\CLAIMS_HANDOFF_COUNTS_28E.txt | ca9fc9cea41acc034aeddee7307cd93a87448dc43648e291702fa7bdad534114
C1313 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C1314 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt | 6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c
C1315 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1316 | sha | T5\cl1329_keyan11\range_a04_28h\zero_h.py | b340ff55a39fe74035a7b7abe4e7ade92d539f7f0e25335ff6d7d8a5e37158a2
C1317 | sha | T5\cl1329_keyan11\range_a04_28h\records\zero_h.txt | 809793ae840d6ff622163fb561876e1a495faf75f9d7942a45a7e8a4ccfebf10
C1320 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C1321 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C1322 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C1323 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C1324 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C1325 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C1326 | sha | T5\cl1329_keyan11\range_a04_28h\schema_h.py | 97f3c414c88205125e14e0e5b1ddf5aa85fe83f6f40dbeae6ff2bd488260a916
C1327 | sha | T5\cl1329_keyan11\range_a04_28h\records\schema_h.txt | 0849c5ccec5e94e3483f8bc3b04c2c338e14f2f12fc73734bea2d5b13b717071
C1328 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C1329 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C1330 | sha | T5\cl1329_keyan11\range_a04_28h\verify_h.py | 21be042f54c473e92cce77a670351821134c760adca0ec0552a9ca8c465c212a
C1331 | sha | T5\cl1329_keyan11\range_a04_28h\gate_h.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1332 | sha | T5\cl1329_keyan11\range_a04_28h\pages_h.js | 46920cf6cba0629abfcc5cf65d055b461d857098ceca8633564c16a51fd2b862
```
