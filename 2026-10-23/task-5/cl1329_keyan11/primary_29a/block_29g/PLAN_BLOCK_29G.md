# P12　29G 平面分块与重抽增量验收计划 [C3000][C3001]

Tier 1 - 某折未抽中不能重定对手，缺证抽次也必须参与归约。限原岗本机人工块 [C181][C183][C3000]。
Action: none

## 1　第零步及差异 [C2902][C2998][C2999][C3000][C3001][C3002][C3003]

29G 及 29D 修正交接相邻回执存在，末行通过，摘要与填后绑定一致。第 07 版两技能、纪律全文、签定两页与已收平面部件核同。前件第 35 行明确未核这些组成，未发现与本次理由相反的证据 [C181][C183][C2988][C2998][C2999][C3000][C3001][C3003]。

直接用 book16.axis_rule 的三条件，沿 account16 的分块与继承次序，实际调用另版 plane_29d。只新增 blocks_29g.py 及 reduce_29g.py。冻结前另存归约稿的原因在 records/pre_freeze_29g.txt，初稿不运行。原件不动，不测旧用例，不读实物 [C16][C17][C2916][C2975][C2977][C2988][C3004][C3005][C3006][C3007]。

## 2　冻结的性质与独立预期 [C181][C183][C3000][C3004][C3007][C3008]

每行检查均在 cl1329_keyan11/primary_29a/block_29g/verify_29g.py，SHA-256 见各行 C3008。预期直接取签字附页第 11–20 行、第十六版第 34–61、75–76、311、315、320 行及下述人工输入的手算。纯合成一格，三颗按景同序，两轴三十帧，无抽种，次数向量事先固定 [C181][C183][C3008]。

|性质与脚本 [C3008]|须过例及来源 [C3000]|单错反例及预期 [C3008]|
|---|---|---|
|原块逐折逐轴 verify_29g.py [C3008]|三颗各四窗，低组出手只出现折零、三。首颗尺度比一比五和三比十五相同，关 CG 窗仅纵轴末帧非零，故只留纵轴。另两颗分别岭不同、倍率不同，两轴都留。高组分出手与未出手，共九块 [C183][C3004]|只把一处尺度改为网格外整数四，拒 grid [C3008]|
|先定列及逐位核对 verify_29g.py [C3008]|次数二零一一使低组折三消失，原轴判别、列序、符号、三借列、实际消费的先验轴字节及有效列不改。零目标拟合点与界均零 [C181][C183][C2988]|仅改一轴末帧一位，拒 S-changed [C3008]|
|S 原选择及位置 verify_29g.py [C3008]|原分数、选择、出手、位移、位置和先验保持 [C183][C3004]|只改首窗赢家，或单改窗次序，各拒 S-changed [C3008]|
|逐块继承 verify_29g.py [C3008]|给第二步同一可行点与较松的合法零界，第三步界为五，三个出手块均继承。若仅第三步无证，第二步保留五 [C181][C2988][C3007]|只改一张证的下界为六，拒 certificate [C3008]|
|空块与抽序 verify_29g.py [C3008]|两窗按二零、零二、二零，第二步和第三步差额均为二、一、二。九个空块沿点权，缺证计数为零，重复抽照留 [C181][C3007]|从零二只改首项为一，向量一二不符合两窗总数，拒 draw [C3008]|
|两路均缺的收件与计数 verify_29g.py [C3008]|按松界、仅二缺、仅三缺、两步均缺顺序，第二步差额依次为三比二、三比二、三比二、负一。缺证步十二、块九、抽三，继承六块。超限四抽与缺证可重合，第二路线三抽 [C181][C3006][C3007]|只替换一张收件的帧次数，拒 problem。只改点误差，拒 point [C3008]|

**手算。** 两窗对手只有横向，人工目标纵向五和二，V 误差三和一。点值为二与一的平均，分截仍除全部三颗两窗的总次数。无证反例只去掉出手块相应的证书字段，不删可行点和 V。两步都无证时，出手块贡献为负三，未出手块为一，平均负一。另用横向一的错误配权给合法松界，权重上限乘内积的扣项已超过目标内积，界取零。松界与缺证分开。原限千分之一毫米。以上只验内存接收，不能推断真实求解失败或已完成真实抽次 [C181][C2988][C3007][C3008]。

## 3　前提与留证 [C2902][C3000][C3008][C3009]

原程序和冻结脚本前后核摘要。计划回执通过后只验本次增量一次，首份输出 records/verify_29g.txt。手算不取被查函数中间值，合成故意缺证不吞工具错误。前提底单、独立命令扫描及未覆盖处随交接 [C2902][C3000][C3008][C3009]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单指定第十六版与签字附页并用，冲突按附页 [C181][C183][C3000]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C2975 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\contract_29d.txt | 07c4b48718289c1e241f7f3e12985108677c9955f6d5b40c9b6b470d0f8e8fc2
C2977 | sha | T5\cl1329_keyan11\primary_29a\plane_29d\records\routes_29d.txt | 79ec199cf5027abfa18500cd3dbd1723924fd4c215305db58b31159604cdbf12
C2988 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\plane_29d.py | 2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71
C2998 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\HANDOFF_PLANE_29D_r2.md | 5f204999c1a3d9725ae69f523d7a8bd05ac0fab0ffe19c3ff64ae968928ffcad
C2999 | sha | T5\cl1329_keyan11\primary_29a\plane_29d_r2\CLAIMS_HANDOFF_PLANE_29D_r2.txt | 2d54dbf791df2a50a6a6a940450e8257d04d52c606ba526630d40cadd021d622
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_BLOCK_PLANE_29G.md | 58bb626f676096300d59ed1f81d511c5f8a94eace6d6de61e34ca9aec12820b4
C3001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_BLOCK_PLANE_29G.txt | 5c212218453f318ee2bf093a44b94a2e86d7e26bf80d8c61fcc0be33857be7ea
C3002 | sha | T5\cl1329_keyan11\primary_29a\block_29g\zero_29g.py | 3944f9a4969224284f79dc26cb3e93f66f318e345d1051a47c1714f8f02ce55e
C3003 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\zero_29g.txt | 7977370086fe61c044077d0041603e686ffec5e3d1dcff17c3abe9adfa4f83c9
C3004 | sha | T5\cl1329_keyan11\primary_29a\block_29g\blocks_29g.py | f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4
C3005 | sha | T5\cl1329_keyan11\primary_29a\block_29g\draws_29g.py | c9033a9ed89ad1b2b4bc025bf1f11655f60950c60fd6d789c5df619522d44e62
C3006 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\pre_freeze_29g.txt | 9b0f57f2cd2eec7b4c00b145799217f00a457dd5d9f55c810aec103ffa976dc3
C3007 | sha | T5\cl1329_keyan11\primary_29a\block_29g\reduce_29g.py | 596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa
C3008 | sha | T5\cl1329_keyan11\primary_29a\block_29g\verify_29g.py | 9c92b75124e0bdd2c6f1db56dca94dfe8add87149a050740d938a7dc823c8498
C3009 | sha | T5\cl1329_keyan11\primary_29a\block_29g\gate_k.py | fafeede4a0e31752479749c83ef7d4fd0bf4740b9b7624294efdeff2ef8d20d8
```
