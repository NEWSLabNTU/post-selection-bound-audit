# 28H　科研（11）A04 汇总去重与三格适配交接 [C1300][C1301]

Tier 1 - 若把公共交集或同形汇总当作同格全窗，会误报可用覆盖。逐格绑定后只选同口径字段，缺证保留 [C1300][C1303][C1305]。
Action: none

**当前可交的是内存入口和字段对应。** 两格 WOMD 的 A32 表一有同形计数候选，真实复用仍待独立同源凭据。AutoBot nuPlan 开发另走实际对象数。无新增研究量或读取许可 [C1300][C1302][C1313][C1327][C1328][C1329][C1337]。

## 1　第零步、验收和边界 [C1300][C1315][C1317][C1333]

先核本令及六份既有正文的相邻回执、自身摘要、填时后绑定和末行 PASS，并对照本人原答。28D 首版的 WOMD 距离已由距离续件更正，开发仍用固定原点。28E 原级计数和 28G 终收均未补认实际历史签收。未见派单理由与所核行政证据相矛盾。旧 AN 停点继续保留 [C1300][C1301][C1302][C1303][C1304][C1305][C1306][C1307][C1308][C1309][C1310][C1311][C1312][C1313][C1314][C1316][C1317]。

事前 PLAN_ROUTE_H.md 八行列明正例和单错预期，固定程序后通过文证。run_h.py 绑定手例、两份入口、旧类型、计划与回执，前后逐件核同。首次仅运行 verify_h.py 新手例。records/run_h.txt 第 78、142 行分别为适配及路由通过，第 158、161 行核对进程和入口均退出 0。两技能与普通程序的静核记录在 records/schema_h.txt。未调用旧统计、距离或验收 [C1320][C1326][C1327][C1328][C1329][C1330][C1331][C1333][C1334][C1335][C1336][C1337]。

## 2　可接续入口和各格首缺 [C1300][C1307][C1309][C1311][C1328][C1329]

- 按 verify_h.py 的导入顺序使用本目录和同级 range_a04_28d_distance。独立给定 Scope 及 Proof，以 adapt_h.adapt(target, proof, batch) 核虚构批的 contract、windows、rows 和场景映射。完整输入沿用 history_d1 的 Contract、Window 和 Menu。缺原序、主视图、全窗、完整对象池或纯历史凭据时只给 gaps，inputs 为空。若声明齐全而实际错序、截短、混入未来或缺槽外历史则拒。只在内存保留原序，接口不加载或导出研究材料 [C1305][C1320][C1329][C1330][C1337]。
- 独立提供原锚速列。零速与缺速分列，原列缺值仍保留该窗，源缺证不得交非空锚速。合法对须从已选非自车到槽外。完整空集为不可换，缺凭据为未知，局部缺证保留其他窗已证菜单。未知不得改作否。资格不足时，依赖资格的已提供描述符转待核，不把可换窗替代全窗 [C1303][C1305][C1320][C1322][C1328][C1329][C1337]。

|本岗三格 [C1300]|本机已验 [C1329][C1337]|原域仍由统筹接回的依据 [C1305][C1307]|
|---|---|---|
|AutoBot WOMD [C1307]|F0、独立场景到窗映射、截断前非自车名单、外部数与 replaceable 对合法对 [C1329][C1330]|产品出具及独立接收岗给逐颗成员映射、原键序、同批原池与动作全集、单独历史投影。先前菜单例外不外推 [C1305][C1307][C1313]|
|NDPNet WOMD [C1307]|F0-29、原槽去自车、槽外与槽内分拆覆盖全池，实际 R 对决定资格，附带位只校对 [C1303][C1329][C1330]|原 T1 出具及保管接收岗确认正式版本与配置、原折与键序、逐颗签收、原池及合法对完整性和独立历史。不重启原停项 [C1305][C1307]|
|AutoBot nuPlan 开发 [C1307]|开发主视图用符号登记，录制、车日、实际对象数、21 帧及十分之一秒步长单核 [C1320][C1329][C1330]|开发原保管岗核全体原序、记录与车日、原掩码、锚速、候选及动作全集。仅可换且满槽的特征入口不覆盖全体 [C1305][C1307][C1309]|

## 3　表一与 A04 的选择规则 [C1300][C1311][C1313][C1323][C1328]

共用端可直接用 route_h.catalog(scope) 查来源路径、目标、定义和所需证明，再调 choose(scope, proof, offers) 或 Intake.select(offers)。Offer 只携已隔离的符号、定义和凭据位，不传实际汇总值。返回 reuse、pending、missing、gaps。路径中档名和状态名表示原数组轴上的位置，星号表示开发实际对象数各行。相同目标且签收的投影绑定相符时只取一份，优先用原 28D 续件或 28E 增量。两份合格凭据冲突则拒。入参真假和签发者不能由这些符号自证 [C1321][C1322][C1323][C1328][C1330][C1337]。

1. **对应的字段。** additions_g.py 第 100–104 行接 extensions.py 第 193–200 行，表一由 counts(ctx) 产生。其第 41–58、112–136 行以截断前非自车数为轴，分不多于 14、15–31、大于 31，父档下另有 32–44、45–64、至少 65。每格取 models 下本格的 all、eligible、no、unknown，单位为窗。每个向量按锚速 m/s 的 [0,0.5)、[0.5,5)、[5,∞) 和缺失排列。父档及三子档不可重复合计。共用交集和按 NDPNet 外折十层的共同可换表均不接 [C1322][C1323][C1324][C1325][C1327][C1340]。
2. **有证可复用，现待核。** 同格同批同主视图、独立原序及全窗、同一原池、锚速单位与缺失、合法对与资格分母、同一字段定义和独立签收须分别成立。extensions.py 第 44–48、68–110 行会按键重排，并按集合校两格间对象身份。这不能证明发入顺序或原池顺序。原终收只证当次流程，边际相等不作独立签收。不得从表一重建逐窗输入或用作 counts_e.increment 的完整 base [C1300][C1311][C1313][C1320][C1322][C1323][C1324]。
3. **最小去重单位。** summary_d1.py 第 25–29、72–77 行的粗档全窗和可换窗只取三档计数加缺失，其余有效数、分位、占比独立保留。占比以有效速度数为分母。counts_e.py 第 69–90 行补粗档不可换及未知和子档四态。两格手例各识别 24 个向量，余 120 个逻辑字段组未提供。单缺合法资格证只留六个全窗向量，另十八个待核。原输出第 81、98、106、123 行。均为手例字段组数 [C1321][C1322][C1328][C1330][C1337]。
4. **另需补证或补列。** 严格小于 0.05 m/s 的近静止及其中可换、历史动态、按量有效及缺失、分位、格点与二维分布各走原字段。WOMD 末距只取同帧锚点，历史最近取含锚的共同有效帧。开发两列仍取对象末有效和全段有效位置到固定锚原点的距离。各量各用自身有效分母，缺末距不牵连历史最近。开发实际对象数及记录、车日覆盖另列。不跨集比较。未提供的字段不从现有边际反推 [C1305][C1309][C1311][C1320][C1321][C1322][C1328][C1337]。

A03 第五格成表签收、A05 对照行在本岗已持且本次可用的普通目次中没有新增可交定位。保持缺证，未重新筛选或翻查旧原件 [C1300][C1307][C1317]。

## 4　前提底单和破坏性命令扫描 [C1315][C1332][C1338][C1339][C1340]

本岗 Codex 当前回合至新手例结束后的取页点，分页器 pages_h.js 只保留工具命令、变更及基础元数据。底单 records/session_h.json，逐行前提、背景、工具和对应陈述节号及原样扫描附 records/audit_h.txt。共一页，28 条命令、10 项文件变更。无重复项编号、列明的破坏性命令、直连、站点请求或非零命令。适配及验收中的 replace 分别为内存对象替换和反例字符串改动。执行前修改的路由草稿将粗档速度余列与计数拆开，按定稿锁定后未再改动 [C1328][C1329][C1330][C1332][C1338][C1339][C1340]。

手补快照之后的工具为分页器后摘要、底单保存、audit_h.py 和原输出、本文、gate_h.py 及其所用第六版工具、相邻 CLAIMS_HANDOFF_ROUTE_H.txt 和 records/gate_handoff_h.txt。没有应有而漏交的本站调用或研究读数。前述原域缺口是未获准实核或仍待独立证明的事项，不据此断言原文件不存在 [C1300][C1315][C1331][C1338][C1339][C1340]。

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
C1333 | sha | T5\cl1329_keyan11\range_a04_28h\PLAN_ROUTE_H.md | a1928e1d6b534a01edf004f252d1ba2a2451cc6575f4f0b04aba9fb01b8bfaab
C1334 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_PLAN_ROUTE_H.txt | da1057da534c40b13aa883a80dd4b06509042cb6e7f66e806068e01c8f00b501
C1335 | sha | T5\cl1329_keyan11\range_a04_28h\records\gate_plan_h.txt | a3cd4a51de4bac66e3aa8e2e01ecc90194bcfef8824fe6227ce53d9294b5e75a
C1336 | sha | T5\cl1329_keyan11\range_a04_28h\run_h.py | 41638793e50af94cd9345eb58c51db7e9c8c7ad40e4f0f9865843a9720dcfa6f
C1337 | sha | T5\cl1329_keyan11\range_a04_28h\records\run_h.txt | 5ae18ea299c77a765745687ba435d5897c1eda16d4e8cd166707f0b951b5daca
C1338 | sha | T5\cl1329_keyan11\range_a04_28h\records\session_h.json | 8d191ab94ba892e1d1bb498ae7fe402525ae34993bdf45e019977c6eba710e64
C1339 | sha | T5\cl1329_keyan11\range_a04_28h\audit_h.py | 6a090ee641657db38ca9be1ce3030f7bc27fb56df4ecb4de6076428512c6cc53
C1340 | sha | T5\cl1329_keyan11\range_a04_28h\records\audit_h.txt | 3931e39ad0fd9f894afc850600082fb98c05107fb52193c14898a67462c143de
```
