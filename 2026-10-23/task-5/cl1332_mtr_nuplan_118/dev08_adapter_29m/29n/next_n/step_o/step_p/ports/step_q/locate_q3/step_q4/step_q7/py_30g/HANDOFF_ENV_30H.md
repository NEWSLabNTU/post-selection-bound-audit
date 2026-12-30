# 开发 06 首笔与 07 独立环境审核表　30H [C5800][C5801][C5900]
Tier 1 - 环境保管岗交统筹独核并供版本岗装配，本机待审，未签发 [C5900][C5901][C5101]。
Action: none
台北 2026-12-30 12:42。优先核 records/ENV_FIELDS_06H.tsv 的逐件定位、原摘要及余项。对应保管程序 keeper06.py 与原 WORKER_06G.in.json 均沿已交原件。可以送审首笔，不等后笔核销。真实放行号和授权时点均未据签发填入 [C5812][C5016][C8627][C5904][C5907][C5944][C5900]。

## 第 0 步与复用范围 [C5802][C5803][C5902]
按两技能第 07 版和纪律 v4，先核相邻回执存在、绑定、末行 PASS 与填时后正文逐字节摘要。只接第三项与共同条款。对原独立分工、同版软件及版本岗首颗原稿核到原交接和同一部署身份，无相反原证。SOURCE_06_G 的 keeper_pin 为原未填来源位置，worker06_g.sources 按设计不生成此字段。新工单另传实际保管程序，保留原稿。后颗单列和原停点均不变 [C5800][C5801][C5802][C5803][C7012][C7013][C5900][C5901][C5047][C5048][C8632][C8633][C8605][C8631][C5935][C5903][C5904][C5101]。

## 1　两颗给审核方的字节 [C5804][C5805][C5808][C5809]
- 01_s06_f3 的 keeper06.py 为 a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a。以 BUNDLE_06G.in.json 作为部署审核原字节，已对到版本岗 SOURCE_06_G 的 runtime_source。RUNTIME_06H.json 为该清单的 runtime 子对象按原规范编码，摘要 a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5。审核通过后给 worker06_g.freeze 的 reviewed_runtime 传解析后的这个对象。另交 SITE_REVIEW_06H.in.json，仅作九件候审稿 [C5016][C8627][C5036][C8605][C5811][C5810][C5812][C5903][C5904][C5905][C5915][C5916][C5921]。
- 03_s07_f3 独立取 keeper07.py、WORKER_07G.in.json、REFERENCE_07G.in.json、BUNDLE_07G.in.json。相应三件为 ENV_FIELDS_07H.tsv、RUNTIME_07H.json、SITE_REVIEW_07H.in.json。不能套用首颗 freeze。入场时另核先前两笔的递增站号、真实核销和六类不复用身份，不影响先审此颗软件 [C5017][C5037][C5038][C5039][C5815][C5814][C5813][C5908][C5910][C5943][C5930][C5932]。
- 两颗运行表的主机和软件版本均为 newslab-server-241、Python 3.10.22、NumPy 2.2.6、h5py 3.16.0。对两表七十个共同末级字段，三十一处差异为十五个模块的 path、real 和 mtr_binding 的 sha256。保留各颗路径与字节，禁止把后颗直接套用首颗绑定。原判只认各自原锁 [C5811][C5814][C5922][C5923][C5816][C5817][C5911][C5912][C5913][C5914]。

## 2　可以落实的来源和独立填件人 [C5812][C5815][C5924]
- 本岗已交四份可直接引用的原件。documents.python 由 host_q2.py、documents.numpy 由 request_r2.sh、documents.h5py 由 official.whl、documents.gate_source 由 cl149_gate.py 给出。原 Python 和 h5py 角色另以统筹已采纳的 PYTHON_30G.json 及 H5PY_F.in.json 为准。各母件、角色投影和当时实载按原记录分列，沿用既有批准，不升级历史结论 [C8476][C4416][C1024][C7936][C4422][C1122][C5000][C5047][C5939]。
- 统筹独核部署与导入。各颗 deployment 与 imports.binding 同取本颗 BUNDLE 的原字节摘要。保持 SOFTWARE_ONLY_NO_DATA 和原 history。实审成立才填 reviewed_before_entry 并提供 deployment.doc、imports.doc。Wayformer 评分环境原保管方另给 wayformer.doc，载明对照 host 和三个 versions 字段。已有解释器锁没有兼证对照，不能用本颗表自填。原程序只比较同异。三个原件各自的原字节摘要填回 documents，再独核完整 reference.json 原字节。两张表保留全部未决位 [C5035][C5036][C5038][C5039][C5906][C5909][C5919][C881][C890][C5147][C5148][C5149][C5218][C5946][C5216][C5947][C5217][C5948]。
- 九件的部署投影由原三件、五件补充和单件组成。八件签收与单件静态安装摘要分列。审核稿四处空位为 attempt、gate_reviewed、imports_reviewed_before_entry、other_dependencies_covered_by_original_runner。真实受理后由统筹按当次标识、门源码、导入与其他依赖逐项鉴真，独立给 reviewed 和 review_pin，再用 route_7.site 产生同次 site 并独核其摘要。审核稿不能直接传作 reviewed，也不能提前把静态八件或一件当运行时载入证据 [C5810][C5813][C5806][C5807][C7696][C7697][C7937][C7814][C7815][C952][C870][C883][C893][C5924][C5151][C5931][C5219][C5222][C5929][C5220][C5221]。
- 本人许可与独占号等有原证后，原签发端先给本笔专有 issue_pin。site.attempt 取该标识。统筹对本笔 custody/admission.json 的十字段鉴真并绑定，issue 取此单实际字节摘要。时间留在授权原记录，不在 admission 增键。受托工单的 keeper_pin 只认实际程序，行政保管凭据另核。版本岗调 freeze 时传 issue、最终 request_sha256、原 keeper06 字节、独核的 keeper_pin 和 reviewed_runtime。规格和 worker 依此形成，再由统筹 compare 与独立持有的最终原字节核回，另核受控启动、原日志和未用。真实请求与派生摘要尚空，启动、父进程和本次载入等当次证据按原门同次取得。本次未运行 freeze、compare、现场或业务程序 [C5900][C5047][C5046][C5201][C5206][C5202][C5203][C5931][C5915][C5918][C5933][C5917][C5934][C5920][C5944][C5812][C5815]。

## 3　验收计划、前提和破坏性命令扫描 [C5818][C5819]
原程序和已验性质沿 PLAN_KEEP_G 与原回执、原首验，未增加执行程序或重跑。本次增量只摘原文、以版本方原字段核本岗部署和运行表、分列候审原件并比较差异。固定脚本与原输出为 source_30h、field_basis_30h、review_tables_h、diff_runtime_h 的同名 py 和 records 下 txt。脚本前后摘要及观察预期见各原件，两份来源表各三十二行，九件核范围为静态来源及主表四项对应关系。没有据此推断实装现态或历史环境 [C5029][C5030][C5033][C5804][C5805][C5806][C5807][C5808][C5809][C5816][C5817][C5907][C5910][C5936][C5937][C5938]。
附 records/scan_env_nm_h.txt 原样。来源为本会话 Codex 记录第 36085 至 36409 行，前段接 records/scan_kg.txt。扫描含并行辅助格。命令五十二、工具调用四十二、编辑十八，分类可交叠，未解析零。三个词面命中均为既有记录与扫描说明，没有站端调用或破坏性动作。前提按节号、背景和工具逐项列出，同源两编号沿原件。扫描后手补本扫描运行及回读、本交接和辅助格交接、各自门与回执、门输出和摘要回读。文证门按既有设计读取引证与自身依赖，未覆盖系统级事件。尚待签发的实体见第二节，未以列目录推断任何原件不存在 [C5045][C5193][C5818][C5819][C5925][C5926][C5940][C5941][C5942][C5949][C5928]。

SUPERSEDED-OK MTR_WF_ENGINEERING_30H.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5800]。
SUPERSEDED-OK CLAIMS_MTR_WF_ENGINEERING_30H.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5801]。
SUPERSEDED-OK ENV_FIELDS_06H.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C5812]。
SUPERSEDED-OK keeper06.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5016]。
SUPERSEDED-OK WORKER_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8627]。
SUPERSEDED-OK zero_mtrh.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5802]。
SUPERSEDED-OK zero_mtrh.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5803]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK HANDOFF_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5047]。
SUPERSEDED-OK CLAIMS_HANDOFF_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5048]。
SUPERSEDED-OK HANDOFF_F3_30G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C8632]。
SUPERSEDED-OK CLAIMS_HANDOFF_F3_30G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C8633]。
SUPERSEDED-OK SOURCE_06_G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C8605]。
SUPERSEDED-OK worker06_g.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8631]。
SUPERSEDED-OK source_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5804]。
SUPERSEDED-OK source_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5805]。
SUPERSEDED-OK review_tables_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5808]。
SUPERSEDED-OK review_tables_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5809]。
SUPERSEDED-OK BUNDLE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5036]。
SUPERSEDED-OK RUNTIME_06H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5811]。
SUPERSEDED-OK SITE_REVIEW_06H.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5810]。
SUPERSEDED-OK keeper07.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5017]。
SUPERSEDED-OK WORKER_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5037]。
SUPERSEDED-OK REFERENCE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5038]。
SUPERSEDED-OK BUNDLE_07G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5039]。
SUPERSEDED-OK ENV_FIELDS_07H.tsv 只引用本单指定原版及其对应角色，旧许可不沿用 [C5815]。
SUPERSEDED-OK RUNTIME_07H.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5814]。
SUPERSEDED-OK SITE_REVIEW_07H.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5813]。
SUPERSEDED-OK diff_runtime_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5816]。
SUPERSEDED-OK diff_runtime_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5817]。
SUPERSEDED-OK host_q2.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C8476]。
SUPERSEDED-OK request_r2.sh 只引用本单指定原版及其对应角色，旧许可不沿用 [C4416]。
SUPERSEDED-OK official.whl 只引用本单指定原版及其对应角色，旧许可不沿用 [C1024]。
SUPERSEDED-OK cl149_gate.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C7936]。
SUPERSEDED-OK PYTHON_30G.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C4422]。
SUPERSEDED-OK H5PY_F.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C1122]。
SUPERSEDED-OK live_30g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5000]。
SUPERSEDED-OK REFERENCE_06G.in.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C5035]。
SUPERSEDED-OK current_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C881]。
SUPERSEDED-OK current_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C890]。
SUPERSEDED-OK field_basis_30h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5806]。
SUPERSEDED-OK field_basis_30h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5807]。
SUPERSEDED-OK RELEASE_4.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7696]。
SUPERSEDED-OK THREE_4.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7697]。
SUPERSEDED-OK PUBLICATION_6.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C7937]。
SUPERSEDED-OK HANDOFF_RB_12867.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C7814]。
SUPERSEDED-OK CLAIMS_HANDOFF_RB_12867.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C7815]。
SUPERSEDED-OK STATIC1_12874.json 只引用本单指定原版及其对应角色，旧许可不沿用 [C952]。
SUPERSEDED-OK route_7.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C870]。
SUPERSEDED-OK software_706.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C883]。
SUPERSEDED-OK software_707.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C893]。
SUPERSEDED-OK admin_link.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5046]。
SUPERSEDED-OK scan_env_nm_h.py 只引用本单指定原版及其对应角色，旧许可不沿用 [C5818]。
SUPERSEDED-OK scan_env_nm_h.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5819]。
SUPERSEDED-OK PLAN_KEEP_G.md 只引用本单指定原版及其对应角色，旧许可不沿用 [C5029]。
SUPERSEDED-OK CLAIMS_PLAN_KEEP_G.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5030]。
SUPERSEDED-OK accept_keeper_g.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5033]。
SUPERSEDED-OK scan_kg.txt 只引用本单指定原版及其对应角色，旧许可不沿用 [C5045]。

```claims
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70
C5801 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_WF_ENGINEERING_30H.txt | a211d46bd91d72401f7b222b473ffeac7c25bca3e05c2219d3a1e4e3c072e9fc
C5900 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 7 | contains "原环境岗优先交我可用的保管文件"
C5901 | line | T5\cl_mainline_coord_resume_20261226\takeover\MTR_WF_ENGINEERING_30H.md | 8 | contains "仅用对应任务已有授权的普通软件"
C5101 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\mandate_g.txt | 4 | contains "职责直接指定你为 06 及 07 的受托执行保管岗"
C5812 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\ENV_FIELDS_06H.tsv | e619aa68fe74650fe40605d9bd2aa2907d4b3568305422143fa8f9a3e4afbacd
C5016 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a
C8627 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_06G.in.json | be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722
C5904 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 26 | contains "01_s06_f3 keeper"
C5907 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 33 | contains "table rows 32"
C5944 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 18 | contains "DEPLOY_06_G.json"
C5802 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\zero_mtrh.py | 7925316ca13847e291b77b1c8664c76e8db6e6fb4c4443eb5f75b555fbfc69d0
C5803 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_mtrh.txt | 804a4d3c237da43b0e128070ec226bdb4882ad802b841bdf663b511901e9100b
C5902 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\zero_mtrh.txt | 4 | contains "RESULT: PASS"
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C5047 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_KEEP_G.md | b86897d4de40564b80b56dc8a5871d9455970d82935c2b0711806d84d5e5cb7f
C5048 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_KEEP_G.txt | 533bb5d8c071ca746e9f3ed576f99740e094fdd6608a04ae07a630ebb8cbb93a
C8632 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 1e1f8c8d575f5f32c6dd45a51932d3b8dcff2756ab2065ee4e2d0c74ed00c8fa
C8633 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_F3_30G.txt | d10b951944817dea87d580731455f71f04990c97becf9114dcc5a8f4e89e82d1
C8605 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\SOURCE_06_G.json | e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8
C8631 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef
C5935 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 124 | contains "keeper_pin=None"
C5903 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 10 | contains "source bundle versus deployment"
C5804 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\source_30h.py | 5d956594fae766b4a39d5b2f399001a84775a580cd9440b916ccf7c6d0647367
C5805 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_30h.txt | f30b6a5052d871c7fc63ca4039428dca9c2e912ce8c59040b0ef4d2fa863a1ed
C5808 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\review_tables_h.py | dc4333ea6a6f689802022d290b40d069a8d79cbb8cd266322c3bd42879ec6a46
C5809 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 58fc0fb6b694bf4816379eaa72768b39f193f8ce5938ddb4457d03c7f4412db5
C5036 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_06G.in.json | 77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b
C5811 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_06H.json | a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5
C5810 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_06H.in.json | 7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d
C5905 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 27 | contains "reviewed_runtime encoding"
C5915 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 127 | contains "def freeze"
C5916 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 133 | contains "enc(reviewed_runtime)"
C5921 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 11 | contains "keeper_bytes"
C5017 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper07.py | baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1
C5037 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\WORKER_07G.in.json | 281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e
C5038 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_07G.in.json | 5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa
C5039 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\BUNDLE_07G.in.json | 14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a
C5815 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\ENV_FIELDS_07H.tsv | 761a4e2ab19ae6978e6c6379a12d79fbc67944a44a47b60180466401bcb3b76a
C5814 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\RUNTIME_07H.json | e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab
C5813 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\SITE_REVIEW_07H.in.json | 4dae838ad712b2ed105eda287c362729aefac275d81e2fdb3c9fcbaf6f25cc8e
C5908 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 39 | contains "03_s07_f3 keeper"
C5910 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 45 | contains "table rows 32"
C5943 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 19 | contains "DEPLOY_07_G.json"
C5930 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 107 | contains "02_s06_score"
C5932 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 113 | contains "reused identity"
C5922 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_30h.txt | 298 | contains "3.10.22"
C5923 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_30h.txt | 307 | contains "3.16.0"
C5816 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\diff_runtime_h.py | 97ce65dcba81f3675095776c1919be77f741a78fd838be511e4022e5b7031e97
C5817 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 076a536de69aec1206be518526951134806df04618a2020d2619c7d079cf306d
C5911 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 37 | contains "70 31"
C5912 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 12 | contains "mtr_binding.sha256"
C5913 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 6 | contains "bundle_s06"
C5914 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 36 | contains "bundle_s07"
C5924 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 20 | contains "named inputs"
C8476 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29n\ready_n\next_n\cg_ready_o\joint_o\origin2\step_p\step_q\step_q2\step_q3\host_q2.py | 490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7
C4416 | sha | T5\cl1328_wf_origin\nuplan_service241_import_pc01\short01\request_r2.sh | e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5
C1024 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl | 8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d
C7936 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\cl149_gate.py | 04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14
C4422 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\PYTHON_30G.json | 8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c
C1122 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\H5PY_F.in.json | 6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700
C5000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\live_30g.txt | 94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce
C5939 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\source_30h.txt | 289 | contains "UNVERIFIED"
C5035 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\REFERENCE_06G.in.json | 1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09
C5906 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 28 | contains "pending docs"
C5909 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 40 | contains "pending docs"
C5919 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 20 | contains "独立依据"
C881 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592
C890 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868
C5147 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 103 | contains "bundle=dict"
C5148 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_707.py | 103 | contains "bundle=dict"
C5149 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 105 | contains "binding"
C5218 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 107 | contains "reviewed_before_entry"
C5946 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 75 | contains "sha(buf)"
C5216 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 109 | contains "versions"
C5947 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 110 | contains "peer"
C5217 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 111 | contains "comparison"
C5948 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\current_706.py | 112 | contains "host"
C5806 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\field_basis_30h.py | 56f4328d99ffb6cc9e0ef2119e863c51fef8db4b40e9c8f24f8c1fd09b992f5a
C5807 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\field_basis_30h.txt | 1f0d14eae9123fb3794981ff55b44d9c17d444c91cfc586f5fd61b0bf695d74b
C7696 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\RELEASE_4.json | 06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8
C7697 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\THREE_4.txt | 1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0
C7937 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\PUBLICATION_6.json | 87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a
C7814 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\HANDOFF_RB_12867.md | 6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39
C7815 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\installed\CLAIMS_HANDOFF_RB_12867.txt | c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de
C952 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\STATIC1_12874.json | 7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f
C870 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4
C883 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_706.py | 5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65
C893 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\software_707.py | b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7
C5151 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 53 | contains "def site"
C5931 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 66 | contains "attempt=attempt"
C5219 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 67 | contains "installation=installed_pin"
C5222 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 68 | contains "gate_reviewed"
C5929 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 69 | contains "other_dependencies_covered_by_original_runner"
C5220 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 70 | contains "reviewed"
C5221 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\route_7.py | 71 | contains "review=review_pin"
C5046 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C5201 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 98 | contains "owner_pin desk_pin keeper_pin"
C5206 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 144 | contains "before site review"
C5202 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 130 | contains "issue = _sha(raw)"
C5203 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\keeper06.py | 137 | contains "approved worker"
C5918 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 137 | contains "@REQUEST_SHA@"
C5933 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 134 | contains "spec.update(issue=issue"
C5917 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 145 | contains "def compare"
C5934 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\worker06_g.py | 142 | contains "authorization=False"
C5920 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_F3_30G.md | 21 | contains "同次"
C5818 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\scan_env_nm_h.py | 954ea2242eaf2c7d2eb89026ec0e03dc80ec277720f268956f5b1eecb054e292
C5819 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 4f984612de8115db62be522bf64914d6bc630b6aaab0641a6fa6ca6290aa826b
C5029 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\PLAN_KEEP_G.md | 07eaf595390d4ac636aaf5e98e59e8430daa19f838480c07a44e7afcb72451d3
C5030 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_PLAN_KEEP_G.txt | 27821f81aea2c449a27258560a9176641818018aebd168e731c89be79d4b533a
C5033 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\accept_keeper_g.txt | 7a98e133a4d629875c2c108472e67a9331a455370f46a5ef752c6f0c11bc3a09
C5936 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 47 | contains "script after"
C5937 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\review_tables_h.txt | 48 | contains "RESULT: PASS"
C5938 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\diff_runtime_h.txt | 39 | contains "RESULT: PASS"
C5045 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 5cd513815d8118c653460d7ad321446b1228319365472754ae39056cae6c2dcb
C5193 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_kg.txt | 217 | contains "SUMMARY 35444 36084"
C5925 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 119 | contains "SUMMARY 36085 36409"
C5926 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 120 | contains "FLAG lexical occurrences only"
C5940 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 8 | contains "36098 SSH"
C5941 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 113 | contains "36400 SSH"
C5942 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 117 | contains "36408 SSH"
C5949 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 122 | contains "SSH scope no new site call"
C5928 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\records\scan_env_nm_h.txt | 251 | contains "SCOPE end 36409"
```
