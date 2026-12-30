# 29A　MTR nuPlan 开发 06 判定首笔交接验收计划 [C4100][C4200]

Tier 1 - 只检验本机新接点。把选卷草案当作临启核验会错接一次性用途，故保持未发并交独立方复核 [C4100][C3323][C4120]。
Action: none
台北 2026-12-29 00:19。按第 07 版 research-core、research-analysis 和核对纪律 v4。第零步第 13、15 行有技能摘要。只在 primary_29a 操作，不上站、不读研究件、不预约、不用卡、不产生外部费用 [C27][C1800][C4103][C4100][C4101]。

## 第零步与范围 [C4100][C4101][C4201]

已核新单及原两单旁证末行和填时摘要。原走查第 28 行当时未见的签字交付，统筹后收第 12665 号，沿用两关原证。它未给本颗判定。无与本次接点任务冲突的新证。四套只核原对应，既有验收不重跑。原材料见旧交付和启动、行政补件。原局部接口只出投影，预检没有实发字节 [C4103][C3725][C3726][C3734][C3735][C3036][C3037][C4202][C3748][C3749][C3052][C3053][C4110][C4111][C4114][C4119][C4215]。

准备过程有三处本机工具错误，均先留原始值。生成辅助漏方括号、文稿显示未载入同件正文缓存、调用显示辅助多一个引号。分别另存修订差异。没有改核对预期或运行旧实验 [C4105][C4107][C4131][C4133][C4136][C4138][C4114]。

## 单项验收计划 [C4201][C4120][C4121]

新模块 primary_29a/entry29.py SHA-256 f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8。检查脚本 primary_29a/accept29.py SHA-256 bdb875070913ef518d9c743da955cbfd8f82d7b01b2e272bee988fdc3a75122f。以下每项均用此脚本，python -IB -X utf8，依次传本身摘要、填时计划摘要、计划旁证摘要。先核计划与旁证，独占写 records/accept29.txt，逐行列观察和预期，末尾再核代码与文证。只装入原 prepare 定义、desk、admin_link 及新模块，不调用原生成器主程序、站点测量、评分器或旧测试。预期三行正向比对、十五行单错拒绝 [C3126][C3127][C3324][C4120][C4121][C4201]。

- A　accept29.py。手造两次同段计数。末次可用块数 50000000、100000000 乘 4096，写扇区差 9、2 乘 512。按原承诺去重、未体现量及主备规则，home 项依次为 204800000000、4608、900、68，evo 项为 409600000000、1024、0、300。预览只选 evo 主、home 备。只将 home 末计数改成 99 应拒 counter。只改 home 末可用块为 48000000 应拒 floor。仅把 evo 设备证据改成不确定应拒 device_evidence [C4203][C4204][C4205][C4206][C4212][C4216][C4217][C3328][C4121]。
- B　accept29.py。完整虚构同笔输入由原 desk.review 返回 PC_REVIEW_ONLY，亦为下两项的共同正例。原首笔初始对账与接收人须同笔。分别只换观测种子、初始保管人、读回接收人或撤本人核准标记，依次拒 scope、initial_identity、recipient、owner。仅检查外部提供的身份能否相接，资格和来源仍由真实持有人认证 [C4207][C4210][C4211][C3322][C3324][C3127][C4121]。
- C　accept29.py。独立参照同值、探针及文件回读一致、仍选原主备时同 B。只让当次观测与期望同源，或只换回读环境版本、工作脚本摘要、目标位置，依次拒 independent_source、spec_runtime、readback、layout。另只把 home 末计数改为 101 使其写量更小，原目的地不再相符，拒 layout。启动留证原程序只作依据 [C4208][C4214][C4217][C4219][C3201][C3328][C4121]。
- D　accept29.py。历史与临启属性在虚构样例中路径、字节数、秒级修改时间同值，另有外部见证，预期同 B。分别只撤当笔属性、只改一秒或只撤外部见证，依次拒 history_fields、history.mtime_s、lifetime。事前标签参照只沿原文字，不取任一实测 [C4209][C4213][C4218][C3036][C3323][C4121]。

SUPERSEDED-OK GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3725]。
SUPERSEDED-OK CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3726]。
SUPERSEDED-OK PREP_DEV0607_LAST_MILE_PC_20261228.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3734]。
SUPERSEDED-OK CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3735]。
SUPERSEDED-OK REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3036]。
SUPERSEDED-OK CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3037]。
SUPERSEDED-OK RECEIPT_NUPLAN_DEV_START_PC_20261226.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3052]。
SUPERSEDED-OK CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3053]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3748]。
SUPERSEDED-OK CLAIMS_HANDOFF_DEV0607_PC26.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3749]。
SUPERSEDED-OK prepare.py 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3126]。
SUPERSEDED-OK desk.py 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3127]。
SUPERSEDED-OK witness.py 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3201]。
SUPERSEDED-OK HANDOFF_START_RECORD_PC26.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3220]。
SUPERSEDED-OK BINDINGS_0607.in.json 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3322]。
SUPERSEDED-OK PREFLIGHT_241.in.json 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3323]。
SUPERSEDED-OK admin_link.py 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3324]。
SUPERSEDED-OK DELTA_ADMIN_28.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C3328]。
SUPERSEDED-OK HANDOFF_ADMIN28.md 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4110]。
SUPERSEDED-OK CLAIMS_HANDOFF_ADMIN28.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4111]。
SUPERSEDED-OK step0_29a.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4103]。
SUPERSEDED-OK locate29_r2.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4114]。
SUPERSEDED-OK raw_js29.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4105]。
SUPERSEDED-OK locate29_generator_r2.diff 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4107]。
SUPERSEDED-OK raw_display29.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4131]。
SUPERSEDED-OK display29_r2.diff 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4133]。
SUPERSEDED-OK raw_call29.txt 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4136]。
SUPERSEDED-OK call29_r2.diff 本次指定的前件、接点依据或原始纠因材料，保留原版本 [C4138]。
```claims
C4100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | d5788d007b0b955e3d9a17f0a227756a953775b36fa56bc6d57e5adcd61e3046
C4101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29A_r2.txt | 1e8196367396bbd05c68aea7dbcb173582408106352bd265b34d5e9faf046a5c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3725 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C3726 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt | 5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292
C3734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_DEV0607_LAST_MILE_PC_20261228.md | 60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4
C3735 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt | 35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b
C3036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C3037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt | 3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad
C3052 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2
C3053 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt | 1534850cb3af4445b549c6ed2325cfa55dc78bd28e4433e10b445a2a7e494b16
C3748 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C3749 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\CLAIMS_HANDOFF_DEV0607_PC26.txt | 0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc
C3126 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C3127 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3220 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3324 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C3328 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 94028bae30435a83d06f3b70ab2da683b7b82d1903338248d305f00fdfb988f6
C4110 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\HANDOFF_ADMIN28.md | e3a4c3a4d44e72c4387a8ab37543b59dcb6086598f4eb5f80bf6a4123f0af1c0
C4111 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\CLAIMS_HANDOFF_ADMIN28.txt | fe6953b9b613ce13305464e92c36b7a2d6c69d2d59d463dc2d6280eded07a3f0
C4103 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\step0_29a.txt | ed97c8a89aa64fa6dd3b03e4dd87337ff3d5d4c392440ef2b1fd36eb2259d072
C4114 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\locate29_r2.txt | 1dccf8107628acc07c3006049fb4fc6f05749b9bb74a2b08a43035d20c552d32
C4119 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | ff59b1e53c57624f117387c41ccb0bf18ead27ce6049e61a66841629e25bdae5
C4120 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C4121 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\accept29.py | bdb875070913ef518d9c743da955cbfd8f82d7b01b2e272bee988fdc3a75122f
C4105 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_js29.txt | b80d87ae10a20a808bc4c1f9a5ff27b5b749b3a079575d59298779554357c5f8
C4107 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\locate29_generator_r2.diff | d2d08d7d7283dd119e08e96b71f1454feab38d82c63c430428d70de0d2351f61
C4131 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_display29.txt | 927f128f0ec2890b8bb534f82e65d1d4eb69cf310f4ef544d3c592e255fbd891
C4133 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\display29_r2.diff | 5bdc159d70a81c042f8f6be977245ea96a6be6464bb32cadbac93616a7de8f1d
C4136 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\records\raw_call29.txt | cb087cd07907f17d2e4bbc9110ed85f05a9cbc8ef569eb06c797bf0aa41976a9
C4138 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\call29_r2.diff | 103dde9a32912111fb73b975a721e268236a9c505de0c40a258eecd226d84a80
C4200 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 8 | contains "就首笔 06 判定补具体入口与交接缺口"
C4201 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 4 | contains "新接点先定计划、脚本摘要、独立预期与单错正反例再验"
C4202 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 11 | contains "该记录不含 F3 判定"
C4203 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 47 | contains "statvfs.f_bavail × f_frsize"
C4204 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 55 | contains "写扇区计数之差乘 512"
C4205 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 26 | contains ">=200_000_000_000"
C4206 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 77 | contains "c['total'] - c['reflected']"
C4207 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 95 | contains "首步独占前初始对账的确证"
C4208 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 10 | contains "比较所选主备与已审 destination、backup"
C4209 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 70 | contains "history(p['h5'],s['stat'])"
C4210 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 79 | contains "PC_REVIEW_ONLY"
C4211 | line | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29A_r2.md | 8 | contains "须把实际卷、环境、接收人和标签参照的证源分开"
C4212 | line | T5\cl1332_mtr_nuplan_118\primary_29a\accept29.py | 125 | contains "204800000000,4608,900,68"
C4213 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 148 | contains "#6368 第 8 行"
C4214 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "独立确认的完整运行源"
C4215 | line | T5\cl1332_mtr_nuplan_118\primary_29a\records\source29.txt | 45 | contains "preflight no reservation or bytes"
C4216 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 51 | contains "共享物理设备或不能证实独立"
C4217 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 31 | contains "v[k]['writes']"
C4218 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 64 | contains "external_witness"
C4219 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 29 | contains "最后核启动命令与更新后绑定表"
```
