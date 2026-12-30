# P12　四格送批前程序与缺项　29A [C2900][C2901]

Tier 1 - 原域演练与额外一次真值读取分别待批，当前仅本机纯合成 [C2900][C2903][C185]。
Action: none

**第零步。** r2 正文、相邻回执绑定及末行、四件指定依据相符。四格合成、回读更正和学生正控的覆盖与本次补缺理由相符，未见矛盾。第 07 版与 v4 核对见 records/zero_main.txt [C2900][C2901][C2902][C2903][C2904][C2905][C2907][C2909]。

**一版四格。** 本岗 mechanism_common_r16_synth_1228 下 launch16.py 第 28 行调用 accept16.py 的 run。原五件程序及摘要按文末 C16、C17、C2915–C2917。book16.py 第 21、49、190 行造含人工目标的行、换布局、做同轴拟合。28B 仅结旧回读量纲差，28C 的 student28c.py 与 run28c.py 另核学生正控、一般二维学生及单臂，未证一般二维多臂联合解 [C12][C16][C17][C18][C260][C261][C500][C503][C520][C521][C2905][C2913][C2914][C2915][C2916][C2917][C2919]。

|原格与普通程序行号 [C1611][C1624]|可接的结构 [C2913][C2919]|送批前仍缺 [C185][C2919]|
|---|---|---|
|AutoBot　旧乙 350–422、cells_g 115–161 [C1611][C1624]|窗键、折、偏移、动作编号、S 行、分折参数线索 [C2913]|原生与替换首选坐标、校准和原场，模式号不足 [C185][C2913]|
|NDPNet　旧乙 261–347、860–864 [C1611]|序号、窗键、折、槽位、外池、动作与首选模式 [C2913][C2919]|按原序分离非标签成员、同版轨迹与实际特征列 [C185][C2919]|
|Wayformer　旧乙 451–508、cells_g 46–52 [C1611][C1624]|b7 键、有效槽和外池、原菜单顺序 [C2913][C2919]|首选轨迹、校准、原特征、可重建的门位。增量非零不能代门 [C185][C2913][C2919]|
|DenseTNT　旧乙 261–347、860–862 [C1611]|与 NDPNet 共用 T1 排列，原账指定统一 B [C185][C2913][C2919]|独立核统一 B 原绑定、分离来源与原特征，不借其他格身份 [C185][C2919]|

**验收计划与前提。** 上述旧读取程序混用误差等字段，不能直接给无真值入口。本机补纯列投影、内造目标与开件记录，先固定新增验收。原程序树、各颗账本与访问次数用途、原合同、特征宽度、门位与全网格效用、场和赢家、阈值及资源仍须按第五版第九节逐格核。模拟成功也不证明真实首读重现。原件与核对记录见文末，前提底单随本次终交 [C185][C2900][C2902][C2907][C2909][C2911][C2913][C2919]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版主文与补充 01、补充 02 第九版、补充 03 第十六版及签字附页并用，相冲依附页 [C2900][C2903]。

```claims
C12 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\records\first16.txt | 6f04ac5ec8c1171bb91adaa6f825c3cbe0636665745acc9f4e77d5c6cab4978f
C16 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\book16.py | 6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C17 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\account16.py | 0ef43c0977cde01e0bb7e64dc78f5722b620b13e864f4b3f712ec5f4c8c93cde
C18 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\PLAN_R16.tsv | bff20f9d4651d4e005b12690642d667ed84628bdc33cbb00be2cec1c590d9097
C185 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C260 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\HANDOFF_R16_READBACK_28B.md | 86b3d938cb804694a9056680b9b2d4c5aa17379eceec990539fdf56c2db6f402
C261 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\CLAIMS_HANDOFF_R16_READBACK_28B.txt | 95889251ba879b5a09e03d12553b38524dd509b5a422d328935b8f57456bb3af
C2900 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C2901 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C2902 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2903 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_SYNTH_20261228.md | a679403f5a95b31c87cacac6df2f817b55d58bb0f93e7ecf4e0e1a072406e17b
C2904 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_COMMON_FOUR_R16_STUDENT_OWNER_28C.md | 12fcd8130428de0227e75764ced5c0f2fe7cc0698815d3644dad10407ea7174d
C2905 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_STUDENT_AND_AUX_28C.md | a2d34fd0f0811bbeeb856e3ebdc9d4ab760c3852f95d787fa771aa0dbf172f73
C2907 | sha | T5\cl1329_keyan11\primary_29a\records\zero_main.txt | de3baf350fce7b6ef128eb10a78ade35e1418a441df508eaaeb5ef0cfa1cc573
C2909 | sha | T5\cl1329_keyan11\primary_29a\records\sources29.txt | d7b54545f7569bc2982238d9f56c1f90286c661123f88ec60db5561341ce6315
C2911 | sha | T5\cl1329_keyan11\primary_29a\records\entry29.txt | 6a526663a3c72d413a58713eefd967dc6fb2bc6c9f0712c7c56040fbb4e902aa
C2913 | sha | T5\cl1329_keyan11\primary_29a\records\ports29.txt | 58c7352ea36368f7c76fbe44eb180f31e730a32e0f839a0ac7a0c51537b4d2a5
C2914 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\launch16.py | 8df6b5f3b6a0f9e317adf9f591c0ac17907449570ba004c0b9da455ea196a861
C2915 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\accept16.py | 2c512d7752283bfae11fa8337933849d9b1556e276b6f4744d156acb266ec484
C2916 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\exact16.py | 377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc
C2917 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\oracle16.py | e39ec44a650abb231fb5b3dba0d3de2b9866f98c0fcd8ce78e74aea54558e791
C2919 | sha | T5\cl1329_keyan11\primary_29a\records\contract29.txt | 3e45a7209e3f1bf6c7f46ec6f00f092274d9827e18ebac04145bc142267955ac
C500 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C503 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\run28c.py | 3f9317482255ece0fb6b71f9e0860e4c5c5b529425bede9ceed924e30c28f7df
C520 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\HANDOFF_STUDENT_28C.md | f5bfe271efb69412b6cd7d34485f1ea5668e77272fead6187f86b8aa55309975
C521 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\CLAIMS_HANDOFF_STUDENT_28C.txt | 8aa1993f31c7694e78311f8883d9d9df994e6977994701e2bb19d064097b9c69
```
