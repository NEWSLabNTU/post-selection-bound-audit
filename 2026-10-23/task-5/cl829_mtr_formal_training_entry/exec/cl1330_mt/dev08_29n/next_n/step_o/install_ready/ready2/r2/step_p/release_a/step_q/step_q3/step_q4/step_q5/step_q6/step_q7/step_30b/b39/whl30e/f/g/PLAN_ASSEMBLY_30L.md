# 首笔单次装配增量验收 [C1452]
Tier 1 - 原版本岗本机第一项，若接错同批原证会混淆实际接收和软件准备，故核新增的字段与调用次序 [C1452][C9148]。
Action: none

## 第 0 步　沿现行分工 [C1452][C1453]
使用第 07 版两技能，版本依据为 T5/cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv [C7013]。按 v4 核回执存在、两件摘要、末行及填时后绑定，前置程序和原输出随附 [C7012][C1454][C1455]。
统筹已核副本，原环境岗采样另令。这里仅接原初核软件的输出结构和已核行政帧返回，不碰当次原件或真实端点。原分工与已有交接、双卷口径未见相反文证。旧实测不复用，旧软件不改 [C1452][C9072][C9073][C9043][C9044][C9045][C9150][C9151][C6100][C6101][C1456][C1457][C1458][C1459]。

## 验收计划　仅本次连接 [C1452][C7012]
各行用同目录 check_assembly_30l.py，SHA-256 为 90141c3c74b2e756fb09014d4cd86186014de21644f38c5cf997d9de42d91203。对象 assemble06_l.py 的 SHA-256 为 773c069cce16c5bf933a12c81d44f888c10b63241d162461bb65324ab812192d。原程序 issue06_k.py 为 66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22。文证核过后按本计划一次，核前后原摘要，原始输出 records/check_assembly_30l.txt [C1461][C1460][C9148]。
|性质及原据、同一核对程序 [C1452][C1461]|应通过及预期|仅改单项应拒|
|---|---|---|
|初核输入和独立来源 [C9045][C8912][C8864][C1461]|虚构本机头与站端头按各自来源传给原核对，不代填独立凭据|只改预约标志须在核交前拒，另各改用途或写端身份须拒|
|判定步估计与承诺 [C6100][C6110][C6123][C1461]|本版各卷 268435456 字节、控制 67108864 字节，按 6.6 小时起算，保留独立较长时长，费用完整性不代填|仅改原软件返回的控制项一字节须拒|
|单次环境实测与用途、发行调用 [C6732][C9148][C9149][C1397][C1461]|静核同一帧传入一次，五个原函数参数均可绑定，四次独立交还按序，核销只保留方法|只改末段所属批次须拒|
|独立回读和临发 [C6129][C8705][C3322][C1216][C1461]|虚构六件字节逐项保留，原历史三字段与当前输入分开，未证新鲜性不代填|只缺规格或仅把工作程序原字节改为文字，分别须拒|

## 前提文件与扫描范围 [C7012][C1452]
前提如上，交接另附本段 Codex 自有扫描和逐项底单。限普通定义、原行政字段与不具授权能力的虚构结构。无实发核交、原试验复跑、实际受理或退出操作，不运行原采集器和原初核程序 [C1452][C1460][C1461]。

SUPERSEDED-OK 01_s06_f3.bindings.in 本颗的原登记固定字段 [C1216]。
SUPERSEDED-OK enter_request06_j.py 同版原单笔内存入口，沿原交接 [C1397]。
SUPERSEDED-OK FLOW_30L.md 本次仅第一项现行工程单 [C1452]。
SUPERSEDED-OK CLAIMS_FLOW_30L.txt 第一项派发原回执 [C1453]。
SUPERSEDED-OK zero_30l.py 本次第零步核对 [C1454]。
SUPERSEDED-OK zero_30l.txt 第零步原记录 [C1455]。
SUPERSEDED-OK sources_30l.py 本次原件和软件接口绑定 [C1456]。
SUPERSEDED-OK sources_30l.txt 原件和接口定位的记录 [C1457]。
SUPERSEDED-OK schema_30l.py 本次只核行政字段与成本出处 [C1458]。
SUPERSEDED-OK schema_30l.txt 本次行政结构取证输出 [C1459]。
SUPERSEDED-OK assemble06_l.py 本次单次装配增量，依原接口 [C1460]。
SUPERSEDED-OK check_assembly_30l.py 仅核本次新增的字段与调用 [C1461]。
SUPERSEDED-OK BINDINGS_0607.in.json 只取首笔原行 [C3322]。
SUPERSEDED-OK P06_VOLUME_ORDER_29J.md 本项沿用判定步现行双卷口径，不沿用旧现场样本 [C6100]。
SUPERSEDED-OK CLAIMS_P06_VOLUME_ORDER_29J.txt 该双卷口径回执 [C6101]。
SUPERSEDED-OK desk29j.py 首笔临发使用的原核对程序 [C6110]。
SUPERSEDED-OK volume29j.py 双卷接收和临发核对原接口 [C6123]。
SUPERSEDED-OK entry29.py 首笔六件独核原接口 [C6129]。
SUPERSEDED-OK receive_join_j.py 原行政帧接收和末段投影 [C6732]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本单沿用第四版核对纪律 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本单第七版发行依据 [C7013]。
SUPERSEDED-OK admin_link.py 原保管投影程序 [C8705]。
SUPERSEDED-OK receive06.py 原行政接收程序 [C8864]。
SUPERSEDED-OK access_io.py 本笔预约和关闭格式，限静读程序 [C8912]。
SUPERSEDED-OK HANDOFF_P06_JOIN_30J.md 沿原受托岗同一笔工程交接 [C9043]。
SUPERSEDED-OK CLAIMS_HANDOFF_P06_JOIN_30J.txt 原受托岗交接回执 [C9044]。
SUPERSEDED-OK custodian_initial_30k.py 只看原统筹初核软件的输出结构，未开初核实件 [C9045]。
SUPERSEDED-OK P06_ISSUE_PREP_30K.md 原分工及角色约束延续 [C9072]。
SUPERSEDED-OK CLAIMS_P06_ISSUE_PREP_30K.txt 原分工回执 [C9073]。
SUPERSEDED-OK issue06_k.py 实接上一版原程序，保持原判据 [C9148]。
SUPERSEDED-OK CALL_ISSUE_30K.txt 原版分段接口用作字段依据 [C9149]。
SUPERSEDED-OK HANDOFF_ISSUE_30K.md 承接已交原版，原件保留 [C9150]。
SUPERSEDED-OK CLAIMS_HANDOFF_ISSUE_30K.txt 原版生效文证回执 [C9151]。

```claims
C1216 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\review\01_s06_f3.bindings.in | 9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff
C1397 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\enter_request06_j.py | c39daa521e56ec60bbe9971de8a36648903873620bd66ecc8190868e0a8232a2
C1452 | sha | T5\cl_mainline_coord_resume_20261226\takeover\FLOW_30L.md | 4f68d808712822068083207e943212fd908748fa18666577cc453619020dac99
C1453 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_FLOW_30L.txt | 551033bbd03dc977788f211898d04825860edbea4e8346c5f9c07fd00dd2ad47
C1454 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\zero_30l.py | 04ca54ba7681d456c60cf36173761671b01507769fecbc320caf6e4417a9119f
C1455 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\zero_30l.txt | 28e9e3e076a287d21289e86920ec5e8d62680eb2bf2c1aad8d31d5c9cbbab580
C1456 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\sources_30l.py | e20e40b4905ac2e74a56c11cab24229a9047fcaffa3801ad95d6efcab4b481ab
C1457 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\sources_30l.txt | b44914eb9ea94119c8fa46e2f9e378eb80918d16f7834032ed3077db730b94ec
C1458 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\schema_30l.py | 841900d1a4487af28e480f318c859acc840e9b7e03675a4908c94eb003b3d128
C1459 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\records\schema_30l.txt | 386fc7df2159fca5ab98d0f4cf32ae00ee37d0bd39f78cf78437a25252dbfd1a
C1460 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\assemble06_l.py | 773c069cce16c5bf933a12c81d44f888c10b63241d162461bb65324ab812192d
C1461 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\check_assembly_30l.py | 90141c3c74b2e756fb09014d4cd86186014de21644f38c5cf997d9de42d91203
C3322 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\BINDINGS_0607.in.json | 62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32
C6100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C6101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_VOLUME_ORDER_29J.txt | 5c67993fa75a14c38ccf133d303d67e98d26d2c5697839b6c9e444b12a961263
C6110 | sha | T5\cl_mainline_coord_resume_20261226\takeover\budget29j\desk29j.py | c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad
C6123 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29j\volume29j.py | aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f
C6129 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\entry29.py | f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8
C6732 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\receive_join_j.py | ca6199c03f8a3fbca8578bc888074235025036f31ef0683ae85b14978eac4c99
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8705 | sha | T5\cl1332_mtr_nuplan_118\exec\dev0607_gate26_pc01\prestart_admin_1228\admin_link.py | 0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649
C8864 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C8912 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\access_io.py | bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb
C9043 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\HANDOFF_P06_JOIN_30J.md | 9201c97146f986b70fcdd01644fc9fc9a3cef3f0db19ef49a798a25550ee2a82
C9044 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\step_q4\step_q7\py_30g\CLAIMS_HANDOFF_P06_JOIN_30J.txt | 1298e59d53d6b8051cd5f5b95ffb4bc743f9fd7535f886c5c9682dd23580fd3d
C9045 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\custodian_initial_30k.py | afd4fc3f74cc0fdc1675a4afc6d08b055c596f2d4de01c30fed94ac58466ae9a
C9072 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_ISSUE_PREP_30K.md | 3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8
C9073 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_ISSUE_PREP_30K.txt | 3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e
C9148 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\issue06_k.py | 66449bd99a0a12778a555e87099a6d586ed44a7bff3f68e7fc2d84c36801fb22
C9149 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CALL_ISSUE_30K.txt | a5efcd63b59aae27f7e8d1620cc3892a6531635f788db7da01eb6497173c3398
C9150 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\HANDOFF_ISSUE_30K.md | 0e8afbcf9788042f38b5a5c3bebebf21cd2adec37cf35910e41fdcf20e7ff12b
C9151 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\g\CLAIMS_HANDOFF_ISSUE_30K.txt | 986bb5fdb66c31b84c67276fd33c5ca2b8239191816f3df893152330431f73dc
```
