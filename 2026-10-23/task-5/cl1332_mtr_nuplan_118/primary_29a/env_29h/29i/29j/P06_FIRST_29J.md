# MTR nuPlan 开发 06　最低可用性判定请批准备稿 [C6000][C6054]
Tier 3 - 本步一旦打开会消耗一次真实读取机会。准备稿只供核阅，证据有缺先停，不得以补跑恢复 [C4400][C6076][C6054]。
Action: none
台北 2026-12-29 10:53。118 原岗。第 07 版 research-core、research-analysis 和核对纪律 v4。本材料只在本机整理，不是批文或请求。未读真值、输入、凭证、日志正文或留出，未接站、发令、签出、评分、部署或付费 [C13][C27][C1800][C4038][C6000][C6001][C6053][C6054]。

## 0　依据及首步范围 [C6000][C6001]
已核原件和旁证、填时后正文和末行。原 10 件的首核在 primary_29a/volume_29j，读到第 3 项后按指定位置把后续件写入 primary_29a/env_29h/29i/29j。原样保留首核。派单共 28 行文件引用，核明路径和摘要，按本岗用途验 42 件普通材料。未重开原盘面回执。旧底线与新单有明文取代关系，未见其他事实冲突 [C6008][C6009][C6010][C6013][C6014][C6015][C6055][C6056][C6057][C6058][C6059][C6050][C6090][C6091][C4490][C4496]。
**拟请本人定夺的唯一事项**为开发集 01_s06_f3，种子 20261006，用途 minimum_usability_gate。在独立许可与全数前提核实后，原 241 受托岗按原约定只开一次，核 795 窗、两项登记比较、passed 及双份 F3。只按既有规则交通过数和摘要。保留独立真实退出、预约、打开、闭合和消耗记录。未知、分叉或失败留首证，不重复。06 评分、07 判定、07 评分分别后请，不并批 [C6054][C6075][C6076][C6077][C6092][C6093][C6094][C6095][C4400][C3322][C4490]。

## 1　双卷对照与临发前提 [C4610][C4614][C4616]
按 29J 批文撤销旧 home 固定 200 GB 条款。使用十进制 GB。令 b 为本步该角色预计新增字节，t 为已核预计时长按秒向上取整且至少 23760 秒。每卷净余不得小于 max(100 GB，3b 向上取到 10 GB 整倍，b 加 ceil(10 GB × t / 3600))。按实卷扣除未体现承诺、其他开支和日志，控制项只在 home 扣一次。两卷同段扇区差各乘 512，按真实间隔折算，每小时至多 10 GB。已合格的组合优先写少者，平手优先净余多者。未明项目不能填零 [C6050][C6051][C6060][C6061][C6062][C6063][C6064][C6065][C4550][C4557][C6090]。
首步仅作排期，主备各 268435456 字节，控制 67108864 字节，6.6 小时下每卷各需 100000000000 字节。第 12774 号台北 10:24 旧快照，home、evo 分别 194055577600 和 166962868224 字节，写扇区增量均零。只扣控制量时，比新线分别高 93988468736 和 66962868224 字节。固定 200 GB 原因已撤，快照无当前准入效力，未以它选择主卷 [C6052][C6066][C6067][C6068][C6069][C6070][C6071][C6072][C6073][C6074][C4614][C4617]。
当次由资源和日志保管方分步核控制根、写入估算、预计时长、分卷承诺及其已体现部分、日志实卷与增量。临发再在独占窗口复核当步两轮、实余、写速、权限、设备独立和新鲜性。首步采集器固定控制根，只用于首步。原预览把扇区转为字节且把日志并入其他开支，新接口须从双轮原帧取扇区差，并把日志费用单列，禁止旧值再乘 512 或重复扣费 [C6053][C6096][C6097][C6098][C6063][C6064][C3323][C4610]。

## 2　实际装载补证方案及其余条件 [C3323][C3201][C4617]
第 12775 号只确定四件静态源码。原环境岗需先独立交完整主机、解释器与三版本、模块的 path、real 和 SHA-256，统筹独核。历史有 newslab-server-241 约束及部分解释器与 NumPy 字节依据。仍缺独立签认的 P06 实址、Python 补丁版、h5py 身份、包外来源与完整环境同源基准。不得把已测值转填预期 [C6085][C6086][C6087][C6088][C6089][C6099][C4617][C4618]。
另获实令后，按首步原 worker 的解释器、参数、线程、搜索顺序和禁卡设置，由短命同环境进程核解释器和原见证程序字节。只许实际导入 NumPy 和 h5py，核模块对象的版本、来源与实址字节。包外四件及包内业务入口只解析和校验，按父包约束核来源，不导入。对照独立基准，分别留解析、两库已载、后续实际评分进程未证这三种结论。若需证明业务模块在评分进程中的实际装载，须另审同进程取证边界，本轮不注入业务进程 [C6081][C6082][C6083][C6084][C6099][C3201][C3323][C4607][C6011]。
统筹须完成初始对账、保管权、独占且无在途及 WOMD 避让。原判定许可生效后才按原交接填 GATE，核同颗 A1、分组、缓存、正式账及各项签字。按首步原模板的六件顺序核最终字节和读回。临启另核原时点同精度属性、时间窗口及主备未变。未取得这些凭据不得发起读取 [C6078][C6079][C6080][C6094][C6011][C6012][C4400][C3322][C3323][C4120]。

## 3　验收与前提 [C1800][C6013][C6014]
本稿的数值只引统筹批准的预算程序及其原始验收，不重复运行。第 0 节据新令、原首核与先前交接。第 1 节据新线、变更记录和旧样本的行政对照。第 2 节据原见证与静态交接。新增程序先定验收再用虚构对象核边界，前提底单、原始扫描、差异及验收结果随正式交接一并交 [C4610][C4614][C4616][C6014][C6053][C4617][C3201][C3323]。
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
C6066 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 10 | contains "'primary': 268435456"
C6067 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 11 | contains "6.6h observed 100000000000"
C6068 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 20 | contains "194055577600"
C6069 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 21 | contains "delta home observed 0"
C6070 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 23 | contains "93988468736"
C6071 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 24 | contains "166962868224"
C6072 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 25 | contains "delta evo observed 0"
C6073 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 27 | contains "66962868224"
C6074 | line | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 28 | contains "historic cannot admit observed stale"
C6075 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 27 | contains "795 窗"
C6076 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 60 | contains "预约不能证明实际打开"
C6077 | line | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 62 | contains "原两项比较"
C6078 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 31 | contains "首笔取得本人独立判定许可后"
C6079 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 26 | contains "首行父件是 custodian_initial"
C6080 | line | T5\cl1332_mtr_nuplan_118\primary_29a\HANDOFF_P06_29A_r2.md | 29 | contains "Unix 整秒"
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
```
