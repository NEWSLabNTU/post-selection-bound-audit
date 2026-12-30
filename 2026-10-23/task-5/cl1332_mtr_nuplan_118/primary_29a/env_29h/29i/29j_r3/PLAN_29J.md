# P06　29J 双卷和软件来源增量验收计划 [C6000][C6001]
Tier 1 - 直接后果是错误的本机准备结论。失败留证停交，真实临发另审 [C6053][C6054][C1800]。
Action: none
台北 2026-12-29 11:32。第 07 版 research-core、research-analysis 与核对纪律 v4。目录 T5/cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j。只用指定普通程序、模板和手造对象。无实测、部署、数据、标签、日志、评分、封存、传输及支出 [C13][C27][C1800][C4038][C6053]。

## 0　第零步及冻结范围 [C6000][C6001][C6009][C6014]
已核新令及相邻回执，填时摘要及末行符合。新令 28 处路径及摘要和本岗 42 件普通来源均已核。旧线明文废止，无另见事实矛盾。已先交 06 请批准备件，后续三笔分别请批。本轮不复验原预算边界、静态定位或既有双卷样本 [C6050][C6052][C6053][C6054][C6055][C6056][C6057][C6058][C6059][C6016][C6017][C6141][C6142][C4614][C4617]。
本机新增 sources29j.py c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043 [C6018]，volume29j.py aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f [C6019]，load29j.py 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd [C6020]。首轮固定本计划填时摘要和相邻回执后才运行。新增 81 个例，原始记录 records/accept_29j.txt。每项打印观察和预期，后核脚本及三个程序的摘要。以下标号引用原程序、接口与本轮验收脚本，例中数值均由人工设定，不是现场观察 [C6100][C6101][C6109][C6110][C6114][C6115][C6021][C1800]。

## 1　逐项预期 [C6053][C6021]
R1　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。按四个 spec_template.control 各取人工两轮，控制路径须与各步模板相同。只换成另一笔控制路径应拒。首笔原函数只用于首笔 [C6053][C6096][C6101][C6102][C6116][C6136][C3206][C3207][C3208][C3209][C3322]。
R2　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。以人工 36000 秒加 1 纳秒上取到整秒，带入本步主备预计量，四步均按原公式得到各自所需量。单改估算字节、已体现承诺、扇区数且不改独立摘要均拒。缺时长或借同颗异步范围亦拒 [C6051][C6053][C6060][C6062][C6103][C6117][C6137][C6138]。
R3　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。按实卷只扣尚未体现的承诺、其他开支、日志和一次控制量。完全相同义务只算一次，手例写少的 home 合格优先。只缺日志项、日志换卷、完整性撤销、重复标识冲突或未核互不重叠各拒 [C6064][C6065][C6098][C6104][C6118][C5046][C4610]。
R4　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。每个 R2 正例须在同组双轮有效窗内，恰到截止点即拒。单改分组或独立新鲜性同样拒 [C6052][C6053][C6105][C6117][C6119]。
R5　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。原 29D 四件接收与预览只能给布局。同一原帧人工 3 扇区在旧表示是 1536 字节，旧费用合列。只把旧写量换成扇区数、替换磁盘回执或改步，各自拒绝 [C6097][C6098][C6106][C6120][C6125][C6132][C4231][C4120]。
R6　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。原 29A 首步复核须经六件核回和历史检查，仅返回 PC_REVIEW_ONLY。单改 worker 读回、一轮计数或历史时刻各拒。次步缺前件拒，防绕过原序 [C6107][C6108][C6121][C6126][C6127][C6139][C6140]。
R7　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。先给独立基准和部署证明才可对照。手例只调用一次替身，两库与其余 19 项分列，子模块沿父包定位。参考缺失、来源相同、部署未证或见证字节变动时，不得调用替身 [C6081][C6082][C6083][C6109][C6110][C6113][C6114][C6122][C6128][C3201][C3323]。
R8　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。沿 R7 手例核主机及解释器版本、实址和摘要。只换其中一项、依赖预载或见证中发生业务导入均拒 [C6084][C6099][C6123][C6129][C6130][C6135][C4607]。
R9　accept_29j.py SHA-256 c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723 [C6021]。同手例，四个包外模块和两个库均核位置及摘要。逐件只换路径或摘要即拒。两库只改已载对象的来源或版本也须拒绝。禁把业务源码定位当作已载 [C6081][C6111][C6112][C6113][C6124][C6129][C6131][C6020]。

## 2　前提与扫描 [C1800][C6000]
第 0 节据原批和首核。第 1 节据 C4610、新程序、原四模板、原接收及见证入口。原环境来源尚缺，真实软件和采样均不接。本轮扫描和前提底单附正式交接 [C6013][C6014][C4610][C3322][C4231][C3201][C6088][C6053]。
SUPERSEDED-OK DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4490][C6000]。
SUPERSEDED-OK NEXT_RUNTIME_PRIMARY_29I.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4496][C6000]。
SUPERSEDED-OK desk29j.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4610][C6000]。
SUPERSEDED-OK HANDOFF_DEV0607_PC26.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4400][C6000]。
SUPERSEDED-OK HANDOFF_P06_29A_r2.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C6011][C6000]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_29A_r2.txt 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C6012][C6000]。
SUPERSEDED-OK BINDINGS_0607.in.json 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3322][C6000]。
SUPERSEDED-OK PREFLIGHT_241.in.json 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3323][C6000]。
SUPERSEDED-OK witness.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3201][C6000]。
SUPERSEDED-OK HANDOFF_P06_OUTER_29I.md 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4617][C6000]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_OUTER_29I.txt 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4618][C6000]。
SUPERSEDED-OK runtime06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4607][C6000]。
SUPERSEDED-OK disks06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4606][C6000]。
SUPERSEDED-OK admin_link.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C5046][C6000]。
SUPERSEDED-OK prepare.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4493][C6000]。
SUPERSEDED-OK entry29.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4120][C6000]。
SUPERSEDED-OK 01_s06_f3.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3206][C6000]。
SUPERSEDED-OK 02_s06_score.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3207][C6000]。
SUPERSEDED-OK 03_s07_f3.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3208][C6000]。
SUPERSEDED-OK 04_s07_score.in 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C3209][C6000]。
SUPERSEDED-OK receive06.py 沿原交接或第 3 项指定版本，既有说明只作来源和旧接口依据，容量与写速以本次批准版为准 [C4231][C6000]。
```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C6000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6008 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\step0_volume.py | 37bf52fa0edaa8437ae20c6fef17506d2a90bdfa9ff3817e6b260ae67b1126b8
C6009 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | abad154d7fca711c6fe8e46372b59b661441738d71017dcedce3e3a9c236fba2
C6010 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\BOUNDARY_29J.txt | 3002040440ae7732f16e24501464b5bcef919eab75b1da3f9f5028108427028d
C6013 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\source_29j.py | c3bc6c1567525322889dc14872f2b5ea0364c6f8779e031f2353c151adffb9db
C6014 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 437cefdb83ce22238d30dc6f111f302289956b2fd04ae8ff060fd7dd70d00365
C6015 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\ORIGIN.txt | 01b152d5f627efb1b0927b5d5ed1f218fb7f4b68e219e8bec8538403d6a492a3
C4557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4490 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C4496 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C4610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C4614 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923
C4616 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\desk.diff | 406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9
C4400 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C6011 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 35d4a3ff6d1cf6180cd3340abe6f0b7c9574217f5dcbb8abb93e1479a4896100
C6012 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\CLAIMS_HANDOFF_P06_29A_r2.txt | 4fd8d9d70d7102f1efdec3845c3fa736af9a5372f05656654ac35c49db47321d
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C4567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_primary29j.txt | 96bd876c4f08105a7604a42205d2cdbd1e2265966c2ec9e9a3fd15576e65fde2
C4607 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C4493 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C4120 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3207 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\02_s06_score.in | 3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3
C3208 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C3209 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\04_s07_score.in | 9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C6016 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 6ef9c31d20d6f874342c49438dd2f5c2cdd8b0270f686fa04de323b9fba914b7
C6017 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_P06_FIRST_29J.txt | c4cd4e050faa59f4a3ac14deb2b5a0a94a19890f0a77031b7b9103d77d9fac94
C6018 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | c0b20e2bad7d902b2dbef48e3b698e5060e66c1e5d38f6bcc03c29f30ff56043
C6019 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6020 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 4b6904cefb17ace292db3bffccfb18981b280dabe7b4c392b669e2200bb185fd
C6021 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | c7127bcd7d5bd1ade520b0080fc7fec5946bde8ec24a85afb3055b984342f723
C6050 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 4 | contains "新旧不可串用"
C6051 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 6 | contains "三倍 b 向上进到 10 GB 整倍"
C6052 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 7 | contains "旧样本不得作现准入"
C6053 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 8 | contains "首步的采集器不得当其他三步使用"
C6054 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | 9 | contains "仅下一步 06 判定备请本人决定"
C6055 | line | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | 2 | contains "C6001 last observed RESULT: PASS"
C6056 | line | T5\cl1332_mtr_nuplan_118\primary_29a\volume_29j\records\step0_volume.txt | 3 | contains "C6001 filled observed"
C6057 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 6 | contains "all cited paths and hashes observed 28"
C6058 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 46 | contains "file keys 42"
C6059 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\records\source_29j.txt | 97 | contains "RESULT: PASS"
C6060 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 31 | contains "max(MIN_SECONDS"
C6061 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 32 | contains "100*GB"
C6062 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 33 | contains "10*GB*t"
C6063 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 100 | contains "512*HOUR_NS"
C6064 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 101 | contains "m['extra']-m['logs']"
C6065 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 106 | contains "v[k]['writes'],-net[k]"
C6081 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 63 | contains "业务模块只按既有搜索路径定位并核源码摘要，不导入"
C6082 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 29 | contains "module=import_module(name)"
C6083 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 38 | contains "PathFinder.find_spec"
C6084 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 39 | contains "socket.gethostname()"
C6085 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 28 | contains "newslab-server-241"
C6086 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 29 | contains "没有独立锁定补丁号"
C6087 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 30 | contains "h5py 3.16.0"
C6088 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 31 | contains "尚缺完整独立来源"
C6089 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_primary29j.txt | 65 | contains "SOURCE_BYTES"
C6090 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\desk.diff | 15 | contains "'floor'"
C6091 | line | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | 10 | contains "按写入量重定"
C6092 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 13 | contains "01_s06_f3"
C6093 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 16 | contains "minimum_usability_gate"
C6094 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 17 | contains "custodian_initial"
C6095 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 15 | contains "04_s07_score"
C6096 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 12 | contains "01_s06_f3"
C6097 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 65 | contains "a['sectors'])*512"
C6098 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 77 | contains "'pending' if kind == 'promise' else 'extra'"
C6099 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 102 | contains "independent reference"
C6100 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\sources29j.py | 25 | contains "def checked"
C6101 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 34 | contains "def collect"
C6102 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 36 | contains "Only step 1"
C6103 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 122 | contains "expected_seconds="
C6104 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 68 | contains "def _charges"
C6105 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 119 | contains "fresh_window"
C6106 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 172 | contains "def receive_first"
C6107 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 194 | contains "def review_first"
C6108 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 204 | contains "def review_later"
C6109 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 68 | contains "independence"
C6110 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 114 | contains "runtime.runtime_observed"
C6111 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 120 | contains "backend.loaded(name)"
C6112 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 123 | contains "admin.runtime_reference"
C6113 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 128 | contains "scoring_process_attested=False"
C6114 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 136 | contains "def simulate"
C6115 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 415 | contains "len(seen),81"
C6116 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 215 | contains "R1.control."
C6117 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 221 | contains "R2.duration."
C6118 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 222 | contains "R3.net."
C6119 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 233 | contains "R4.expire."
C6120 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 267 | contains "R5.receive"
C6121 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 319 | contains "R6.full"
C6122 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 373 | contains "R7.distinction"
C6123 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 392 | contains "R8."
C6124 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j_r3\accept_29j.py | 403 | contains "R9.object."
C6125 | line | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 232 | contains "entry.preview_06"
C6126 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 131 | contains "desk.review(0,state"
C6127 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 149 | contains "len(archive)==i"
C6128 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 28 | contains "无此源"
C6129 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 47 | contains "runtime_difference"
C6130 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 92 | contains "business_imported"
C6131 | line | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\runtime06.py | 21 | contains "OUTER ="
C6132 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 145 | contains "different_projection"
C6133 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | 167 | contains "def layout"
C6134 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 131 | contains "def sibling"
C6135 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\load29j.py | 80 | contains "library_preloaded"
C6136 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 33 | contains "spec_template"
C6137 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 35 | contains "def adapt"
C6138 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 81 | contains "def decide"
C6139 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | 148 | contains "def review"
C6140 | line | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | 102 | contains "ROLES"
C6141 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\P06_FIRST_29J.md | 13 | contains "控制根"
C6142 | line | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\CLAIMS_P06_FIRST_29J.txt | 2 | contains "draft sha256 after fill:"
```
