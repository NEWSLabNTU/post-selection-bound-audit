# P12　29H 两格内存接口与首个缩量全抽次计划 [C3020][C3021][C3031]

Tier 1 - 若抽错原序或漏掉后代进程，会误判能否接第一格。独立手算和本机进程树校验只支持合成接线 [C3020][C3040][C3046]。
Action: none

## 1　第零步与增量 [C2902][C3018][C3019][C3020][C3021][C3022][C3023][C3026][C3027]

派单及前件旁证存在、末行通过、填后摘要相符。已核本批材料与第 07 版两技能。旧 canonical 第 397–401 行要读旧记录，故不导入。29G 第三节未覆盖完整抽次，原说明与本单理由相符。原首读、旧整入口和真实输入均不接。用新人工账本，沿 29A 原投影辅助、28C 原学生、29D 另版和 29G 平面部件，不复跑旧试验 [C260][C500][C520][C2924][C2955][C2988][C3004][C3007][C3018][C3020][C3024][C3027][C3029][C3035]。

## 2　先定性质、程序与独立预期 [C181][C183][C185][C187][C3020][C3031][C3038][C3045][C3046]

以下每行脚本均为 cl1329_keyan11/primary_29a/p12_29h/verify_h.py，SHA-256 取各行 C3046。入口 entry_h.py 只经 reduced 调一次。执行前先核原件和计划回执，存 stdout 与 stderr 于 records/verify_h.txt。入口仅返回内存对象，真实来源仍未证 [C3020][C3030][C3045][C3046]。

|性质和检查脚本 [C3046]|须过例与独立来源 [C3020]|单错反例与预期 [C3046]|
|---|---|---|
|两格字段、原序和单位 verify_h.py [C3046]|按契约，AB 人工反排首个替换为对象 102 换 500，WF 为 101 换 500。原生横向一千起，逐颗加一百二十五，首个替换纵向五百起，逐颗加一百二十五，后半反向。第九窗无替换 [C2924][C3024][C3031][C3044]|分别仅改 WF 两行的顺序、第二颗折、帧宽、窗键、添加一个假旧误差列，须拒 wf-order、fold-pair、top-m、order、columns。最后一项保留读入失败，不进造数 [C3039][C3046]|
|共用目标和折外学生 verify_h.py [C3046]|原三颗共用一份同窗只读目标。本例三颗各五外折，学生每外折五个位置，排除 a、f，验证折取余下最小，十五项损失。按四个原始误差和两笔平方量先合并后比，浮点复核绝对限一百亿分之一 [C500][C187][C2952][C2955][C3044]|单改第三颗同值目标为私有副本，拒 target [C3045][C3046]|
|重拟、过门、原位赢家 verify_h.py [C3046]|人工横向先验只在出手窗有信号，尺度一优于半，CG 与高组附加半场取门零，S 在其余窗取首个替换，门负八百，三个候选表长度为四、四、二。两个组的底与加本窗误差逐窗如下面手算 [C16][C185][C3044]|仅改门前赢家为负一，拒 winner [C3045][C3046]|
|全次数、分母与两端 verify_h.py [C3046]|按旧第 70、167–175、198–204 行及第十六版第 75–79 行，PCG64 种 20261115 只取前两千行，九景同抽。另一路一维取号再逐景枚举。七行每抽下界按手算，低端取排序第 50、51 项按一比三十九线性插值，右夹用各自最低六十抽和点权，误差在千分之一毫米内。无分母时不造带，本例九景有八景可换，预期两千抽均有定义 [C181][C185][C3024][C3038][C3041]|只减末一抽须拒 draw-axis，只改首个抽号须拒 schedule [C3046]|
|二维两路、空块与继承 verify_h.py [C3046]|低组出手原列去重后可逆，高组出手保留半场导致奇异，走正交路，未出手块全零列。每颗每块随命中次数独立累计，空块沿点权无贡献。另取首个低组未出手块非空且非全部的抽次，只撤第二步证，应从三继承六百二十五 [C181][C183][C2988][C3004][C3007][C3041]|仅把第三步的下界写作六百二十六，拒 certificate [C3046]|
|缺证留抽 verify_h.py [C3046]|仅在隔离对照再撤第三步证，两步均按零且扣三百七十五乘块质量。两笔对照共继承一块、缺两块三步两抽，超限两抽。原抽表不改 [C181][C3007][C3046]|仅将撤证块 V 扣项清零，拒 debit [C3046]|
|计量 verify_h.py [C3046]|独立演练由本机同脚本短暂生成等待输入的子和孙进程，树应见至少三个进程。正式小例单列读入、造数、重拟、重抽和合计，起止、秒和树 RSS 字节峰值齐。间隔目标二十毫秒，按实际间隙报，不把采样当瞬时上界 [C3020][C3040][C3045]|只把记录中最大进程数改为一，拒 tree。另以人工缺失进程代替资源源，须留缺、总计失败，拒 resource-NoSuchProcess [C3046]|

**手算。** 只选 AutoBot 人工双信号世界，原序从零计。第零、一、四、五窗横向正负二百五十，原生常量经训练帧均值校准至零。底正好恢复。其余四个可换窗目标横纵为三百七十五和五百，后半反向，长度六百二十五。底不动，S 只走纵向，按非负权重补足五百，剩三百七十五。无供窗。故点差一百二十五，各抽 B1 与第二、三步的下界均为二百五十乘未出手窗出现次数除可换窗出现次数，出手截为零。权重试算只适用这个可分例。N6、原折、特征和重拟都是合成接线，不冒充生产来源 [C181][C183][C187][C3041][C3044][C3046]。

## 3　前提与扫描 [C2902][C3027][C3035][C3038][C3043][C3046]

首稿 fixture_h.py 不运行。另存 reduced_h.py 的原因在 records/before_fixture_29h.txt。执行前后核程序原件。前提底单、命令扫描、覆盖限制及差异随终交附原件。进程树仅本机自造程序，未开现场和实物 [C2902][C3020][C3040][C3042][C3043][C3044][C3045][C3046]。

SUPERSEDED-OK deep_02.py 只作指定的无标签字段和旧入口依赖出处，原文件不导入 [C3020][C3024]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单指定第十六版与签字附页并用，冲突按附页 [C181][C183][C3020]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 原第五版与签定补充合用 [C185][C3020]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md 继续沿签定第九版 [C187][C3020]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C187 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C260 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2924 | sha | T5\cl1329_keyan11\primary_29a\p12_bridge.py | d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d
C2952 | sha | T5\cl1329_keyan11\range_a04_28e\CONDITIONAL_REGISTER_28E.md | 2914da6d920d6e769f4d2513ca764968dc332cc3228e2a442a638b92a9d70328
C2955 | sha | T5\cl1329_keyan11\primary_29a\shared\shared_target.py | 1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361
C2988 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C3004 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3007 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3018 | sha | T5\cl1329_keyan11\primary_29a\block_29g\HANDOFF_BLOCK_29G.md | dfd95c5b685687520fe0f6b519698b055cf0a96a09073148fd8d162178f5a633
C3019 | sha | T5\cl1329_keyan11\primary_29a\block_29g\CLAIMS_HANDOFF_BLOCK_29G.txt | 73be61b7e3f5ca7d4fbbfa13a24d2a7f4c57f2f48c851aa9b68587834a600e7a
C3020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_FIRST_PAIR_29H.md | fa2f07285bed93a8f79b7abe57d12fbae792fe13637dd714ca44af7493f14067
C3021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_FIRST_PAIR_29H.txt | 84aab60699b9bdf57b1a7e431b827cc3d046f2492d4f94ec5361bbf30742e89c
C3022 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_PRIMARY29_20261229.md | 06cc2f37ca9979539939e21a64804676d63b82f411e8ad430bad5c91664dc8d4
C3023 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C3024 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C3026 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\zero_29h.py | c61ec7df756a4c6f4f051d49d7566f3df52ee6580263c4bb649af78ce4bcc78e
C3027 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\zero_29h.txt | 0b68dfe159daa3c05761eb84793fd3274e010d028459ed1b1e49b099ab4fd4a8
C3029 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\schema_sources.txt | 88d2c41b0a1b5950b373b675971823f6830d97e6b68a73dc7d5dfe21550d64e9
C3030 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
C3031 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\CONTRACT_P12_29H.md | 9c3cc4afb200d7ad3a3cbc116c3542cc02dc19796b7bc67e122e2c0f8aa24b4c
C3035 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\requirements_h.txt | 84ca73e82a8979ee0c8eb15802d7308ed6167f49f418d7e4fb4535fb46d9665f
C3038 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\indices_h.txt | 8d59e569cf7dc89ed048170f4fd8191de33de2992a56368d02cc0ae7f15c2cd2
C3039 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\intake_h.py | 6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf
C3040 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3041 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\paired_h.py | 27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b
C3042 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\fixture_h.py | 6f67627bbf549dbd753b028b186f137e36d15d7c32148d2ff46b8065e833eb86
C3043 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\records\before_fixture_29h.txt | 15db24e71e2a25894242db03d2387340630ee2ba47a83bf083f4bf5ca22f7a8f
C3044 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\reduced_h.py | b0683e0662569c6fa05950489e05dc1f19af8247882ac2fc500ad6a2b7fca038
C3045 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\entry_h.py | dd9ca4bd1c70f9b8414027b643fecdb86144890fa34400eeaa8f5f94fd13856f
C3046 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\verify_h.py | c6179ef151ed0a433a1a5fd4df554564a4d8b6ffb3659529e20d23e6931fe6c0
C500 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
```
