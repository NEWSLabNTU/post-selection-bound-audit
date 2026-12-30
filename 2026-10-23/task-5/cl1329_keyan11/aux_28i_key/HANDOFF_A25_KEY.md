# 28I R2　科研（11）A25 复合标识修正交接 [C1700][C1701]

Tier 1 - 键字段混型会误认旧 G 可复用。逐字段核类型与顺序，配对口径沿原定义 [C1700][C1704]。
Action: none

## 1　第零步及取代范围 [C1700][C1701][C1702][C1703][C1704][C1705][C1706][C1707][C1712][C1713]

按第 07 版两技能、v4 和新单第二节。新旧派单、原交接和原计划共四对，回执最后一行、绑定及摘要均核相符。原首跑记录保留。原 _match_g 第 172–180 行对复合标识用数组相等，不能保证混合字段的类型同一。本岗未见与派由相反的原证。没有查实物，也无实际错配的结论 [C1700][C1704][C1708][C1709][C1710][C1711][C1713]。

本次只交同级 aux_28i_key 下的独立模块 aux_i_key.py，用其中 Axis、Arm、GProof 和 a25 接原接口。后续本项用新件核标识，原版的 G_matched 单独不足以认定可复用。旧四支原件、计划及首份输出均保留，不改原判。其他三支本次未执行 [C1700][C1704][C1711][C1714][C1720][C1721][C1732]。

## 2　差异及首轮独立验收 [C1714][C1716][C1717][C1718][C1719][C1720][C1721]

- 新增 _same_id。复合键用嵌套元组，在保留各字段原始类型的前提下，逐层校类型、长度、字段值和顺序。窗口、种子、抽号分核，两臂的窗口与种子也按此核。标量按原类型比较，不能预先转为统一文字或数值。集合、字典、列表、数组不作有序标量标识。若上游已抹掉类型，本函数无法复原 [C1700][C1714][C1721]。
- records/key_only.diff 为原版到新版的完整源码差异。实际抽位与过关位仍逐数组核，原有掩码、贡献、方向、来源、对照、分母、代理范围及计算不改。新旧程序运行前后分别核摘要，旧源码仅静读。计划文证先过，随后只运行 verify_key.py 一次 [C1711][C1714][C1716][C1717][C1718][C1719][C1720][C1721][C1732]。
- records/verify_key.txt 记 25 例。普通同型复合键和嵌套同型键两例匹配且点带符合手算。22 个单改例均在指定位置拒绝。一例不提供 G，匹配位为假。另在新虚构轴上单独用原数组比较表达式，三轴各有一例把整数与同形文字判为相同，新版均拒。原版未用于任何真实配对核验 [C1700][C1716][C1720][C1732]。
- 仅本机工程证据。原格同批凭据、真实来源及其签收仍须原域独证。此稿不授权开件、运行或复用实表 [C1700][C1704][C1717]。

## 3　前提底单与自用扫描器修正 [C1706][C1722][C1723][C1732]

本轮 Codex 命令与变更来自 pages_key.js 所取 records/session_key.json。取页前 20 条命令、6 项变更，逐行分类和原样扫描见 records/audit_key_e1.txt。该范围未命中破坏性操作、直连或失败命令。取页后的自用扫描首次报错另列，未计入上述统计。无现场命令或应交而缺的站端记录 [C1722][C1723][C1725][C1732]。

按 v4 E 单列。首次 audit_key.py 在误拼的旧目录新回执名处报文件未找到，退出 1，保留 records/audit_key.txt。show_key.py 仅打印原始行与目录名，见 records/show_key.txt。生成工具时短文件名替换命中了旧目录前两条路径，新目录的两处读取仍沿旧名。没有形成对所缺路径的摘要判定。该路径为工具误拼，无应补交的文件 [C1713][C1724][C1725][C1726][C1727]。

先记 records/reason_key_e1.txt，再另存 audit_key_e1.py。diff_scan_key.py 所出 records/diff_scan_key.txt 只差第 58、62、188、194 行。前两行恢复原绑定名，后两行对回本轮验收记录和计划回执。比较项、预期及底单未改，在同一快照上仅再扫一次，退出正常。验收程序未重跑 [C1723][C1728][C1729][C1730][C1731][C1732]。

取页后手补工具为分页器后摘要、底单保存、上述自用扫描与诊断、原因、差异及修正版和各自原输出，以及本文、gate_i.py 和第六版文证工具、相邻回执和 records/gate_key_end.txt。技能摘要在扫描原文中。原输入与受限件均未接触 [C1700][C1715][C1722][C1723][C1724][C1725][C1726][C1727][C1728][C1729][C1730][C1731][C1732]。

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
C1717 | sha | T5\cl1329_keyan11\aux_28i_key\PLAN_A25_KEY.md | 24d957c657bdc95df15a374076c8cd0f2929cc1c37fbddb20d6283d0e6a88175
C1718 | sha | T5\cl1329_keyan11\aux_28i_key\CLAIMS_PLAN_A25_KEY.txt | 28c0e6399e1bafa02472db86193127e9bf67fc6363a2dc7124470b6337ee14f7
C1719 | sha | T5\cl1329_keyan11\aux_28i_key\records\gate_key_plan.txt | 81cebcb7dea9de2b87d7c5df168d204bbb612a85eb7721096523b81d591a062e
C1720 | sha | T5\cl1329_keyan11\aux_28i_key\records\verify_key.txt | b95e56c6006de290a1f8f645f13adfca8eea161a48baccc6b944eacbf6e03b98
C1721 | sha | T5\cl1329_keyan11\aux_28i_key\records\key_only.diff | ae7e73138497c8539a50fb8091636dac9edc7453bd01f9706ae9dcc4c2caa869
C1722 | sha | T5\cl1329_keyan11\aux_28i_key\pages_key.js | 1fab089cfcdfb51c7b6e1b701edc2c812d07c97687b2659d5fa363147c7d3341
C1723 | sha | T5\cl1329_keyan11\aux_28i_key\records\session_key.json | eb98ab45d04acbd1aeec66801a84257e8cf8637ada60b883e3d5383ad21425fb
C1724 | sha | T5\cl1329_keyan11\aux_28i_key\audit_key.py | 2c3694b45297f3debb35b1c4c03fb531b3880715876625cabe9df5215b077dc6
C1725 | sha | T5\cl1329_keyan11\aux_28i_key\records\audit_key.txt | 49da7254f81b43d047186cf911b143ed2f7e01a032bd8ab9824b6eea4767a38d
C1726 | sha | T5\cl1329_keyan11\aux_28i_key\show_key.py | ed5c67da44cf2bedf84b3f8b9be83b17e9462c617139f5f58b9b4d6c7292c70c
C1727 | sha | T5\cl1329_keyan11\aux_28i_key\records\show_key.txt | ac1a8d6cd808dd3b667474c8793e2997b985e77f22a2474f76fcc6c595350ee9
C1728 | sha | T5\cl1329_keyan11\aux_28i_key\records\reason_key_e1.txt | a6584764d10b2ee2ca30d1302391a3454d3199f03ef2d10b325dbf0f35a508fa
C1729 | sha | T5\cl1329_keyan11\aux_28i_key\audit_key_e1.py | e352402b87e270e2ddada9378bf47b5e11824e5e9cde6347dce6eff50a540955
C1730 | sha | T5\cl1329_keyan11\aux_28i_key\diff_scan_key.py | 2ffab7a337f24dc6b4755493fa1c364bfd96115e5b78de288fb3dc8b54cf8985
C1731 | sha | T5\cl1329_keyan11\aux_28i_key\records\diff_scan_key.txt | e8651f3d8056b18d20fedad6d5fc4a542a68fe6169babc61da3adbb77a87a2a0
C1732 | sha | T5\cl1329_keyan11\aux_28i_key\records\audit_key_e1.txt | 68259b1223a2884209eb6e7f3351eec5e8756360ee3f3c1b262cdd4f623e3719
```
