# 28F　表二总体独立事前计划 [C701][C702][C734]

Tier 1 - 共同支持或分母用错会改变菜单比较。用同窗独立枚举核对，再用原递推的长菜单解析值核回 [C47][C48][C49][C730]。
Action: none

## 0　原证与范围 [C27][C40][C41][C42][C43]

第 07 版两技能、v4、原单与回执自身摘要、填时后正文、末行 PASS 和原答已核。两批旧交付与相邻有效文证已核。原入口确实把四格一起取交集，旧表 E 比例除 H，本次只用三格且除本格 E，属本单明确变动，未见理由与原证矛盾。原单第 22 行优先，旧入口和原身份表不打开。表二总体只验新造内存，暂不分档，不等历史量。未读实物、旧输出或受限材料 [C701][C702][C730][C731][C734][C735][C736][C737][C738][C1800]。

## 1　独立预期 [C47][C48][C49]

全序 a、b、c、d、e 分属五折。d、e 各有一格无合法替换。手定共同窗 a、b、c。各格原始三颗按通过位先逐颗求改善，后在窗内等权，再按窗等权。手例 AutoBot 过首末两颗，NDPNet 过三颗，Wayformer 过后两颗。未过颗含刻意夸大的优势，不得入均值。样本与五行固定抽号均见 hand2.py，无随机生成。原域只接核准原序、原折、原门及原场景重抽，不得借此例代替 [C48][C49][C216][C730][C734][C735]。

- 三格在 a、b、c 的菜单长分别为 (2,4,3)、(4,2,3)、(3,3,3)。每个有向模型对左短、等长、左长各一窗。第一个模型的 E 均值 20 毫米，三窗 H 为 5、6、0 毫米，H 均值 11/3，占 E 为 11/60。a 的两颗各自取大再均，先均菜单再择优会错成 2。与第二格等量各自改善均值为 26/9 与 40/9 毫米，左减右为 −14/9 毫米 [C48][C49]。
- 全部小菜单直接遍历等概率子集，不换作为零下限，不计入抽数。抽数超过菜单长时取全，原递推不改。每次抽先在原全序抽号中按共同支持保留重复项，再重算分子、分母、比和配对差。以有理数线性插值求 2.5% 与 97.5% 分位，任一抽未定义则该带为空并记缺抽数。点和带均用未舍入量，比分为单位一，模型对方向为左减右 [C47][C49][C216][C730][C734][C735]。

## 2　原三项验收 [C47][C48][C49][C701]

每行用同一份 check2.py，路径及 SHA-256 见 C49。数值按绝对误差不超过 1e−9，整型、顺序、字段与交接字节精确。反例每次单独改一项。零分母和空抽按未定义规则应通过 [C47][C48][C49][C730]。

|性质及脚本 [C701]|必须通过 [C48][C49]|须检出的单错 [C49]|
|---|---|---|
|1 输入、对齐和出口 [C49][C730][C731]|原序为 NDPNet 首颗，其他行逆序仍得三窗。按独立菜单和资格证明逐位置核验，再核完整规范字节 [C47][C48]|分别换一键不改总数、换折、换门、换资格、少一条 R、替换交集、加第四格、换抽号或颗的抽号凭据、添逐窗字段，均拒 [C49]|
|2 菜单与等量 [C49][C730][C734]|逐颗穷举 H、抽 1、3、7、15 和两两等量。长菜单 1003 条，仅一条赚 17，其余亏 1，抽 m 条期望为 17m/1003，核六个预算及权重和 1 [C47][C49]|把匹配右值换成平均预算向下取整的结果，或固定左短、筛掉非正、错序平均再择优，均拒 [C49]|
|3 场景配对与比例 [C49][C216][C735]|所有模型与六个有向对照的点、带、缺抽数对照穷举。仅一抽无支持应留点而缺带，E 为零只缺比值，改善保留 [C48][C49]|把 H 比例改为除 H、逐窗取比后平均，或只把差值下端改为两下端相减，均拒 [C49]|

## 前提与扫描 [C44][C45][C46][C1800]

原域接口定位、原凭据缺口和调用底单随总体送审。原脚本只静读和取纯函数源码，旧流程不执行。本机无服务器命令。后续补表单列 [C17][C216][C730][C739][C13152][C701]。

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
C40 | sha | T5\cl1329_keyan11\four_tables_28f\start_f.py | 6769c1cd1bca153518106f8fd1debf492d27cc137dc502237c493210bd468a9e
C41 | sha | T5\cl1329_keyan11\four_tables_28f\records\start_f.txt | 886eed552eb337c2dfc7fc3c8a1257d41c19c25a2148ae659ff4089c691c1d26
C42 | sha | T5\cl1329_keyan11\four_tables_28f\sources_f.py | 7c861c18d4beebea9af513977689e5bbe20e249f6adcaef25f9406487bd0741b
C43 | sha | T5\cl1329_keyan11\four_tables_28f\records\sources_f.txt | 9149f2ae6b49ea955b3022371ad26a64497d5330e7fcb04ac9a529db711cacb1
C44 | sha | T5\cl1329_keyan11\four_tables_28f\bind_f.py | 64a8be6be435cb97c9598f1333320e19c5f462fde7f85bc30d0ae93ee15ec050
C45 | sha | T5\cl1329_keyan11\four_tables_28f\records\bind_f.txt | 730c158f4af57711af6637b33d3ef82c7f3ebb911b04f20acb20fe856639b6c3
C46 | sha | T5\cl1329_keyan11\four_tables_28f\gate_f.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C47 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C48 | sha | T5\cl1329_keyan11\four_tables_28f\hand2.py | 6000036a4ece258ebb8f8650d0b15f5a80afa5581ccb36e620655d9ff177a2b0
C49 | sha | T5\cl1329_keyan11\four_tables_28f\check2.py | f3f82df49db029716b4a491d8947fcc82ac43982bfb0c8cd750c19aa314f2420
```
