# AutoBot、NDPNet 的速度对照　合成验收记录 [C01][C76]

Tier 2 - 低层口径、重抽分母和基线相减均会影响科学读法。只核收可复查的本机合成准备 [C01][C66][C76][N01]。
Action: none
台北 2026-12-26 15:37。依据负责人分工收科研（11）第三批的数组候选、合成验收与取数需求。实际数据上的差异还没有估算。本单不授予读取、接站或封存权限 [C01][C27][C41][C76][C77][C78][N01]。

1. 验收计划和交付回执通过，37 和 44 项，去重 44 件。本次独核候选、样例和原测试版本，原运行记录为 276 项，退出 0。摘录辅助初次有整数加数组的错误，修订为行号数组，原输出、诊断、差异、另名输出都保留，未改科学判据 [C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14]。
2. 统筹未重跑执行方的程序。另从合成常量用分数复算训练折第三切点、同抽分母、四臂及差值和两种回退。两格各两种分组，18 列各核点与五抽，合计 432 项。另核 16 列两端合计 128 项。记录与独算相合。独核的 1e−12 只用于小例对照，不改实物容差 [C05][C06][C08][C13][C14]。
3. 两组替身的 H 在最低三层分别为 −5/8 和 5/2，固定阈值下同为 9/5。换组可以改变方向。最低三层是主复核，速度严格小于 0.05 米每秒单列，均含评价中的不可换窗。必须直接比较同抽的 H。低层回退后，修正臂的总收益等于校准基线，相对校准增量才等于零。W2 不能单独检出共同漏减基线，须逐窗对 W1 和 W4 [C01][C05][C06][C08][C13][C14][C66][C67][C74][C75]。
4. 交付只覆盖三颗齐的合成输入。真用须核旧格原许可、窄表、原资格、逐窗键序、各格原精度切点和原抽号身份。AutoBot 的 W2 本次仅有派生对照，十层原计数未证，历史表按原约束只放一件。缺真实出手位不作出手归因。MTR 的同题在合并后照本人同意的事先页另办。旧格不动，没有由此取得新读授权 [C01][C66][C74][C76][C78][N01]。

```claims
C01 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\B3_SPEED_SYNTH_20261226.md | eea60336b12cf83298b68b45cbbfd5301a5810e0425685f84f7f1667842c363e
C02 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\CLAIMS_B3_SPEED_SYNTH_20261226.txt | 4309dd509816359dba5ef17078b5814215fe2ee4b417b986f8bdc582120980c3
C03 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\PLAN_B3_SPEED_SYNTH_20261226.md | 95fbc772c0bde607a65daf09e6baad4234594edcf2e1a07f65a90878e51276e5
C04 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\CLAIMS_PLAN_B3_SPEED_SYNTH_20261226.txt | 647e05de583d76b97b0ec0fb606b6c6c98c22202f09b354cdcb04b3412f31f8f
C05 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\speed_arrays.py | 1ab0e8c5a60a63f3afd7553b4b9ed599f5d7bc71ac3c63ea2155543b2a591686
C06 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\fixture.py | 0eb8ab82ed7d3c92f068f9443b35d94d0815fbe289aa806de4acd055f91ed3f2
C07 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\check_speed.py | 43f7ef77ae99fa2edce953b25d027f3833049b606827a1f55cf219e8ea91bbe0
C08 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\check_speed01.txt | cd8e6b700b65a1a7b029504888806cf798590a57dc702d7b2aec98dd74fe41b5
C09 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\excerpt01.txt | 2be1689a04a4d1cbe16817b3dcfafcba8e2f676307d4822ae040bbf64a71ac78
C10 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\viewdiag01.txt | 6742e2e52d5db796fdfd153e7bdefe23f570b0eb2beaf9342011c32d30381de9
C11 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\repair01\reason.diff | 37d86a4489e6a1271cc9ffb2ea47444bcf8410595e5c513c427a6b24260a0768
C12 | sha | T5\cl1329_keyan11\b2_1226\pc_b3_speed_synth_1226_01\records\excerpt02.txt | 330737f7b382324c541b851a8a80a4098c318afa285363c664127bfd83c8f8b7
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_B3_speed_fixture26.py | a2c20fd9303134ece5fcb07731953d5998dc2795d626b4c0ff79b796a7185c4a
C14 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_B3_speed_fixture26_01.txt | 9e07cfcc40106371562629c9fdfb6c2072fdcf666f49f17d69ddc830e01e0f84
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C66 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\OPINION_STATIONARY_MTR_WOMD_20261226.md | 756a2cafd6838b2f634359d4970af5347655dea19d76663b6939d19170942420
C67 | sha | T5\cl_mainline_private_20261226\review_stationary_20261226\CLAIMS_OPINION_STATIONARY_MTR_WOMD_20261226.txt | d9410622998cc5cea4da1dd40e39e560185ae3b714bee38273bcc2b5c49b104e
C74 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_COORD_STATIONARY_BEFORE_06_20261226.md | efaa0a8ba0c70e9f6579976e6a38313e9db6d0daddb8bba1923636a654dc9402
C75 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NOTE_COORD_STATIONARY_BEFORE_06_20261226.txt | da082a650d1c3c2f3a4f3cdb03ca5315bee1b8474bc88996186d80906d78c56e
C76 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_B3_SPEED_SYNTH_20261226.md | 2b5d1babe4d54ac4a6f8eee20c8a644863b4e84062f37c6dbd5bd29ac9ac98b3
C77 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_B3_SPEED_SYNTH_20261226.txt | 3cef781b71e04c55f3750313ee4dc0657935be4089ef34e04a3c09017995935e
C78 | sha | T5\cl_mainline_owner_20261226\OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt | eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5
N01 | nocode | 本次统筹的分工、工程排期、验收边界与后续办理建议
```
