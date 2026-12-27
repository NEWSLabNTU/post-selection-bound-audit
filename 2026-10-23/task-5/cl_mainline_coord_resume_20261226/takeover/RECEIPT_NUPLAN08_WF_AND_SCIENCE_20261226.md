# nuPlan 交接核收及科研（11）科学侧回执

Tier 1 - 核收范围按实证逐项列出，未见终态保留。后续依据原件更新 [N01]。
Action: none
台北 2026-12-26 14:57。本单依据既有工程委托及研究规范，只核本机行政原件、文稿与源码。未发新现场请求 [C27][C41][C49][N01]。

## MTR nuPlan 开发集 08

核收原岗交付 r2 中的生产、回读和全量比较记录。两个作业和回读四次退出均为 0。原批次为正式 128、证书 1。比较 14:19:58 起，14:38:26 退出 0，2,915 窗、2,563,170 个动作，labels_read 为假。独立核读两份原生产回执及后续 14:52:13 记录的清单身份、时间和计数 [C03][C04][C05][C12][C15][C20][C21][C22][C24][C37][C38][C39]。

超过 1 毫米的动作在全部 64 路中有 2,238 个，保留六路中有 139 个，首选中有 36 个。首选同编号超线 30 个，另记编号改变 6 次。以上口径分列。全比退出码只证程序结束。原链已开始查因，14:51:57 第 00 片退出 0 并开始第 01 片。未见查因总判定，不重复派发。06、07 的判断与评分也不由本次核收放行 [C03][C04][C10][C37][C38][C39][C49][N01]。

## Wayformer 留出评分盘点

核收原实现、共同出手、三份补充与缺口的清单。原拒件保留，测试脚本固定调用被测实现，两个文件不存在版本替代关系。盘点不认证全表穷尽、与 AutoBot 逐项等同或实际受托服务可用。既有三颗无标签正式账与 W5 开发窗旁证按原界限分列 [C01][C02][C04][C05][C06][C07][C08][C09][C16][C17][C18][C20][C49]。

- 原 three 第 201 至 208 行以不动为底，不能从返回均值恢复开门强制单换的有符号供体值。原 flow 第 112 至 125 行未见最后两项的联合接入。双向照搬损失拆分必须保有当次的实际赢家、两颗误差和位移。两项均依已登记的最后一页，不扩大逐窗留存 [C04][C16][C35][C36][C38][C39]。
- 留出接标签、N6 起点逐替换增益仍待本人决定。清单 1 至 27 未在本次处置，不动备份，不推送 [C19][C41][C49][N01]。

## 科研（11）

工程核收及独立科学核阅均已到，仅对应原性质 2、3、4、15 的纸面补充。保留门位逐键比对和合法单换独立穷举，旧总量相同仍能出现分项符号相反。科学侧指出两类命中各自已经蕴含负号。分位算法的建议保留为建议，不代定新口径。缺少原位不作实测。无新增读取或机制程序启动 [C31][C32][C33][C34][C38][C39][C83][C84][N01]。

SUPERSEDED-OK after_host22.py 第 7 至 17 行为提交实现，after_host22_test.py 第 19 行引入实现，仅用于测试 [C06][C07]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NOTE_NUPLAN_RETURN_TEST_20261226.md | 579e04861116879bfa28db60f7eafb802d2dfc699d9495287a21f8a8b328a283
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NOTE_NUPLAN_RETURN_TEST_20261226.txt | d2e5c8b6c2536f3e7c51f4d966d62225ce0424679c5adad50eb2a0863381bb53
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26145203.txt | ad7cf4b38dadf62b2d74b8c397894a5d6492022a3b614ae5a6a6b64922a34801
C04 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\REPORT_NUPLAN_RETURN_20261226_r2.md | d11804cdf6e8acf37b8c8c1e9d212e35a0d7181a50dfe59e4dd96788f3a50902
C05 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\CLAIMS_REPORT_NUPLAN_RETURN_20261226_r2.txt | c9fed611a552e6ce11f1d11562b1181bc3330269eae3174d5f51eae2a523ee8b
C06 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22.py | 93a594dfb6490ac82a44be362474c541eaf8b3059a9287d4221636ed7d1f472d
C07 | sha | T5\cl1330_keyan10\wf\approval22\addenda\after_host22_test.py | 949a10e0a8d6b18b781954606c191be2871a4b4564a8b6483956d6fc950e11c0
C08 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_20261225.md | 39c07f8c25881fa5c70d2f232b4733930af3eacb32e8ff38b1db67c7860aa012
C09 | sha | T5\cl1331_wf_nuplan_142\exec\REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.md | a640a1bdefa9c43bf12e4acbac08501d98e7a6315e3e649bc0e5319e3acf59ef
C10 | sha | T5\cl1332_mtr_nuplan_118\exec\REPORT_MTR_NUPLAN_DEV_PREP_20261225.md | 29b6448e70a2f15e63d5b03917f9922bb6342a7e0ead32ac74fb9d10ea43b1b3
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_cert08_after_26141049.txt | a95db40c64740ae6fae8b07d1f41547475a0fccecb2e949473742334062ba119
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\eval_4090_118_20261212\records\score_gates_lookc_after08_w26143149.txt | e2b13575680ea011f132bd9cc63dade8f15a9eadd1ea5b9fc8a4a824fb66a7dd
C16 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_FINAL_ADDENDUM_v1.md | 873548c3064853986f7ad090ef6ecaa755053e2717e31693e1f36aff376e002a
C17 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_CALIBRATION_COSINE_v1.md | e4a3204dc89338b5938cb5f4253dca81e7bcecba11626a1486dcdaeec301cf10
C18 | sha | T5\cl_mainline_operations_20261222\PLAN_WF_NUPLAN_7B_SUPPLEMENT_v2.md | d00fde9356f3867d63a84490b8bb8352277271672cd9abcc9edc033782864438
C19 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md | 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C20 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_NUPLAN_RETURN_20261226.md | 52355b782980b20b9d2a27c150b5396b95d9095969d54483c7db7cd7f1ef44d8
C21 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_NUPLAN_RETURN_20261226.txt | cc4eef50ff09c5ea19ab612325580eeef4bc047988aee7518cd32df4517a48ca
C22 | sha | T5\cl1346_mtr_nuplan08_release_20261225\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md | eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616
C24 | sha | T5\cl1346_mtr_nuplan08_release_20261225\CLAIMS_RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.txt | dc4768fcf3801ca9d5c3d39afb204d8b597e83bf21d36e2c083b95f095522396
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C31 | sha | T5\cl_mainline_private_20261226\review_supp02\r2\REVIEW_GATE_QMIN_20261226.md | 0acae6a40b1c787f88588901364e2c6b18a14d7fb546277c16694c68c4bfd40f
C32 | sha | T5\cl_mainline_private_20261226\review_supp02\r2\CLAIMS_REVIEW_GATE_QMIN_20261226.txt | f616db23058f05b9fdd7bdd10e06525933e891ec91afa3d958638b673da9ef41
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_R5_SUPP02_20261226.md | 24a1c6b67fcb6ca5c4c0df6e652d002b568ca89222f04c36f821987e58160ac4
C34 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_R5_SUPP02_20261226.txt | 4a910ae5e1b5e9884a47e44c7e1d43b5064ef63bab80db02312dd13695215383
C35 | sha | T5\cl1330_keyan10\wf\approval22\calibration_pc01\flow.py | d7365fccccea4d741cf5b2819d4c31854a0ab9ca359eae989fc3ec3028e00cee
C36 | sha | T5\cl1328_wf_origin\nuplan_donor_pc22\calibration_v1\three.py | 5ad9d9af9ff384f097a257e21afab06aa9a6d317e5a19a1aef0fa5d749316dc2
C37 | sha | T5\cl1332_mtr_nuplan_118\return26_codex02\records\later.txt | 55624b8144b279aabc9fc5755cb1f42e7996971a107b131cee39b031d8b9b2ab
C38 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_08_and_reviews_1226.py | 3f818df818b51f9295fc15becc7f1414ebfeb40b3b11a164f8ec38cd64b1a717
C39 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\admin_and_reviews_01.txt | 35276235d231ba24e654909dadbd12b97c56b8e4ce4312a3a63529cf92281105
C41 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C49 | sha | T5\cl1347_coordinator_20261226\HANDOVER_TO_CODEX_COORDINATOR_20261226.md | 07a108e8a30ffd4f92bd0712907a2e15696e4ec3fa5498996655a41254edeaa1
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.md | df46bd1d33c495141389616a965ca10ef4c1828f8e0beb69a8237d2002c518b4
C84 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\CLAIMS_ACCEPTANCE_PLAN_WOMD_R5_20261226_SUPP02_GATE_QMIN.txt | 00f0764abc5c32a9c60acc6c6c58344dfdc1561e11f36e184e7660d49f950792
N01 | nocode | 统筹界定已核收范围和仍待判定事项
```
