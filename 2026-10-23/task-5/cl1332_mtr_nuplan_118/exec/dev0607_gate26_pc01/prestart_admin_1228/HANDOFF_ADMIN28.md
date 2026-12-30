# MTR nuPlan 开发 06、07　启动前行政交接 [C3066][C3067]

Tier 1 - 仅本机行政接口与合成。四笔逐笔许可、实测及独立核验仍待取得 [C3036][C3052][C3066]。
Action: none
台北 2026-12-28 01:39。优先交 01_s06_f3 绑定行。原保管方可据预检候选分别交来源，统筹可据差异表核齐再定当笔最终材料。这里没有预约、真实编号、访问票或可发送的启动命令 [C3322][C3323][C3324][C3328]。

## 0　第零步与既成事实

本单与旁证核填时后摘要及末行。按第 07 版及核对纪律 v4 核 16 件，含五对原回执。按派发保留原来已核的范围，无需补做旧验收。仅该行政工作使用本机源，独立的 08 不占本单的 241 权限 [C13][C27][C1800][C2591][C2592][C3000][C3066][C3067][C3320][C3321][C3331]。
原走查第 28 行记录当时未见填签交付。后续统筹已核收 241 第 12665 号。两句、原反例、装批及次序回执沿用，不重填。尚无由此推出的同颗 F3 或读权。未见与本次行政补件理由矛盾的新证 [C3050][C3051][C3034][C3035][C3036][C3037][C3332]。

## 1　首笔和后续三笔

1. 按 BINDINGS_0607.in.json 的 sequence 依次接 06 判定、06 评分、07 判定、07 评分。每步按原清单区分请求、工作脚本、启动命令和绑定表，另核对应外层、探针与主调用模板。原生成器、原打包清单及交接保持原样 [C3126][C3127][C3129][C3146][C3147][C3322]。启动留证补件以原四份外层、生成器与探针为准，原六项与原启动单项沿用既有验收 [C3201][C3202][C3205][C3206][C3207][C3208][C3209][C3220][C3221][C3052][C3053]。
2. 先按 PREFLIGHT_241.in.json 明定的采集边界提审。行政采集与交接分开。第一笔须有初始对账，后续每笔先核上一笔完整退出与对账。各笔都需本人独立许可。两次评分各须同颗、同正式账及名单的实际 F3 通过、双份相符、独立评分授权和装批返回件。原程序仍核用途、同号、脱离登录、外部见证、访问计数与实际收尾。保留原收益隔离和既有超线处置 [C3036][C3127][C3146][C3323][C3328][C3343]。
3. 原岗每步先定已审请求和本号。环境岗另交独立核过的站点、解释器、Python、NumPy、h5py 版本及各入口模块路径、实路径和摘要。原岗以该表形成当步启动预检清单，核控制根、包及内层字节，定清单摘要。请求摘要同时用于文件核验、主调用实参、退出记录和启动预检。定新工作脚本的整件摘要后才填独立启动命令并复核最终绑定。临启按独立持有版本再核实物字节。预检只反映启动器子进程，不能证明后续评分进程实载情况或文件始终未变。历史同目录和本次测值均不能自填为独立预期 [C3052][C3201][C3202][C3220][C3328][C3334][C3342]。
4. 受托方预先认证每一来源和时段。将本行、独立审核、环境、保管方和当次实测五个对象交 admin_link.project，逐一核身份和同笔范围。缺证或字段不符不得交接。返回 PC_PARTIAL_ONLY，仅将局部投影接回原 desk.volumes、review 和原探针。独立签发、时效与保管资格由原持有人负责，接口没有文件或网络入口，不能授予执行权 [C3127][C3201][C3323][C3324][C3328]。

## 2　各原持有人还须交什么

- 统筹与 241 原受理方须给实际当笔时段、未占未发、无撤回、与其他任务互不冲突的证据。WOMD 首读时段已过，原收尾和时段交还仅作排期依据。本岗没有借用其权限或据此认定容量 [C2703][C3066][C3323]。
- 原资源岗按当次两父目录解析路径、设备号、底层设备身份、权限、即时可用字节和同段并发写量核主备。共用日志增量归实际设备，未体现的承诺和并写按独立义务号去重，只扣尚未体现部分。控制量由原程序在主机家目录卷扣一次。并写计数用于排序，不能重复计费。同卷、第三卷未另证明、父目录不明或重复项冲突不得靠此接口接续。旧快照第 22 行家目录卷低于原程序的 200 GB 底线，不能据旧值判断当前容量，仍按当笔净额判定两种主备放法 [C2310][C3127][C3323][C3324][C3328][C3335][C3336]。
- 日志原保管方须核 PC 权威本和站端当笔对应本的身份、完整前缀、长度、最大显式编号和独占交接，另交本笔对应件的路径、设备、文件号与写权。两笔旧记录的目录有别，不能直接沿用路径。交接号与锁内预约号分开。本次未查日志正文，未预约 [C3034][C3323][C3324][C3328][C3333]。
- 标签文件属性只保留旧预检第 6368 号第 8 行的参照位置，另有第 6419 号作前后旁证，缺评分打开时的独立读数。将来仅在另准的现场由原岗把路径、大小、秒级修改时间交 desk.history 同精度比。不能替代原整件检查。本次不取得现值 [C3036][C3127][C3146][C3323][C3337][C3338]。

## 3　验收、增量与命令范围

原计划先记摘要，新增接点只用自造行政对象。一次同笔可接，重复承诺仅计一次。单改交接号、仅撤独立环境来源两例按计划分别拒绝。原输出逐项列出观察和预期。未验证真实运行、保管身份、实物、独占或现场测值。新增接口、明确未填量、后续衔接和差异均在同目录 [C3324][C3325][C3326][C3327][C3328][C3339][C3340]。
本会话第零步至独立 08 转接前的 27 次调用、前提与命令扫描见原底单及其补列。未匹配到破坏性命令。后续仅本单的本机扫描、成文、门禁与回读。未开 241、标签、研究输入或日志，未填正式起跑件 [C1800][C3329][C3330][C3341]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_CARD27_BYTE27_20261227.md | aaa531f2e4174e28fa8ca34839b57fc44141f12959be55ec71c5b3c3b223207b
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2703 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIVED_MTR_SCG_12749_20261227.md | 63005c08ea731c19e284e5b3704668ef6d976a29ec78dc33d38baa91011591e0
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\authorize_evidence_28.json | 4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4
C3034 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md | de2e90067bf43dc0d5e2a98608e608c39c4ec37ec8ec8c61d1986f57e4b4db40
C3035 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.txt | f92252043ee8ea44327ec746746bf78574607361ad35ad23cbb83619ce826184
C3036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0
C3037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt | 3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad
C3050 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md | c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8
C3051 | sha | T5\cl_mainline_mtr_nuplan_dev_20261226\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt | 5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292
C3052 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | e47dc1730af4ae33fa6e06b2d0e0e48ce5e889dee47dc87c2808909fdfdd6cd2
C3053 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_NUPLAN_DEV_START_PC_20261226.txt | 1534850cb3af4445b549c6ed2325cfa55dc78bd28e4433e10b445a2a7e494b16
C3126 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C3127 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C3129 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\PACK.sha256 | f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793
C3146 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C3147 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\CLAIMS_HANDOFF_DEV0607_PC26.txt | 0f8cad226b756bea421188d90f215e1ea1e3b95aa47574f06a746b55cba7bafc
C3201 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\witness.py | 74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158
C3202 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\compose.py | 1c71848cf921e33b5b63efb1fa6a03e93fde367d9dc0b4b9ef2be76bf8706fbd
C3205 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\outer.in | bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0
C3206 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\01_s06_f3.in | 1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd
C3207 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\02_s06_score.in | 3eaa20fe31f7d8427a13c71bd51a6514def9e57832aebc5e1812ad06d5f3a4a3
C3208 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\03_s07_f3.in | 0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f
C3209 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\04_s07_score.in | 9fef3fea3afaf7ce1befdb73ba51161e55e6b4adf9db93ed7207cf692355dd76
C3220 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\HANDOFF_START_RECORD_PC26.md | 1b2b1e991e227c6bb3abb4fca81cd1f946b6a20edf45c1843e49ad49ee8777e3
C3221 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\start_evidence_pc01\CLAIMS_HANDOFF_START_RECORD_PC26.txt | e3633deaee11300427cc4242d811f757d0d0b61db82a9e9b13c9bac4673ed2b1
C3066 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_DEV0607_LAST_MILE_PC_20261228.md | 60bc493653d346bf954a473aff174759708fbbc5eb8bb0725b829d4ef9ce87c4
C3067 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PREP_DEV0607_LAST_MILE_PC_20261228.txt | 35aece53aae8d777165b9fc1c7fd97615489e221b55d839df831c4f0039f245b
C3320 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\step0_admin.py | 84de46bb73c20cbcd7d2d7026aeae190af8277e6249ec1701ecb8e8e43604adf
C3321 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\step0_admin.txt | 07308beaa91d5d0621dfc5f4920adaf3ea9dcdd129d5ec2466b395154d4f9c75
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C3323 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PREFLIGHT_241.in.json | 8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f
C3324 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C3325 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\single_admin.py | ce84925d284851857a1cfb3989962f11d7808e088c26735e35f9621874fbf199
C3326 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\PLAN_ADMIN_LINK.txt | 2ff3c5f57616dc3995c78ee5f278ee7a174c61dcc05334ace0e7fa7985569ec8
C3327 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\single_admin.txt | 5d556b672e97b81dd5ec3928b91c83bd3fcbe56120837a640364adc66a28f137
C3328 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\DELTA_ADMIN_28.txt | 94028bae30435a83d06f3b70ab2da683b7b82d1903338248d305f00fdfb988f6
C3329 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\audit_admin28.py | ea279d3b0b6d3ccbb41ee9fa22db8a87f2bb2f0a67ecb7228482bdfb41be60f1
C3330 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\audit_admin28.txt | f74683b491b76002155fe53e95f166cd3194026f3ef58c0968884578639f7707
C3331 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\step0_admin.txt | 34 | contains "16 references, five original receipt pairs plus dispatch"
C3332 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 11 | contains "第 12665 号已在接回统筹时正式核收"
C3333 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_PC_AND_START_EVIDENCE_20261226_r2.md | 34 | contains "本机权威本、该笔站端对应件、独占时段、最新编号和相同前缀"
C3334 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | 25 | contains "不能由同目录推出同一解释器和依赖"
C3335 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 26 | contains "need(v['home']['free']>=200_000_000_000,'floor')"
C3336 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_CARD27_BYTE27_20261227.md | 22 | contains "/home 为 194151604224 B"
C3337 | line | T5\cl_mainline_coord_resume_20261226\takeover\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md | 27 | contains "评分打开瞬间没有直接读数"
C3338 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 11 | contains "for field in ('path','size','mtime_s'):"
C3339 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\single_admin.txt | 6 | contains "reject.issue observed issue expected issue"
C3340 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\single_admin.txt | 7 | contains "reject.environment_source observed environment_source expected environment_source"
C3341 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\records\audit_admin28.txt | 29 | contains "Calls 27 from dispatch through independent 08 transition"
C3342 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_NUPLAN_DEV_START_PC_20261226.md | 21 | contains "以最终工作脚本重新计算摘要"
C3343 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 78 | contains "s['prior_f3']==(STEPS[i-1],archive[-1]['copies']['f3'][0])"
```
