# 科研（11）28I　四支本机函数与新增出处 [C1600][C1601]

Tier 1 - 掩码、分母或配对次序出错会改变差带。原组先独立认证，本机只验内存计算 [C1600][C1604][C1617]。
Action: none

## 1　第零步及交回范围 [C1600][C1601][C1602][C1603][C1604][C1605][C1606][C1608]

本令和前次核收的两份相邻回执均核末行、填时后绑定和实件摘要。随单七件相符。负责人要求缺证由原岗补、无实际依赖即并行。本岗四项共用输入约定，各自可调用。前单只交定位，符合本轮补函数的理由。A11 沿前次核收第 39 行的限定。未见本岗理由与已核原件冲突 [C1600][C1602][C1604][C1605][C1607][C1608][C1609][C1610][C1615]。

本轮只在 cl1329_keyan11/aux_28i 新增，使用第 07 版 research-core、research-analysis 和纪律 v4，技能摘要见底单。四项均只用虚构小数组，未调旧研究程序，未用原域输入、标签、旧拒件或实际抽号。原停点和授权边界不变 [C1600][C1606][C1642][C1648][C1650]。

## 2　接法与首次验收 [C1617][C1641][C1642][C1643][C1644][C1645][C1646]

从 aux_i.py 分别取 a24、a25、a26、a27。Axis 指明本格、原窗序、颗序、过关位、原抽号和从零计的重抽位置，每抽保留重复窗。Arm 的 increment_mm 是相对校准的实际增量，二维数组按颗、窗排列。上游须独立核原表版本、单位、原序与配对，传总量前先扣该窗校准值。输出仅汇总，point 和 A95 分列。若某抽组内无窗则带留缺并列无效抽数。每组用自己的每抽分母。见 old_g.py 第 51–76 行与原甲部第 24–25 行 [C1619][C1623][C1626][C1640][C1641]。

|接口及比较行数 [C1641][C1650]|已核行为 [C1642][C1646]|仍须原格提供 [C1604][C1617]|
|---|---|---|
|a24，6 行 [C1646]|菜单按颗、窗给出原序键、原生在前的 30 帧二维米轨迹、替换相对原生的毫米收益与首键。按离已选集合的最小距离贪心，首步并列取靠前。锁同键后解析求余六席无放回期望，两边允许不动。比值用均值之比。核首项独赢、并列、余池短及空、直接差带 [C1630][C1640][C1641][C1646]|各格原账本次序、同窗首键与全菜单、贪心及原支持。support 明传，未代选全体或可换 [C1617]|
|a25，17 行 [C1646]|逐颗先分单 S、双开、单修正，外部填零，再取过关颗均值与全窗均值。双开直接同抽。N6 另给 D_A。GProof 只有同键、同臂、同掩码及来源、同向、同全窗分母、同抽号与抽序且逐项相合才可匹配。真开无收益与非零代理分开。未给 G 不宣称已匹配 [C1611][C1617][C1623][C1638][C1641][C1646]|各臂原位或原准代理和原 G 签收。CG、强修正无逐窗位留缺，不能补造。未复用任何旧带 [C1604][C1617]|
|a26，9 行 [C1646]|AutoBot 只收原 H 共同组和其余组。核两组互斥、合回自有可换。按 CG 减 N6、S 减 CG、S 减 N6 给组内及共同减其余的同抽点带，核重复抽、缺组和重叠 [C1611][C1615][C1617][C1641][C1646]|原四格共同组的签收。仅结构检查不能排除误送另一套同形分组，28G 三格交集不得代入 [C1602][C1604]|
|a27，10 行 [C1646]|nR 为同序合法替换数。只在可换窗按原三分位切，严格大于才升层，逐窗核 old_layers。小中大记 0、1、2，组外记负一。按层列 W2、W4、W1、S 减 CG 的点带与三臂出手来源，另给四条大减小同抽点带。总计与缺证不拆层 [C1611][C1615][C1617][C1641][C1646]|需原 nR、原层、三臂同批增量与可用的逐窗位。非零代理只沿原有定义另列 [C1604][C1617]|

旧 G 的核验选择比对原同窗贡献。仅有边际或旧带时，不传 prior_g，直接保持既有签收待核。A27 仍分 record、proxy、count_only、missing。代理限旧 AutoBot 的 N6、Wayformer 的 S 或 N6，实际可用性由原岗独证 [C1617][C1623][C1641]。

计划 PLAN_AUX_I.md 和相邻文证在运行前锁定。verify_i.py 首次退出正常，records/verify_i.txt 计 42 行性质比较，其中 12 行单改命中预定拒因。记录含每条观测和预期，程序与核对脚本前后字节相符。未做真实交付验收 [C1641][C1642][C1643][C1644][C1645][C1646][C1650]。

## 3　只增列普通源码和行政出处 [C1602][C1604][C1612][C1613][C1615][C1638][C1640]

- **A09**　cl259_core.py 第 243–255 行将池首位还原到原窗索引。cl298_core.py 第 118–138 行从 donor[k] 定供窗，取该菜单，以接收窗残差评估。第 291–303、437–444 行普通返回的 donor_choice 是所选动作位置。供体窗索引在可选调试分支。仍缺拟合所用日序、对应版本的逐窗供体及双菜单签收。Wayformer 条件四不动 [C1604][C1632][C1633][C1638][C1640]。
- **A10**　cl298_core.py 第 184–189、229–232、274–303、348–377、442–444 行定位 X 的消费、C 和 CG、S 和供体臂、N6 选参及 per_fold、acted、increments 的内存出口。S 的门前量在 s_，N6 在 sc。cl248_core.py 第 42–51 行区分幅度和门位。不能从这些定义证明实用列名、宽度、版本、门前数组和五臂效用逐格已存，仍缺部署写端和交付号 [C1632][C1636][C1638][C1640]。
- **A11**　b2_item4_03.py 第 144–150 行以不动保底。cells_g.py 第 151–158 行对 AutoBot 原生 H 与原列做比较。校准基线和校准后动作上界分开。原 I4_MINUSH 只限上次核收明列分支。本岗无新增校准菜单上界、逐颗及合并点带同号签收 [C1602][C1615][C1619][C1624][C1640]。
- **A04**　NDPNet 的 cells_g.py 第 94–113、195–224 行以占槽和槽外构合法替换，首颗立序、核索引递增，其余按键归齐。AutoBot 第 126–161 行核 replaceable、L_w、动作对。不可换窗可能仅按删除槽恢复或标未确认，不能直接签收完整池。两格均须另证主视图、原序与截断前全池。additions_g.py 第 19–25 行校速度键与折，不证锚速原始来源。AutoBot 开发沿 features_v1.py 第 86–123、180–204 行的有效帧与候选排序定义，尚无同批主视图、全池原序及资格签收。前单路由不重复 [C1612][C1613][C1620][C1621][C1624][C1627][C1628][C1638][C1640]。
- **A03、A05**　共用响应表出具岗及正式账岗仍需给第五格成表与列清单。t2_01.py 第 72–114、147–160、268–288 行可对资格和出手分母，不能签收 K2 删除、换入和等次数候选。已持范围内无新增共用签收号或可核实的实际移交人 [C1602][C1604][C1612][C1615][C1629][C1638]。

上述同名函数均只证本地所列版本。没有由此推断任一格实际部署或补开原件。最短接收点是原出具岗交相应的普通同号签收与列清单，或在有权原域核对对应字段后回行政状态 [C1600][C1602][C1604][C1640]。

## 4　前提底单和扫描 [C1606][C1647][C1648][C1649][C1650]

本岗 Codex 当前回合至取页点，仅留命令、文件变更和基础元数据。records/session_i.json 为底单，records/audit_i.txt 原样列前提所支撑节号、背景和工具。共 35 条命令、10 项文件变更，破坏性操作、直接联网和非零命令均未命中。前置核对与原输出见 records/zero_i.txt、basis_i.txt、links_i.txt、writer_i.txt、fields_i.txt。仅作定位的背景代码不据以宣称交付。无应有而缺交的站端记录，未证事项见第 2、3 节，未另列实物目录 [C1607][C1608][C1614][C1615][C1622][C1623][C1637][C1638][C1639][C1640][C1647][C1648][C1649][C1650]。

取页后手补分页器后摘要、底单落盘、扫描脚本与原输出、本文、gate_i.py 及其第六版文证工具、相邻 CLAIMS_HANDOFF_AUX_I.txt 和 records/gate_end_i.txt。以上不计入取页前事件。所有真实输入、原站及未授权证据均未核 [C1600][C1616][C1647][C1648][C1649][C1650]。
SUPERSEDED-OK AUX_BOARD_20261228_r11.html 本次只取派发指定的原岗行 [C1600][C1604]。

```claims
C1600 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C1601 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C1602 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AUX_28H_r2.md | e387d046e643b515263bd5f7622bf96a6e66f66ab7a11a8e4fcb46eff3a6a899
C1603 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AUX_28H_r2.txt | ea42cc7232e3e47aa08c3c6d1a2e7a554d946a6d51f19ed463fc371c7291db50
C1604 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_BOARD_20261228_r11.html | 42bced69bb4984845086581b01b7bc67cd8f6580cb637bb75166f995299aae42
C1605 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C1606 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1607 | sha | T5\cl1329_keyan11\aux_28i\zero_i.py | 76d50e90df6f07bdd3c6e7e83130fedd60a04e8b490c667501d951289b8cea6b
C1608 | sha | T5\cl1329_keyan11\aux_28i\records\zero_i.txt | d15c41e40b19f85d74afdf5458f93496880399be6e1a0114de12ac82abb68d41
C1609 | sha | T5\cl1329_keyan11\aux_b3_map_28h\HANDOFF_B3_STATIC_H.md | ec40732a1a6885c48f4af7468315e1de71d19237059071368e490d6924b8165f
C1610 | sha | T5\cl1329_keyan11\aux_b3_map_28h\CLAIMS_HANDOFF_B3_STATIC_H.txt | 26c95e6470c7efb1d4ff6fb0d6e91ac14b62f4512f0fb8ee38bdc7e308097a4f
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1612 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C1613 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_HANDOFF_ROUTE_H.txt | b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c
C1614 | sha | T5\cl1329_keyan11\aux_28i\basis_i.py | 75b0d65e16a6a3166ae904c64117e3ff46656bf3781b2fc18f71d82524992f23
C1615 | sha | T5\cl1329_keyan11\aux_28i\records\basis_i.txt | 00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01
C1616 | sha | T5\cl1329_keyan11\aux_28i\gate_i.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1617 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C1619 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C1620 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C1621 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C1622 | sha | T5\cl1329_keyan11\aux_28i\links_i.py | b5637b71d0e60d4a4ac7c5f03bb8ffbfa2549923df8fd961f5f5ac8fba182f94
C1623 | sha | T5\cl1329_keyan11\aux_28i\records\links_i.txt | 072ed716b83fee0326b588af367cb847b369f50ee011ba99c9946c461f3262f6
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C1626 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C1627 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C1628 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C1629 | sha | T5\cl1329_keyan11\ruler_1225\t2_01.py | 003ff1d2220dc8cdf1d991cf58d08220a45e1e7c9e78ab133244d7fb6cced5fc
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1632 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468
C1633 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl259_core.py | cbd7725a2a193e5c922b9d16951b07b9d937097992de75c05d666c466d319bae
C1636 | sha | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl248_core.py | 2257ac4fc40d351ac1c8ae4bb7da608f974f12f911ec6fc911658e13c09097de
C1637 | sha | T5\cl1329_keyan11\aux_28i\writer_i.py | b14b41af26a5f3cf7050e64033ff78017730fcd35718f3803f722fb8b6a8930c
C1638 | sha | T5\cl1329_keyan11\aux_28i\records\writer_i.txt | f5aa004f621e02c98128884edf392adba77d3938ef6b87800d8c881f95871a1f
C1639 | sha | T5\cl1329_keyan11\aux_28i\fields_i.py | a8b18cecf4a2af7822147276623640dd4e62ce6c02560d4bca74761fb79428d5
C1640 | sha | T5\cl1329_keyan11\aux_28i\records\fields_i.txt | 191d509a95ad269888b75f1338d9aab0546d064a89d0aa57dc8f8cda3fc8f415
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1642 | sha | T5\cl1329_keyan11\aux_28i\verify_i.py | d4f134cd4712e143c9ff457768a85d5b8b91882056a3c7bc65e348df42502f54
C1643 | sha | T5\cl1329_keyan11\aux_28i\PLAN_AUX_I.md | 2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9
C1644 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_PLAN_AUX_I.txt | e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80
C1645 | sha | T5\cl1329_keyan11\aux_28i\records\gate_plan_i.txt | 2301b2ee1067c8f9d5af36e2049535b34aa8dc7be4779997434b75dc2a176fd2
C1646 | sha | T5\cl1329_keyan11\aux_28i\records\verify_i.txt | 7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b
C1647 | sha | T5\cl1329_keyan11\aux_28i\pages_i.js | 25cb18d43954e396fec736a4fc18f5aefea2b3d7d92ee9c3f3c294385cbbe65e
C1648 | sha | T5\cl1329_keyan11\aux_28i\records\session_i.json | 92282ead3115a344e3ced663e42863e6e8a4ac93f4b4d8ddd2b668df5fc6beaa
C1649 | sha | T5\cl1329_keyan11\aux_28i\audit_i.py | 810e855e141707de9d4125acefc524f8e832497c184d8a819b70cc91cad722a5
C1650 | sha | T5\cl1329_keyan11\aux_28i\records\audit_i.txt | 0cafe3b266034a974f3dbb2f5d7140ba32d03d6d8a25f6f565d5d6e1c9ba5477
```
