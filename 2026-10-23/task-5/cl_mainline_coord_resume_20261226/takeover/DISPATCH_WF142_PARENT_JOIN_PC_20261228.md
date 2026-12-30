# Wayformer nuPlan 142　已定联合分析的本机调用接入 [C13][C2700]

Tier 1 - 真实保管服务待核。本机独立工程接入不作为实物验收 [C2713][C2770]。
Action: none
台北 2026-12-28 00:44。原 142 岗立即接办，独立于其他模型、删除与标签决定。只处理已登记项目的调用边界。按研究规范第 07 版和核对纪律 v4。原专项已收，不重复原验收，不接现场或实物。已有的计算结果不重作 [C13][C27][C1800][C2591][C2592][C2700][C2713][C2714]。

1. 在 T5 下 cl1331_wf_nuplan_142/pc_parent_1228 及其 records 新目录交最小父端调用候选和服务交接清单。本轮 PC 入口用修订后的 Batch.run，三件 [C2763][C2764][C2765] 成组核，原三件只作出处不得混用。沿上一单列出的器件和接口，除上述三件外按原清单及已核依赖取本机纯源码，使用新的自造数据。来源及范围为 [C2760][C2761][C2762][C2766][C2767][C2768][C2769][C2770][C2771][C2772]。上层未定的真实服务一律显式列为外接，不代设权限、代签或借替身认定现场已备。
2. 先列两项验收再写定程序和预期，运行前核摘要。第一项按实际父端调用顺序核主件提交与独立回读身份、同批行键和缓冲有效期。正常例在主件确认之后进入，错批或更换确认件应在依赖分析或写入前拒绝。第二项核独立写回和异常隔离。自造内存或本机临时服务按原接口提供观察证据，确认后单支算术异常保留主件和不依赖该支的输出。身份、撤回或权限错误仍须停。给同批最小正例和单字段反例及证据。与已验项目相同的例不另跑，重点是父端、独立确认和外部服务接法 [C2713][C2760][C2761][C2763][C2764][C2765][C2770]。
3. 同时报正式规模估算的依据、额外未证量及未能锁定的原受托父入口。若原件没有接法，以实际源和首个缺口交接，不能自造一个真实入口。原 241 接收与原开发盘点不重办，现仅本机合成，禁上站、开研究件或标签、真实套用、留存、评分、删除、推送、封存或改变科学定义。附第零步、前提和命令、原输出、新件差异及回执，首错停报 [C13][C1800][C2003][C2713][C2770]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2003 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FOUR_ROLES_20261226_2030.md | 5b9ba0f91ea9ee891d52cb8e6b730a9d8fbcf0e9332acff142e4dc23bd15ce4b
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C2700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_queue_28.json | 97ee7234824d7e0e130092009fd378acc71f1fa544e7b1f68221d925f20396ed
C2713 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WF_FAULT_AND_WATCH_20261226.md | 0f5f9e0c357544576402070c158f3cbc864eb4bcc33efe781a1423cb3be8fe2a
C2714 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WF_FAULT_AND_WATCH_20261226.txt | 0ff5a30d6967156141db54755b262cb68d496868c7311285a079ecb139ad8a0e
C2760 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\ACCEPTANCE_FAULT.md | a2fce9dcedfff5e45687f1a2de1bdd9d81ef51a09d71c62b122ceeec4f826302
C2761 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\fault_case.py | d07331fbf5edfd9ec11cc32f09e4910e3c1892efefc76861f0ac42a3fcca3698
C2762 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\repair.diff | bac221e0fa5611b7fc3d5ab756ad73a6a062c0c10f5e8f32fddd1556f4f5df2d
C2763 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\three_join.py | 089b33085ed84eb9187c08123c4d50d6f55fb2b828b1b3539a3c1599d549dbea
C2764 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\join_pc.py | 3b8c06247ea918a4b2a39b55e54b4b22c2739f0912bd53708180c83e2c805f38
C2765 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\final_join.py | f31412bae9f29530de54e846519559d107ea9637afdbb7de1535f0edb012083e
C2766 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\sources.txt | ab21167f248d8598d1addd80dce562618a40ec3084af1c929f71803c541fb909
C2767 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\records\fault_first.txt | dff7bf358281a8edca3340608722c0027f30ecc9e05e65b5e142244f42203848
C2768 | sha | T5\cl_mainline_coord_resume_20261226\takeover\WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md | 84fa08d62bbd5129d100ff14c627c67cf69ed7ae63c4df6287a1dcd91915538d
C2769 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.txt | 01361794c4091fdc98049e99c3a4096ea48911ad608a8903a382f9bdcf1a93a8
C2770 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\REPORT_WF_JOIN_FAULT_PC_20261226.md | 73511e8b9419e4df0768e19c16d3719cc3914e27c9cf7c2975299d928bd4316c
C2771 | sha | T5\cl1331_wf_nuplan_142\pc_join_fault_1226\CLAIMS_REPORT_WF_JOIN_FAULT_PC_20261226.txt | 0d6db755a942daf58aa860788879fd3dcb9539616728f71b636f6e07cc76198e
C2772 | sha | T5\cl1331_wf_nuplan_142\pc_join_1226\pins.tsv | 17790a126b6b19c1130f5c9a1063cf40268b504858b10f87f9b1d06829355019
```
