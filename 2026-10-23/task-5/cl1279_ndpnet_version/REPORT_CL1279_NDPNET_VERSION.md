# CL1279 | NDPNet WOMD · 243 原进程版本鉴别与实际可跑范围 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:15 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

SUPERSEDED-OK ssh_log.py 通用 243 原通道。另一个 cl447_s15 专用入口不适用 [C03][C10][C11]。

**结论。** 在两项已发现的候选内，原始三颗 CUDA 作业只能来自支持 CUDA 的项目环境，最强旁证指向 Torch 2.8.0+cu128。不能把今天的加载记录倒填成历史三进程的版本自报。若有第三个历史版本、当时替换过库或加载路径，靠小样本不能排除。环境表应写作“二选一排除，历史精确版本未直接实证”，保留送签缺口。[C01][C16][C17][C18][C19][C22][C29][C32]

## 实际核查
1. 06、07、08 原脚本第 22、26、26 行均走项目 venv 与 cuda:0。#9412 第 2–16 行逐颗核过原入口、日志、回执身份，三份日志版本行均无命中，回执无相应运行时键。#9411 第 22–23 行的两个在场进程加载项目 venv 的库，它们不能代表已退出的三进程。[C16][C17][C18][C19][C21][C22]
2. #9411 第 3–20 行、PACKAGE 表第 2–7 行列解释器、包记录的原始纳秒和本地时间。项目 dist-info/METADATA 修改于台北 12 月 9 日 17:01:00。RECORD、INSTALLER 和系统 egg-info 另列。盘点脚本第 25、35 行所查位置未返回 Torch 的 conda-meta 记录。mtime 和 ctime 是旁证，不证明安装后从未替换。[C02][C19][C31][C34]
3. #9412 第 26–28 行分别用两条原路径解析。系统 1.8.0a0 无 CUDA 构建、无设备计数入口，原设置下无法提供第二组前向，记不可运行。未换 CPU，未重装。项目 2.8.0+cu128 支持 12.8。比较对象只有项目版与旧账，不能把两套版本写成实测胜负。[C01][C19][C21][C22][C27]
4. 按两份事前计划使用原 CL1167 默认设置和相同前 8 窗。#9413 核项目来源。#9414 第 3–94 行的 84 条实测文件摘要及 8 条历史摘要分列，部署表列预期与实际。运行时见第 98、110、122 行，Torch 2.8.0+cu128、CUDA 12.8、cuDNN 91002、NumPy 1.21.5、highest，cuDNN deterministic、全局确定性、benchmark 均为关。三个独立进程总墙时 64.599 秒，退出 0。标准错误提示构建字体缓存。[C11][C12][C13][C14][C23][C24][C25][C26][C27][C28][C29][C30][C33][C35]

## 逐颗对照，长度单位 mm
仅 S0。六路前 30 帧同号最大单坐标绝对差与同机两遍的全窗历史最大值比较。首选取各自原生分数首最大。首选位移是逐帧欧氏距离均值，每窗只有一个动作，两种加权相同。来源为 #9414 第 98–107、110–119、122–131 行，TABLES_243_01 第 1–3 行，脚本第 73–84 行，汇总表第 2–4 行。[C07][C08][C25][C29][C31][C32]

| 种子 | 坐标逐位相同窗 | 分数逐位相同窗 | 首选变 | 最大差 / 既往峰值 | 首选动作均值 = 窗均值 |
|---|---:|---:|---:|---:|---:|
| 06 | 0/8 | 0/8 | 0 | 0.011130 / 0.022888 | 0.00071338 [C07][C29][C32] |
| 07 | 0/8 | 0/8 | 0 | 0.010972 / 0.022889 | 0.00041816 [C07][C29][C32] |
| 08 | 0/8 | 1/8 | 0 | 0.007369 / 0.022821 | 0.00010037 [C07][C29][C32] |

三颗均在历史观测范围内。历史最大值没有校准为容许线。固定前八窗不能代表全部动作，未证明 V，也不能借此启用 118 对 243。保留 243 原账，不做严格重建，不评分，不改变 243 原任务。[C01][C07][C10][C27][C29][C32][C36][C38]

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1279_ndpnet_version\inventory79.sh | 1218eaa05333a594830c24feafed9d90261ad4ac1bca833e586750a0a591c98e
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P2_r2.md | 7e27adb21355e662c2a43906596e92982eb038486ab1f68265b5fe2a0065ebde
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 8ca0d834843d95a7169d55e03e3dfeda98f4409d947ab748f7ccc26c97cfbc1b
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C11 | sha | T5\cl1279_ndpnet_version\PLAN_CL1279_VERSION_r2.md | 9f4598143d9b6daefdc0237b02696df31bdac4f4d4ddd505600ec30fc1d19858
C12 | sha | T5\cl1279_ndpnet_version\CLAIMS_PLAN_CL1279_VERSION_r2.txt | 302a029776525baa796de3d30b196a35bc34be9749494671997c8c49fa5b5f64
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\expected.json | bbda643a361d19fb05ab9c121482e3995a2e2ad520ef547957454842499ae260
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_formal.py | 62e5f244a6a0b76693a3de543c388b03d1930eb687228b045e4a45126b3ea211
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP08_243_FORMAL_CL1017.sh | 1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f
C19 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9411_10.4.42.243\stdout.txt | 81988ef1fdccd0e03a86f3d34e288949cada33423a52f790329d29d77f7ba39b
C20 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9411_10.4.42.243\meta.json | e7d37d47c29d01f0681dce905f05371812c392e03a300c78c6322f12c93a6aa2
C21 | sha | T5\cl1279_ndpnet_version\verify79_r2.sh | 82c7f922adce76ce107d2d3c61873d3ae373a57a156e36832f16b4d27cb3d811
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9412_10.4.42.243\stdout.txt | 599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817
C23 | sha | T5\cl1279_ndpnet_version\deps79.sh | 1332fe7272e7801c92a711eaf4585b0db705c5576c6698fa279a86fd999e4aa3
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9413_10.4.42.243\stdout.txt | 4b4039b43c97f0e9e2fe8a68c4b577d2cb72fc65c38098133cd9ee4218ba169f
C25 | sha | T5\cl1279_ndpnet_version\version_s0_243.sh | ce3e9a60725754487c3c0c16c044a6f7744286a01940eb8cc3df5b5e69ff45e8
C26 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C27 | sha | T5\cl1279_ndpnet_version\PLAN_CL1279_S0_243.md | 9147b5ac199e20e2fa7601c787e5a52de81fde1845a4dcaf4945582afedbd691
C28 | sha | T5\cl1279_ndpnet_version\CLAIMS_PLAN_CL1279_S0_243.txt | 13daf44cfaddbd6d028cbf55c32ec736293cd73e1e8d119b6b5372d141f97575
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\stdout.txt | ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\meta.json | 6f4f7cba5c065eb27eedf9f67c8f80e6b62a65a3808ff728480a9ad167eab08d
C31 | sha | T5\cl1279_ndpnet_version\summarize79.py | bb8e106c4e7a49dc32362929aa59c03d8e96cd5868211b5faf31c27e9d86f2dd
C32 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C33 | sha | T5\cl1279_ndpnet_version\DEPLOYMENT_CL1279.tsv | b53252827162eb81064b242bc93005346ac8469acc2684b4e207741aeda818c6
C34 | sha | T5\cl1279_ndpnet_version\PACKAGE_CL1279.tsv | 0aae7706e5d021ddb5a72d83acd6af89a0d5d5dba02bed0412152f684336180f
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\stderr.txt | cace1071573ef725e762e8856427937617c8c67e5d0784c45c0e854e56a803a8
C36 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C37 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C38 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
