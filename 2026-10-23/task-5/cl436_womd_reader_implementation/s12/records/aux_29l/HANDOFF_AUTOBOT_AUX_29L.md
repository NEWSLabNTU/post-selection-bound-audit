# AutoBot 29L 原格式单格投影与验收停点

Tier 1 - 本机原格式投影和人工核验。实物执行另行核发。
Action: none

## 第零步及适用范围

29L 原件、相邻 PASS、填后摘要、负责人原话、两技能第 07 版和纪律 v4 已核。此次只办理第 2 项 AutoBot 单格。原 28K 及共用比值代码保持原样。[C01][C02][C03][C04][C05][C06][C07][C08]

## 给科研（11）的导入约定

将本目录和已认可的 `aux_nd_28k_pass`、`aux_nd_28k`、`aux_nd_28j`、`aux_28i`、`aux_28i_key` 放入原导入根。需要比值时另放 `aux_ratio_29b`。输入是受托端已经持有并核过的同批原表行流，禁止给文件名或把独立原轴从本格遍历次序重造。[C05][C06][C07][C08][C09][C10][C11]

```python
from autobot_projection_29l import AutoBotProjection, Rows, SeedRows, reduce_autobot

projection = AutoBotProjection(
    source_bound, arm_held_and_allowed, window_held_and_allowed,
    take_raw, ratio=ratio_authorized,
)
out = reduce_autobot(
    approved_scope, projection, ("A25", "A26", "A27"), support=bound_original_groups,
)
```

`source_bound` 是原 28K Bound，和独立的 `approved_scope.bound` 交换核对批次、格、原轴、颗门和原抽。回调 `take_raw(arm_fields, window_fields)` 仅消费一次，返回原三颗顺序的 `SeedRows(seed, passed, arm, window)`。每个 `Rows(batch, seed, role, rows)` 接受原来据其获准用途持有的行流，role 为 `ARM_GAINS.csv` 或 `window_quantities.csv`，未请求窗表时交 None。实际版本、持有字段、文件角色和逐行来源必须由原保管方预先确认。程序逐键逐折重排至独立原轴，原抽号、重复位置和未过颗保留。不读旧动作身份表、他格、轨迹、误差或任何文件。[C05][C06][C09][C10][C11]

## 已定位字段及缺项处理

- A25 用原臂表的基准、S／N6 增量与总量、S 原全动作行。本岗以原写端的 S0、D、R 顺序和同窗已持的 `L_w`、`n_occ`、`replaceable` 核行区间。S 行保留原记录含义，N6 仍为增量非零代理。当原 S 行或物理区间依据缺失时，A25 该项留缺。[C06][C09][C12][C13][C14][C15][C16]
- A26 只收已证的原四格掩码或同版同集依据。直接掩码分支可以不取窗表。同集分支用同份合法计数。缺两种依据时只留 A26 缺项。A27 用原窗表 `nR=14*L_w` 和写端全列核资格，只在可换窗入原三层。缺 S 行仍给层内可证增量，CG 不补出手率。[C05][C06][C09][C12][C13][C14][C15][C16]
- 原窗表 `H_top1` 已有写出定义，含不换的上界，正式用途仍需该列已在同次获准行流中。比值接原 `ratio29.ratio`，沿同基准毫米、原颗门、实际可换和同抽配对带。没有这份同批列就只报比值缺项，不补读。交接前从同一 ARM 行核 S 和 CG 增量加校准与各自总量相符。[C07][C08][C09][C12][C13][C17]

## 验收停点和待核

首轮已核一次回调和人工两类共二十四行各一次，随后测试器误把 A25 输出键写成 S-N6，原程序使用 S-k。已留原输出、诊断和差异。另版只改测试器这一处引用，唯一一次复核观察到 A25、A26、A27 正例输出与预期一致。随后的比值点值在精确比较处拒绝，原返回与手算值相差一个浮点相邻步长。重抽带、缺列分支和六项反例尚未执行。按 v4 停在此处，没有放宽判据或改投影。该程序可供审阅及导入，尚未完成验收。[C03][C09][C18][C19][C20][C21][C22][C23][C24][C25][C26][C27][C28][C29]

实际同批产品版本、原保管方本次核准的臂和窗表投影、独立原轴与抽号、颗门，以及 A26 原组凭据均未接。当前本机材料没有现场命令、实物确认或研究结果。文件范围、命令和首证停点见 C30。本件不另转发。[C01][C03][C09][C18][C30]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_PARALLEL_29L.md | 4c9fe8cf9fa5fb2584e53668eb9e236887da3719c91a0ebcc02d11ffb9237f41
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_PARALLEL_29L.txt | e40b14edeea9eac7f7de41138c58d6ef7e41a8c819a476aaa501ce653371bf76
C03 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C04 | sha | cl_mainline_coord_resume_20261226/takeover/records/owner_aux_29l.json | 6e26bd29e13ba275e853521550eb6cdafb2dfff7461a13347aebe4d4432e14df
C05 | sha | cl1329_keyan11/aux_nd_28k_pass/one_pass_k.py | fe0e0479c1818d461e14b99e179bdf5ab442fc9530a947c8247959ef40364b0c
C06 | sha | cl1329_keyan11/aux_nd_28k/cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C07 | sha | cl_mainline_coord_resume_20261226/takeover/ORDER_SEPARATE_CELLS_29C.md | 017b2aa7378f5f0517b34a5918799eba59b5c274cbab0d2a78544041557340f0
C08 | sha | cl_mainline_coord_resume_20261226/takeover/aux_ratio_29b/ratio29.py | 35465665c28881e8ad9c2d6765aa79ae796e5289b485e5e818e582c127e9f03a
C09 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/autobot_projection_29l.py | 2f72545e64663eeb69f93cd0dd532649835b7266d2ccf6fa6cc3416862384853
C10 | sha | cl1329_keyan11/aux_nd_28j/cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C11 | sha | cl1329_keyan11/aux_28i/aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/arms.py | acdae238b5a855b1fe33fb16c459f98e7734fc0885dc76a437516819662f8bb7
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py | c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C15 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
C16 | sha | cl1329_keyan11/aux_nd_28j/reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C17 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C18 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/PLAN_AUTOBOT_AUX_29L.md | f86e5d26df059e47357be3ec6eae3221495d4efc9e28772f80233a84ecce550e
C19 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/check_autobot_projection_29l.py | cf15462870261e4aa5256da5febd436339ac4db5b3108e506f41ba51df8a6f8e
C20 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/first.stdout.txt | a29bdcfc02e8697d739d7ebf34ac1391bbff739cfdd88f1f16e13ffb89a4b365
C21 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/first.stderr.txt | 5c450bc5d753e755dbc82bd397abc6c94edabd28c413fc1c85434d712b5fd4af
C22 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/first.exit.txt | 4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865
C23 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/a25_output_key_diagnostic.txt | e95bf8f26c042fd24b02383aa736dd07eaa987850a4cecf6a05fd83c7ced6114
C24 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/check_autobot_projection_29l_r2.py | b77a5f8bc34d0de3b6c0111078399dd2e9fc686daec99c398df8b60720bbcfb7
C25 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/checker_output_key.diff | e1c1ea86a0dbf675a6ac794c7a00450be96f503003ce281313a1c833a384536d
C26 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/r2.stdout.txt | b00ee9ba72aac0e8ad8b6dc11858c91399b12069998ee1dd0b118481aa854b66
C27 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/r2.stderr.txt | 9b23712c95537cff2d97927846022ae74b60a0667896038e961e169b627ff521
C28 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/r2.exit.txt | 4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865
C29 | sha | cl1329_keyan11/aux_28i_key/aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C30 | sha | cl436_womd_reader_implementation/s12/records/aux_29l/records/command_scan_29l.txt | a22dc95236806d106bb574b6039a0106ef7b318fbfdc863a25c4be0a204bb95e
```
