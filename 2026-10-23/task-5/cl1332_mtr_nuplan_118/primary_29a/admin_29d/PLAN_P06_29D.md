# 29D　MTR nuPlan 开发首笔行政分路接收验收计划 [C4400][C4500]

Tier 1 - 本机只补行政接口。错把接收人当日志保管人或把观测当独立参照，会给后续审批错误依据。缺件留空，原门和证据保留 [C4400][C4501][C4510][C4511]。
Action: none
台北 2026-12-29 00:31。原 118 岗。本机 primary_29a/admin_29d。第 07 版 research-core、research-analysis 摘要见第零步第 13、15 行，沿核对纪律 v4 全文。无现场查询、读取实件、预约、启动、评分或外部费用 [C27][C1800][C4404][C4405][C4400][C4401]。

## 第零步与未覆盖范围 [C4400][C4401][C4100][C4101]

新单、旧单、前次交接 r2 和原把关复核各核正文、回执摘要、填时记录、末行。原稿当时未能具名。本次第 3 项明确本岗为工程接收人，统筹负责对接权威本，尚不能据此认定保管资格。两时点无矛盾。原 29A 已验选卷和临启审核，沿用原记录。只增补尚无最终请求时的分件接收、缺项与配对，原测试不重做 [C4402][C4403][C3036][C3037][C4405][C4500][C4501][C4502][C4503][C4504][C4505][C4124][C4525]。

## 验收程序和独立预期 [C4406][C4407][C4408]

本目录 ADMIN06_29D.in.json SHA-256 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6，receive06.py SHA-256 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33，检查脚本 accept_d.py SHA-256 43c7c24209841852d8943e35fc2e3efb7bbd42c9b8fdc9c38a25cf4cd9cd7110。五项共用此脚本，按 python -IB -X utf8 传入脚本名、自身摘要、填时计划摘要和旁证摘要。独占写 records/accept_d.txt，逐项列观察和预期。首尾核摘要。原模板和 witness 只取已准普通候选字节，不解引用路径。原 prepare 仅载入定义，desk、admin_link、entry29 仅用所列纯函数。设备与软件仅传虚构回调，输出按完整字典比较。预计 11 项正向观察和 11 项单错拒例 [C3126][C3127][C3201][C3206][C3322][C3323][C3324][C4120][C4125][C3328][C4406][C4407][C4408]。

- D1　accept_d.py。按原行政口和首行模板，预期账户通道说明、首条约定、解释器、两父引用相符。双卷与环境回调各一次，双卷只接原两父及 control，软件只接原 bundle。仅把软件观测类别换为 initial，拒 not_a_measurement，回调次数不增 [C4506][C4507][C4511][C4518][C4524][C4408]。
- D2　accept_d.py。只交双卷，预期 disks 单独为 STRUCTURE_ONLY，其余为空。只换首轮 evo 的底层身份使其与 home 相同，拒 topology。仅改独立投影摘要，拒 binding。无需日志或软件先到 [C4501][C4508][C4519][C4407][C4408]。
- D3　accept_d.py。独立期望无凭据时只留观测，单独期望只留期望。两源同值时 runtime_match 为 PAIR_ONLY。不把测值倒填期望。只换期望的原回执摘要使两路同件，拒 same_receipt。只换期望的来源使其同源，拒 independent_source。只换观测中一个模块摘要，拒 runtime_difference [C4510][C4513][C4514][C4526][C4407][C4408]。
- D4　accept_d.py。独立委托为空，初始对账留空。另有委托及一致双端头时只收初始结构。只换保管人为接收人，拒 holder。只换接收人为保管人，拒 route。只改单侧前缀，拒 heads。均用虚构投影，不打开日志 [C4500][C4502][C4511][C4512][C4515][C4520][C4407][C4408]。
- D5　accept_d.py。本次虚构样例两卷末可用块各 225000000、315000000，块长 1000。写扇区增量 home 为 2、evo 为 5，二者按虚构费用均足，原优先小写量。缺费用凭据时预期只核日志相配，无选卷。费用齐且软件未到时预期 PC_LAYOUT_ONLY，主 home、备 evo。全齐只增加软件配对。只改独立文件号，拒 file_identity。只换费用所属批，拒 layout_group。输出仅限步骤、接收岗位、各支状态与主备代号 [C4504][C4509][C4516][C4517][C4521][C4522][C4523][C4527][C4528][C4529][C4407][C4408]。

SUPERSEDED-OK DISPATCH_PRIMARY_29A_r2.md 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4100]。
SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29A_r2.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4101]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4402]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A_r2.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4403]。
SUPERSEDED-OK REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3036]。
SUPERSEDED-OK CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3037]。
SUPERSEDED-OK prepare.py 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3126]。
SUPERSEDED-OK desk.py 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3127]。
SUPERSEDED-OK witness.py 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3201]。
SUPERSEDED-OK 01_s06_f3.in 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3206]。
SUPERSEDED-OK BINDINGS_0607.in.json 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3323]。
SUPERSEDED-OK admin_link.py 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3324]。
SUPERSEDED-OK entry29.py 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4120]。
SUPERSEDED-OK accept29.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4124]。
SUPERSEDED-OK DELTA_P06_29A.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C4125]。
SUPERSEDED-OK DELTA_ADMIN_28.txt 仅作原单指定的先前行政依据、候选和已收接点，保留原版本 [C3328]。
```claims
C4400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | cc7deb3fff338cfb0c22d0c5b7ca625222d39a9467ae3739d15739f868e6eed8
C4401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_FOLLOW_ON_29D.txt | 995b87fc071b56f24b37029e44e51b660beede7225663a572f147649a5056e35
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C4101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C4402 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C4403 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_HANDOFF_P06_29A_r2.txt | 4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d
C3036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C3037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt | 3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3126 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C3127 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3324 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4120 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C4124 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 619a73267cc2897cb373e5244813d783f8a49ed5ef40279e852eb3c0f31f4b46
C4125 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\DELTA_P06_29A.txt | 05ffb72e41ddcce6152b7fddaa1b4fbb9db0b6f288d89a54f988560613173240
C3328 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 94028bae30435a83d06f3b70ab2da683b7b82d1903338248d305f00fdfb988f6
C4404 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\step0_d.py | 6fc473d802a7869a764e87cfdb31f9e39ad770c69ffb6fb770b369d6f5cedcf1
C4405 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\step0_d.txt | 4230916d3ae4409245d0fd202ed42b3713009abb47541489f915d458ea669221
C4406 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6
C4407 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C4408 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\accept_d.py | 43c7c24209841852d8943e35fc2e3efb7bbd42c9b8fdc9c38a25cf4cd9cd7110
C4500 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 8 | contains "MTR nuPlan 118 原岗兼本笔 241 行政交接的具名工程接收人"
C4501 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 8 | contains "没有独立来源保持空项"
C4502 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 8 | contains "由统筹负责对接日志权威本"
C4503 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 4 | contains "只做缺口，不重复已收测试"
C4504 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 19 | contains "返回 PC_LAYOUT_ONLY"
C4505 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 20 | contains "最多返回 PC_REVIEW_ONLY"
C4506 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 4 | contains "241 原受托账户、原行政口"
C4507 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 33 | contains "只从该步原增补件的 spec_template 取"
C4508 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 51 | contains "分区名不代设备"
C4509 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 55 | contains "按块设备写扇区计数之差乘 512"
C4510 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "原环境岗在当次实测之外独立确认的完整运行源"
C4511 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 29 | contains "只有原保管方有权核末号和前缀"
C4512 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 59 | contains "禁打开、列名或哈希日志"
C4513 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "原业务模块只按既有搜索路径定位并核源码摘要"
C4514 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 40 | contains "source['origin'] != actual['origin']"
C4515 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 100 | contains "head == keeper['station_head']"
C4516 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 31 | contains "v[k]['writes']"
C4517 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\accept_d.py | 112 | contains "point(5,12,3),point(10,14,8)"
C4518 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 71 | contains "not_a_measurement"
C4519 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 78 | contains "if packet is None or reference is None"
C4520 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 143 | contains "if authority is None"
C4521 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 232 | contains "layout = entry.preview_06"
C4522 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 235 | contains "return dict(step=SCOPE"
C4523 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 16 | contains "每笔须负责人另批"
C4524 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 2 | contains "PC_ONLY_UNISSUED"
C4525 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\accept29.txt | 47 | contains "No on-site query, approval, deployment or issuance."
C4526 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 47 | contains "runtime_difference"
C4527 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 135 | contains "相同项合一次，冲突停"
C4528 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 229 | contains "layout_group"
C4529 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 8 | contains "按原通道、原模板和现有预检"
```
