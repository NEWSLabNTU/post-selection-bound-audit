# P06 双卷容量批准与实际加载核对 [C4557][C4550]
Tier 1 - 工程准入决定，只改变容量和写速判定，未准判定程序接触输入、评分或读取标签 [C13][C4038][C4557]。
Action: none
台北 2026-12-29 10:46。统筹批准从本件起以 C4610 替换 C4494 的双卷判定和对应调用，旧件留存。限开发 06、07 四步。撤销 C4490 第 23 行、C4496 第 5 行对 home 固定 200 GB 和禁止改该线的约束，新旧不可串用。两位置、异设备、实写可达、只选合格主备、共用日志由统筹保管、独立审批和实退核收不变。无清盘、换卷、转移或删除 [C13][C27][C1800][C4038][C4490][C4494][C4496][C4550][C4557][C4610][C4616]。

1. 以十进制 GB 计，主备各自的本步预计新增为 b，预计时长 t 至少 6.6 小时，按秒上取整。各卷净余至少为以下三项的最大值：100 GB、三倍 b 向上进到 10 GB 整倍、b 加每小时 10 GB 乘 t。各自由实余扣未体现承诺、额外开支、日志；home 另扣控制量，已计项不复扣，不明不得当零。两卷各测写扇区差，以每扇区 512 字节和同一实际间隔核每小时至多 10 GB，超过即停。合格对中选写少的主卷，等量选净余多的 [C4550][C4610][C4612][C4614]。
2. 本版判定每卷预计 268435456 字节，评分主备预计 31788548096 和 21289803776 字节，控制另 67108864 字节。按 6.6 小时推得各步两卷各 100 GB。台北 10:24 的第 12774 号 home 与 evo 原实余分别 194055577600、166962868224 字节，采样写增量均零。仅在上述估算、只扣控制量时分别高出新线 93988468736 和 66962868224 字节。原静态地板不再阻挡，其他承诺及临启采样未核，旧样本不得作现准入。正反例首轮通过，含等额、低一字节、写超、异设备异常及错步拒绝。只核本机程序 [C4400][C4473][C4477][C4610][C4611][C4612][C4613][C4614][C4615][C4616][C4619][C4620][C4621]。
3. 原 118 岗在原 29i 下新建 29j，限本机点名本岗普通软件和行政件，先接本版接口至判定准备件。每一步都给本步控制根采样，分别绑定已核时长、写量、承诺和临测新鲜性。首步的采集器不得当其他三步使用。把公式和旧样本对照写进首步请批材料。另并行交独立环境基准缺口及同环境实际加载见证的可审程序，核主机、解释器、包外四模块和依赖的解析实址与字节来源。只补未验项，先定验收并核纯人工边界，按原纪律回正式件，不动实物。静态源码已定位，不充作加载证明。未发站，真实调用另令 [C27][C1800][C4038][C4493][C4494][C4496][C4530][C4567][C4606][C4610][C4617][C4618]。
4. 仅下一步 06 判定备请本人决定，之后 06 评分、07 判定、07 评分各自请批，不得并单。双卷通过不能代替其余条件 [C4038][C4490][C4550][C4610]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4400 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\HANDOFF_DEV0607_PC26.md | 223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365
C4473 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12774_10.4.42.241\stdout.txt | 3103ec2c80254754bd377cfcb3edb41c848de36061537d92736a14254b064c5b
C4477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C4490 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md | 271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7
C4493 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prepare.py | 45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423
C4494 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\desk.py | 8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf
C4496 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NEXT_RUNTIME_PRIMARY_29I.md | d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96
C4530 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_OUTER_ORDER_29I.md | 7cfded00510ae8edce235ebfdca58972e82fa3cae1bf9c4d71e17db6d642cf09
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C4567 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_primary29j.txt | 96bd876c4f08105a7604a42205d2cdbd1e2265966c2ec9e9a3fd15576e65fde2
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4610 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C4611 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\check29j.py | 1301ad62dc1cd87c3f8fd40ff18254a975ac5d45eadffbd712672c969cf452f4
C4612 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\PLAN.txt | d8fa6ed1f868ce6a514dd4375e52ea4cc0824feb9d3bfde3ad18f46fbded8a76
C4613 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\PRE.txt | 78307352747e32a37b5bbe9f949ec7e27d6750dc9888f755fc7f24bc5f19eb8f
C4614 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\first.txt | 15cdd387c2f423770e021a11f91abe3b0ad7db173239243d8a446cffeeaf5923
C4615 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\step.txt | 9e1084563825998d3e392fc5673cab1b3d27da3170fdd3f2a8e8eb364a4cc0a1
C4616 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\desk.diff | 406e3741ab35c892e8c62e443b69c86dba1616c79e6dffb95b943f78237686a9
C4617 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\HANDOFF_P06_OUTER_29I.md | 6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d
C4618 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\outer_29i\CLAIMS_HANDOFF_P06_OUTER_29I.txt | 114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20
C4619 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\audit.py | 7de0b30512c8a6e7dfd61e6e4a19b40fad648bb7e52e207006e628d8a129bbb1
C4620 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\commands.jsonl | 04555b7e916de8ebb38b3a82055566b838a2665ef7561f7d7b6feb7db6bb9ab1
C4621 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\records\audit.txt | 8bd011087c2e132fe46e1c2df22597529106bca8b7f15fa6b51e4fc8596a4d3f
```
