# 28I R2　A25 复合标识独立验收计划 [C1700][C1701]

Tier 1 - 若类型或原序在比对前丢失，可能误认旧 G 可复用。只检查标识修正和 A25 原约束 [C1700][C1711]。
Action: none

## 1　第零步与隔离 [C1700][C1701][C1702][C1703][C1704][C1705][C1706][C1707][C1712][C1713]

第 07 版两技能与 v4。已核新旧派发、旧交接与旧计划的回执及摘要。旧函数第 172–180 行把三轴送入数组相等比较，原手例未穷举复合标识。与本次派由相符，未见相反原证。只在 cl1329_keyan11/aux_28i_key 使用新程序与虚构输入。旧源码只读作差，新测试不执行旧件，不运行其余三支 [C1700][C1704][C1708][C1709][C1710][C1711][C1713]。

## 2　首跑前固定 [C1700][C1714][C1716]

各行检查脚本为同目录 verify_key.py，完整路径和 SHA-256 见每行 C1716。被核新件 aux_i_key.py 见 C1714。用 python -B -X utf8 verify_key.py，保留 records/verify_key.txt 和 records/key_only.diff。按新单第 15–17 行和原 A25 第 172–207 行，单改指只改证据一方一个字段或其顺序。反例必须拒在指定处 [C1700][C1711][C1714][C1716]。

两颗均过，两个窗，各抽依次重复前窗和后窗。S 增量两行为（8，0）、（4，2），N6 为（0，6）、（1，0），本例原位在非零处开。手算单 S、双开、单修正、总差、D_A 点依次为 5/2、3/4、负 3/2、7/4、13/4。单 S 两抽为 4 与 1，带为 43/40 至 157/40，仅带核绝对差不超过 1e-12。旧比较只在新虚构轴上隔离展示，不调用旧四支 [C1708][C1711][C1716]。

|核对性质和脚本 [C1716]|须通过及依据 [C1700][C1711]|单改须拒 [C1716]|
|---|---|---|
|窗口标识类型、层次、字段序和窗序 [C1716]|两端同型的场景与整数复合键及嵌套键均可配，点带同手算 [C1700][C1716]|整数改同形文字、布尔、改变嵌套、颠倒字段、颠倒窗序分别拒 G-keys。左臂错型拒 arm-axis [C1716]|
|种子轴 [C1716]|同型同序两颗可配 [C1700][C1716]|首颗整数改文本或颠倒颗序各拒 G-seeds。右臂改同值浮点拒 arm-axis [C1716]|
|抽号与实际抽序 [C1716]|同型同序抽号和相同抽位矩阵可配 [C1700][C1716]|首抽内部改文本或交换抽号拒 G-draw_ids。只换实际抽位行拒 G-draws [C1716]|
|掩码、数值、方向、原臂、分母、来源与过关位 [C1716]|同证通过。未交旧 G 时不认匹配。原掩码与运算区段静核相同 [C1708][C1711][C1716]|S 和对照各翻一位分别拒 G-mask。单改贡献、方向、臂、分母、来源、过关位或模型各拒对应原因 [C1716]|

## 3　记录范围 [C1706][C1712][C1713][C1715]

仅本轮自造手例。原始输出、脚本前后摘要、前提底单和本轮命令扫描随新交接合附。不判断任何实物配对 [C1700][C1713][C1716]。

```claims
C1700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PAIRING_AND_KEY_28I_R2.md | 51a33c3dcd6e2d7031215df697a885a1aad270d94292f06e1f76c10a806d5746
C1701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PAIRING_AND_KEY_28I_R2.txt | 00e8f56a17aa680fb45d52da075b522e43e70ad300896c1cfcdca9ea49e02c65
C1702 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_AUX_28I.md | 545c7e658b59d579ca583bed67e24c4856bfd437b484f0f47519f9e633de35d7
C1703 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_AUX_28I.txt | 6033627b9ab50031366808a267c5d776c710843f36be120eae1652221046c77c
C1704 | sha | T5\cl1329_keyan11\aux_28i\HANDOFF_AUX_I.md | 5afef24b5a29abb6bb25f7730c3203d7fab1f8c1a0ac986c2a71339dc10a6479
C1705 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_HANDOFF_AUX_I.txt | 45efb737a9262cf8b95aeb7c77241ba0fc62a7b1f1ae9826bf675caeb00b1e0f
C1706 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_28i.json | 86636aace6cd0e95c5e64c4581c778e8724eac8490e4b810dfcf2b29fa299311
C1708 | sha | T5\cl1329_keyan11\aux_28i\PLAN_AUX_I.md | 2ac7051c5b03c18ff8d2dbee9ca5e351b430672c6dc1dfcda0faaf42eab965e9
C1709 | sha | T5\cl1329_keyan11\aux_28i\CLAIMS_PLAN_AUX_I.txt | e8af02573be5e384d12d5b272c1c0a0079bcc554a76f588974f55730a3f71c80
C1710 | sha | T5\cl1329_keyan11\aux_28i\records\verify_i.txt | 7f42468237739b2167180be50415fccf9a016e51933e0b6831b68a52fe49866b
C1711 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1712 | sha | T5\cl1329_keyan11\aux_28i_key\zero_key.py | 0655808f95c89b47f3f905a8c35463314b7b81f94cd69c8aa03ae1afdd095790
C1713 | sha | T5\cl1329_keyan11\aux_28i_key\records\zero_key.txt | a546d3514bc08c3b5889c93c60564504dcc58369f80998aeb7db18a123f7614f
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1715 | sha | T5\cl1329_keyan11\aux_28i_key\gate_i.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1716 | sha | T5\cl1329_keyan11\aux_28i_key\verify_key.py | 9ee8311d5b6d13c9d55300866c659b9eaddec76b2b350d99acf416f33c0ae2ed
```
