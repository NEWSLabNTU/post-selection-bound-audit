# 28I 四项独立函数的工程验收计划 [C1600][C1601]

Tier 1 - 若把组外记空当作全窗置零，或把代理当真门，差带的含义会改变。以手算及单改反例核对 [C1600][C1617]。
Action: none

## 1 依据及范围 [C1600][C1602][C1604][C1606][C1608]

第零步已核新单、上次核收、相邻回执与原答。按第 07 版两技能与 v4，仅新建内存函数，使用虚构的窗、颗、轨迹、增量和抽号。未见本岗派由与原件矛盾。原域调用和研究签收均不在此计划内 [C1600][C1601][C1602][C1603][C1604][C1605][C1606][C1608][C1615]。

目录为 cl1329_keyan11/aux_28i。被核函数 aux_i.py 绑定 C1641。各行所用 verify_i.py 的路径和完整摘要见同行 C1642。用 python -B -X utf8 verify_i.py 留首份输出 records/verify_i.txt。仅在计划和验收程序定稿并记录摘要后运行。数值比较绝对误差不超过 1e-12，离散项逐项相同。带取各抽同号差的线性分位，任一抽分母为空则该带记缺。抽号随例明给，不生成随机数 [C1617][C1619][C1626][C1640][C1641][C1642]。

## 2 逐项预期 [C1600][C1617][C1642]

|性质与检查脚本 [C1642]|来源和必须通过的手例 [C1617][C1642]|单字段反例，命中指定拒因才通过 [C1642]|
|---|---|---|
|A24 锁定最大位移、并列原序、余六无放回且允许不动。verify_i.py [C1642]|原增一第 37–39 行及 null_core 第 81–99 行。首窗八项并列首步取前，后六席漏末项时得 2，其余六种得 9。三窗贪心与随机均值 2、4，除以 H 均值为 6/13、12/13，直接差带负 39/10 至负 1/10。另核首项独赢和不足七席 [C1617][C1630][C1640][C1642]|只改首项为并列后一键或只删独赢首键，分别拒 first-lock [C1642]|
|A25 同键同掩码同抽、全部窗分母、逐颗配对及出手来源。verify_i.py [C1642]|原增二第 43–55 行。两颗纳入，一颗排除。单 S、双开、单修正分别 1/2、1/4、负 1/4。双开两抽为 7/8 和负 3/8，带负 11/32 至 27/32。真出手零增量改按原代理后双开为 5/8，单列。逐抽核三项和及同证 G 补 [C1617][C1623][C1638][C1642]|单改 G 的符号、分母、对照、掩码、抽序或抽号各拒，单改代理对照为 CG 拒。没有原位的 CG 留缺 [C1642]|
|A26 原 H 两组各自分母与共同减其余。verify_i.py [C1642]|原增三第 59 行。两窗对一窗，另有一窗不纳入。按 CG 减 N6、S 减 CG、S 减 N6 列序，两组差为 3、0、3。变动重数后首差带 11/10 至 49/10，末差带 3/20 至 117/20。一抽缺组则带缺 [C1611][C1617][C1626][C1642]|只翻其余组一位使组间重叠，拒 H-partition [C1642]|
|A27 原合法替换数三层、分层出手来源和大减小。verify_i.py [C1642]|原增四第 63 行及原切分函数。四个可换窗替换数依次 1 至 4，另一个不可换。切点 2、3，层数 2、1、1。W2、W4、W1、S 减 CG 的层间点依次 1、4、5、5/2，带按同抽直接差逐项核。CG 只有总计时层内留缺 [C1611][C1615][C1617][C1626][C1642]|只将切点一窗升层拒 H-layers。只将组外窗替换数改正拒 own-vs-nR [C1642]|

## 3 前提及扫描 [C1606][C1607][C1608][C1614][C1615]

依据与示例均由上列绑定原文和本轮新件给出，计算脚本及输出均留在本目录。前提逐行分类和本轮 Codex 命令扫描随交接合附。此前未发起现场步骤，不以本机验证替代原格签收 [C1600][C1608][C1622][C1623][C1637][C1638][C1639][C1640][C1641][C1642]。
SUPERSEDED-OK AUX_BOARD_20261228_r11.html 按本次派发限用其本岗条目 [C1600][C1604]。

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
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1614 | sha | T5\cl1329_keyan11\aux_28i\basis_i.py | 75b0d65e16a6a3166ae904c64117e3ff46656bf3781b2fc18f71d82524992f23
C1615 | sha | T5\cl1329_keyan11\aux_28i\records\basis_i.txt | 00b2b6135bcf60d362699be94b05231a0db681008b998619c7357f9b07498a01
C1617 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C1619 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C1622 | sha | T5\cl1329_keyan11\aux_28i\links_i.py | b5637b71d0e60d4a4ac7c5f03bb8ffbfa2549923df8fd961f5f5ac8fba182f94
C1623 | sha | T5\cl1329_keyan11\aux_28i\records\links_i.txt | 072ed716b83fee0326b588af367cb847b369f50ee011ba99c9946c461f3262f6
C1626 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C1630 | sha | T5\cl1329_keyan11\b2_1226\null_core.py | 0cdba311b797362a43d70110a53c72cf0468a1aaecf999078e4c6a4380b3ebe6
C1637 | sha | T5\cl1329_keyan11\aux_28i\writer_i.py | b14b41af26a5f3cf7050e64033ff78017730fcd35718f3803f722fb8b6a8930c
C1638 | sha | T5\cl1329_keyan11\aux_28i\records\writer_i.txt | f5aa004f621e02c98128884edf392adba77d3938ef6b87800d8c881f95871a1f
C1639 | sha | T5\cl1329_keyan11\aux_28i\fields_i.py | a8b18cecf4a2af7822147276623640dd4e62ce6c02560d4bca74761fb79428d5
C1640 | sha | T5\cl1329_keyan11\aux_28i\records\fields_i.txt | 191d509a95ad269888b75f1338d9aab0546d064a89d0aa57dc8f8cda3fc8f415
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1642 | sha | T5\cl1329_keyan11\aux_28i\verify_i.py | d4f134cd4712e143c9ff457768a85d5b8b91882056a3c7bc65e348df42502f54
```
