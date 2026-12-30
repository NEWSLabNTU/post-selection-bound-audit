# 29D　MTR nuPlan 开发 06 判定行政交接 [C4400][C4500][C4530]

Tier 1 - 本机增量。错把接收人当保管人或让实测自证会误导后续审批。保持独立来源空项和未发状态 [C4400][C4501][C4510][C4511][C4559]。
Action: none
台北 2026-12-29 00:33。第 07 版 research-core 和 research-analysis 摘要见第零步记录第 13、15 行，沿核对纪律 v4 全文。本次只接首笔 01_s06_f3，无实际采集、预约、部署、评分或外部费用 [C27][C1800][C4404][C4405][C4554][C4558][C4569]。

**已可分路交审。** MTR nuPlan 118 原岗是本笔 241 行政工程接收人。统筹对接日志权威本。真实保管权与独立环境原件仍待确认。先由原保管方交权属、权威本身份和完整对账的行政证明，资源与软件准备可各自先接，不等最终请求。真实权限、时窗、原件认证仍由原持有人负责 [C4500][C4501][C4502][C4510][C4511][C4531][C4535][C4412]。

## 0　第零步和原边界 [C4400][C4401][C4404][C4405]

新单与旁证、前单与旁证、前次交接 r2 与旁证、原把关复核与旁证，分别核原摘要、填时摘要和末行。另核纪律原文、版本表及两技能。前次第 26 行接收人待核，本单第 8 行明确本岗。该任命只补接收一端。原件未报告本笔已获日志保管权或独立环境提供人，前后无矛盾。四笔继续按 06 判定、06 评分、07 判定、07 评分逐笔核准，前笔收清再接后笔 [C4100][C4101][C4402][C4403][C3036][C3037][C4405][C4500][C4523][C4567][C4568]。

## 1　可审候选与原口 [C4529][C4406][C4407]

本机目录 T5/cl1332_mtr_nuplan_118/primary_29a/admin_29d。候选 ADMIN06_29D.in.json，SHA-256 0c41ca60f6986ca5ac20a2c48c64eb17913abc895096ce0a41030d09849f47a6 [C4406]。新接点 receive06.py，SHA-256 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33 [C4407]。增量和分工见 DELTA_AND_INPUTS_P06_29D.txt，SHA-256 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5 [C4412]。

- bind 接候选与八件原字节。原 PREFLIGHT_241.in.json 的原受托账户、行政口与首条约定不变。BINDINGS_0607.in.json 首行和 01_s06_f3.in 给本颗本用途、控制根和软件包。沿原 witness、admin_link、prepare、desk 和 29A entry29。只比候选中的字节与引用，不跟随引用查目录、日志或数据 [C4560][C4565][C4506][C4507][C3322][C3323][C3206][C3201][C3324][C3126][C3127][C4120]。
- source_part 只接双卷、软件实测两类回调。双卷只给原父目录与控制根字符串。软件只给原 bundle 引用，若后来另准，须用原 worker 环境和原 measure 边界，业务模块只按原口定位。本机只提供虚构回调。没有实际采集器、请求字节或发送器。不能从此口取初始对账 [C4561][C4518][C4513][C4566][C3201][C4408][C4537]。
- receive 可按单路交虚构材料，也可合并已独核的同批投影。原通道先认证并由独立方固定来源、原件摘要、投影摘要与同组依据。原件摘要不能换成 admin_link.pin。group 仅关联同一批证明，不占用操作号。缺包或缺独立凭据该项为空，错配拒收该次提交。身份真伪、权源、时间有效性均不能靠此函数自行认定 [C4562][C4564][C4519][C4501][C4412]。
- 原 29A 选卷仍接相配的日志、卷和费用。临启 review_06 继续单独保留。新接点只返回步骤、工程接收岗位、结构状态、配对状态与主备代号。程序不提供启动或准入结果。本次没有调用临启口、重跑前次测试或取得现场读数 [C4503][C4504][C4505][C4521][C4522][C4124][C4125][C4525][C4554]。

## 2　各方尚须提供的凭据和接受条件 [C4412][C4502][C4511]

|来源|供件与核对条件|不齐时|
|---|---|---|
|统筹与原日志保管方|先核当笔保管权原据，交独立证据摘要、具名保管人、PC 权威本定位、对应来源、接收人和同组凭据。既往写入记录和本次接收任命均不能代替 [C4531][C4559][C4520][C4412]|初始对账留空，不认定具名保管人 [C4544][C4545]|
|原保管方|在其原有权限内核 PC 权威本与站端本笔对应件的完整前缀。两端最大显式号、长度、前缀摘要须一致。另交实路径、设备号、文件号、长度和写权的受托投影，长度须与头对应 [C4532][C4515][C4412]|不接受单边自报，前缀不合即拒。无真实日志内容进入接口 [C4511][C4512][C4547]|
|原受理方|将来只按独立许可对保管人点名的一个普通文件交元数据。须与初始证明独立来源、不同回执、同组同件，并核普通文件标记与上述五项 [C4512][C4533][C4412]|缺证不记同件，文件号不合即拒 [C4552]|
|资源岗与保管方|两父目录同段两次解析、权限、底层设备与计数，控制根随 home。只支持已证单一底层且彼此独立。另按义务交完整的承诺、并写、日志增量和已体现量，日志归实际卷，原程序去重和计费 [C4508][C4509][C4527][C4534][C3328][C4412]|无日志仍能核双卷结构。无费用不出主备，第三卷未另证不沿此口计算 [C4538][C4548][C4412]|
|独立环境岗与当次受理方|原环境岗交独立期望，另交同组不同源、不同回执的观测。均含主机、解释器、Python、NumPy、h5py 版本及完整模块的路径、实路径和摘要。两件到齐才调用原 runtime_reference [C4510][C4513][C4514][C4563][C4568][C4412]|单件只收结构。不得倒填期望，不证明实机已加载 [C4501][C4541][C4542][C4543]|
|另批临启|仍由统筹、保管人和原受理方核独占、未发无在途、无撤销、冲突排除、有效期及原号初始对账。另核判定专批、六件最终读回和授权时点的卷及标签属性。交接与锁内预约分列 [C4536][C4402][C4125]|未获以上凭据，保留所有原停点 [C4523][C4569]|

## 3　验收计划与原输出 [C4408][C4409][C4410][C4411]

检查脚本 accept_d.py SHA-256 43c7c24209841852d8943e35fc2e3efb7bbd42c9b8fdc9c38a25cf4cd9cd7110 [C4408]。计划 PLAN_P06_29D.md 填时后 SHA-256 b396886669eeabfeb08132ca9c4dc3dfeac4935d42a4453f51ab92f1d1b83c63 [C4409]。相邻旁证 SHA-256 cc1ad57f4c645331c6c35ef1db173873cd99d1dd566f7203a9564195a850dfc5 [C4410]。脚本按计划运行一次，records/accept_d.txt SHA-256 799d84c1e694003403600caa71c5ad07d24a392d0dd9909bdc5a4d5d28696d1c [C4411]。第 1–17 行核事前文证和代码，第 18–48 行为合成手例，第 49–62 行复核来源、计划及本身。11 项正向观察和 11 项单错预期相符。原观察与预期逐行列在同一文件 [C4408][C4409][C4411][C4554]。

- D1、D2。两类虚构采集各调用一次。初始对账不得通过测量回调取得，双卷可独立接。物理重叠或独立投影不符拒收 [C4537][C4538][C4539][C4411]。
- D3、D4。环境单件与配对分开，重复来源、同回执与模块变化均拒。无保管依据留空，错托、错收和前缀分叉均拒 [C4540][C4541][C4542][C4543][C4544][C4545][C4546][C4547]。
- D5。缺费用能核文件但不选卷。虚构写扇区差分别为 2 和 5，按原规则选 home 主、evo 备。软件未到也可得相同预览。日志文件号或费用所属批不同均拒。样例卷序不代表现场 [C4516][C4517][C4528][C4535][C4548][C4549][C4550][C4551][C4552][C4553]。

## 4　前提文件与破坏性命令扫描 [C1800][C4413][C4414]

原样附 records/scan_d.txt，SHA-256 4f0f7faab5acc7faf806b2bea3e4afc15b00eb0e90ec3d4abb8079e960efb73c [C4414]。来源为本岗本人会话自 29D 派发到交付前快照。第 2–23 行记录 19 次工具输入、位置和摘要，唯一词面命中是第 21 行新增扫描脚本时的 SSH 字样，对应 scan_d.py 第 211 行的无远程操作说明。第 24–65 行标注前提及所支撑章节、背景、工具和人工补齐。第 66–71 行列命令和边界，无服务器命令、回执或观察时刻 [C4555][C4556][C4557][C4558][C4413][C4414]。

人工补充。扫描未展开动态参数或子进程。既有程序和模板取第 1 节所列原件，原稿和扫描版式复用本会话已存文本。已绑定文证工具按自身设计核所列材料。快照后仅整编本交接、核新文证及文件摘要。所列缺项均为本次未获独立证明，未查询任何站点是否持有文件 [C4414][C4400][C4501][C4569]。

SUPERSEDED-OK DISPATCH_PRIMARY_29A_r2.md 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4100]。
SUPERSEDED-OK CLAIMS_DISPATCH_PRIMARY_29A_r2.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4101]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4402]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A_r2.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4403]。
SUPERSEDED-OK REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3036]。
SUPERSEDED-OK CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3037]。
SUPERSEDED-OK prepare.py 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3126]。
SUPERSEDED-OK desk.py 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3127]。
SUPERSEDED-OK witness.py 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3201]。
SUPERSEDED-OK 01_s06_f3.in 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3206]。
SUPERSEDED-OK BINDINGS_0607.in.json 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3323]。
SUPERSEDED-OK admin_link.py 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3324]。
SUPERSEDED-OK entry29.py 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4120]。
SUPERSEDED-OK accept29.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4124]。
SUPERSEDED-OK DELTA_P06_29A.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C4125]。
SUPERSEDED-OK DELTA_ADMIN_28.txt 只引指定历史依据、既有候选和原接点，沿用原版不重办 [C3328]。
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
C4409 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\PLAN_P06_29D.md | b396886669eeabfeb08132ca9c4dc3dfeac4935d42a4453f51ab92f1d1b83c63
C4410 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\CLAIMS_PLAN_P06_29D.txt | cc1ad57f4c645331c6c35ef1db173873cd99d1dd566f7203a9564195a850dfc5
C4411 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 799d84c1e694003403600caa71c5ad07d24a392d0dd9909bdc5a4d5d28696d1c
C4412 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 594bde4960a9dd06c23ca9c9c099dcfb7038a357362da4de2149fce59ebcffd5
C4413 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\scan_d.py | 95dedce8360067ab017aef3c8b6cca90792d2a8446286b06e9410a4d5bac2f46
C4414 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\scan_d.txt | 4f0f7faab5acc7faf806b2bea3e4afc15b00eb0e90ec3d4abb8079e960efb73c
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
C4530 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\step0_d.txt | 35 | contains "现只接续首笔 06 判定"
C4531 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 11 | contains "无权属依据时 initial 留空"
C4532 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 12 | contains "最大显式号 last、长度 length、前缀摘要 prefix"
C4533 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 13 | contains "与 C2 原来源和回执分开"
C4534 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 14 | contains "日志增量随实际卷"
C4535 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 15 | contains "环境比对不等卷"
C4536 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\DELTA_AND_INPUTS_P06_29D.txt | 16 | contains "交接身份与锁内预约号分别核"
C4537 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 19 | contains "D1.forbid observed not_a_measurement expected not_a_measurement"
C4538 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 21 | contains "D2.alone observed True expected True"
C4539 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 23 | contains "D2.device observed topology expected topology"
C4540 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 29 | contains "D3.pair observed True expected True"
C4541 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 31 | contains "D3.receipt observed same_receipt expected same_receipt"
C4542 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 32 | contains "D3.source observed independent_source expected independent_source"
C4543 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 33 | contains "D3.module observed runtime_difference expected runtime_difference"
C4544 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 34 | contains "D4.missing observed True expected True"
C4545 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 38 | contains "D4.holder observed holder expected holder"
C4546 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 39 | contains "D4.receiver observed route expected route"
C4547 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 40 | contains "D4.prefix observed heads expected heads"
C4548 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 41 | contains "D5.incomplete observed True expected True"
C4549 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 43 | contains "D5.no_env observed True expected True"
C4550 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 44 | contains "PC_LAYOUT_ONLY"
C4551 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 45 | contains "D5.all observed True expected True"
C4552 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 47 | contains "D5.inode observed file_identity expected file_identity"
C4553 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 48 | contains "D5.group observed layout_group expected layout_group"
C4554 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\accept_d.txt | 62 | contains "No original test rerun, no access or authorization."
C4555 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\scan_d.txt | 23 | contains "call count 19 lexical flags by byte offset [170826896]"
C4556 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\scan_d.txt | 21 | contains "lex ['SSH'] ops [('add', ''), ('hs', '')]"
C4557 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\scan_d.py | 211 | contains "No directory traversal, SSH, real log"
C4558 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\records\scan_d.txt | 66 | contains "No server or SSH action in this task."
C4559 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 38 | contains "holder_authority"
C4560 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 32 | contains "def bind(template, originals)"
C4561 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 60 | contains "def source_part(route, kind, origin, read)"
C4562 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 167 | contains "def receive(admin, desk, entry, route, packets, independent, holder_authority=None)"
C4563 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 195 | contains "admin.runtime_reference"
C4564 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 86 | contains "admin.pin(packet) == reference['projection']"
C4565 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 10 | contains "PREFLIGHT_241.in.json#host_role"
C4566 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\ADMIN06_29D.in.json | 43 | contains "request_bytes"
C4567 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 26 | contains "统筹另核具名接收人"
C4568 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 28 | contains "原环境岗交独立核过的主机"
C4569 | line | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_FOLLOW_ON_29D.md | 8 | contains "不查真实设备或目录"
```
