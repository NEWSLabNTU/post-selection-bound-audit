# P12　29G 平面分块与重抽小例交接 [C3000][C3001][C3013]

Tier 1 - 本机已把原块逐轴判别、二维求解和下界归约接在一起。只覆盖人工小块，未作真实定性 [C3000][C3004][C3007][C3013]。
Action: none

## 1　第零步与接续范围 [C2902][C2998][C2999][C3000][C3001][C3002][C3003]

29G 派单和 29D 修正件的相邻回执存在，末行通过，填后摘要与实件、来单相符。第 07 版两技能、纪律全文、指定程序和方法核同。29D 修正交件第 35 行明列逐块省轴、继承与缺证计数尚未全接，未见与续办理由相反的证据。前次首错和修正件均原留，不复跑旧验收 [C181][C183][C2902][C2988][C2998][C2999][C3000][C3001][C3002][C3003][C3017]。

## 2　原块定列和下界归约 [C16][C17][C181][C183][C2916][C2988][C3004][C3007]

在原平面修正件与共用程序的导入环境中，一次传一格、一个世界、三颗同序的人工 Row。调用 blocks_29g.prepare(rows)，把布局与按景次数元组序列交给 reduce_29g.series。返回原点、逐抽明细和不含原点的计数。列与计数入口分别见前件第 71、129 行和后件第 100、140、149、159 行 [C3004][C3007][C3008][C3017]。

- 逐颗按速度组和 CG 或 N6 是否出手分块。同颗同折参数须一致。只取该块实际出现的折，沿 book16.axis_rule 分轴检验岭、十进制网格整数交叉乘积及出手块内 CG 关闭位置的先验。三项全满足才省该轴。保留原 S 赢家、位置、出手、分数与位移，核保留轴字节。Frozen.draw 只替换帧次数，原列及缩放不重定 [C16][C17][C183][C3004]。
- 第二步在出手块用 CG 两轴、N6、底和直接修正截，未出手块用 pG 两轴。第三步接完整 W、乘系数的 D 和 T、应保留的原 pS 轴。实际调用 plane_29d.fit，第三步另从原坐标 W 单列权重一出发。可行点取较低误差上夹，证书取较高有效下界，二者允许来自不同候选。归约再核相同块、点和证，第二步逐块取本步和第三步下界的较大值 [C181][C183][C2916][C2988][C3004][C3007]。
- 空块沿原点权重，贡献零。显式缺证的步骤用零下界，V 的误差上夹照扣，抽次照留。分截沿全体三颗的共同次数分母。缺证、第二路线、继承与超限分别计，超限比较继承前各自的点与界。重复次数可复用同块同次数的求解，归约仍逐抽保留 [C17][C181][C3007][C3013]。

## 3　验收计划、首次输出和未覆盖处 [C3008][C3010][C3011][C3012][C3013][C3017]

PLAN_BLOCK_29G.md 第 2 节逐项列原文、手算、正例和只改一项的反例。计划先过文证，再运行一次 verify_29g.py。脚本及五件模块前后摘要一致，退出零。下列行号均指 records/verify_29g.txt [C3008][C3010][C3011][C3012][C3013][C3017]。

|人工例与原输出 [C3013]|结果 [C3013]|边界 [C3008]|
|---|---|---|
|逐轴，第 17–70 行 [C3013]|三颗各四窗共九块。低速出手块只出现折零与三。首颗两折尺度比相同，关 CG 的窗仅纵轴末帧非零，只留纵轴。另两颗分别因岭和比值不同保留两轴。次数二零一一使折三消失，三颗实际送入求解的列仍与原块相符，见第 33、49、65 行 [C3004][C3013]|此组核九块的分组及列，逐颗求解低速出手块。人工列已给定，未证明真实 S 来源 [C3008]|
|手算，第 71–88 行 [C3013]|对手只能沿横轴动，纵向目标五、二，V 误差三、一。两步点差均为 3/2，三抽为二、一、二。九个空块保留点权，分母均为六，未计缺证 [C3008][C3013]|三抽按计划固定，含一次重复，未取随机样本 [C3010][C3013]|
|下界，第 89–99 行 [C3013]|给第二步合法松界零，三颗均继承第三步界五。再依次只撤第二步、只撤第三步、两步都撤。后者出手块贡献负三，未出手块为一，平均负一。四笔共缺十二步、九块、三抽，继承六块，超限四抽，第二路线标志三抽 [C3007][C3008][C3013]|人为撤证只验收件和计数。缺证标志按约定表示两路均无证，未观察到两路求解实际失败。伪证直接拒绝 [C3007][C3008]|

共八项单错按预期拒绝。第 67–70 行为网格、赢家、先验末位及原序，第 87 行为抽次总数，第 97–99 行为虚报下界、帧次数错配及点被替换。第 110–112 行记通过、后摘要及退出码 [C3008][C3010][C3013][C3017]。

**完整抽次**　已接给定次数的内存归约，未跑完整抽次，未证所有数值困难块的求解精度或全链计数 [C181][C3000][C3007][C3013]。

**真实来源**　未收真实逐折参数、出手位、原先验与 S 选择的独立来源证明。三颗同序检查不代替同窗同世界真实目标核源 [C183][C3000][C3004][C3008]。

**现场适配**　未接站、未开实物、未接现场读写或启动真实演练。原域仍待本人决定。本件不据小例给出科学判定 [C3000][C3015][C3017]。

## 4　版本差异、前提底单与破坏性命令扫描 [C2902][C3005][C3006][C3007][C3014][C3015][C3016][C3017]

冻结前先记原因，另存 reduce_29g.py 取代未运行的 draws_29g.py。唯一差异在第 112 行，去掉超限计数须有证的前置条件，缺证取零界时仍独立比较缺口。原稿、原因及逐行差异见 records/pre_freeze_29g.txt 与 records/audit_29g.txt 第 180–193 行。未在验收后改判据 [C3005][C3006][C3007][C3010][C3017]。

原样附 records/session_29g.json 与 records/audit_29g.txt。来源为本岗 Codex 本轮至取页点的命令和文件事件。扫描第 17–93 行共二十三条命令、九个新增事件，未命中破坏性命令或直连。第 94–151 行逐件列前提与支撑节号、背景、工具。第 271–292 行列源码调用与文证工具。无服务器命令、SSH 行段或本次应有而缺的指定件 [C2902][C3014][C3015][C3016][C3017]。

取页后手补采集器后摘要、底单保存与回读、audit_29g.py 与原输出、本文新增及摘要、gate_k.py、相邻文证与 records/gate_end_29g.txt。扫描未覆盖 V8 编辑、解释器及原生库隐式加载、其他会话和系统进程 [C3009][C3014][C3015][C3016][C3017]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md 本单指定第十六版与签字附页并用，冲突按附页 [C181][C183][C3000]。

```claims
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C181 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C183 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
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
C3010 | sha | T5\cl1329_keyan11\primary_29a\block_29g\PLAN_BLOCK_29G.md | e32071ff3b4d9238129228d8f78dca0b5a48f705a6a01c95c3abf7a2c821a109
C3011 | sha | T5\cl1329_keyan11\primary_29a\block_29g\CLAIMS_PLAN_BLOCK_29G.txt | bde51911f280657c6d3309fcaa2b7b5bf0695615826e55062017d953fb13d922
C3012 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\gate_plan_29g.txt | 81fac00a95a9c93e7591b3b861d763c6a9644b9fc59c67b9de85376ba9ab376f
C3013 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\verify_29g.txt | c0a06e6e8fe9b24b632b6e0fad77adcbb785036e4f137c894193eea00684d115
C3014 | sha | T5\cl1329_keyan11\primary_29a\block_29g\pages_29g.js | 26366e73bf21610621f97d5a945a811705d82264d2f891c8c06ec067e20a9f8f
C3015 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\session_29g.json | 80df5253febeaad12f89117a5779d8e157c9cf1e13479a07b7bbed85416ddc25
C3016 | sha | T5\cl1329_keyan11\primary_29a\block_29g\audit_29g.py | 0023183657df74b476b1984000a3c1ede807e99f2ce254205dbb59c39ba16e5f
C3017 | sha | T5\cl1329_keyan11\primary_29a\block_29g\records\audit_29g.txt | 95da70a94c706b024ca32ad41be502bcbf0ac530feb0fcf07e8062dfb11f54f0
```
