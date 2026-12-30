# WOMD 两格 A04 原域调用及三格汇总收件 [C9000][C9001]
Tier 1 - 本机普通程序和行政交接，原保护级保留，原域实发由统筹逐格签发 [C9000][C7012]。
Action: none

## R1 第零步与可以接收的现成量 [C9000][C9001][C9003]
本岗只办第二项，派单、相邻回执尾行、填时摘要、两技能第七版与核对纪律已核，本机文证和程序未见与派发理由相冲突的原证 [C9000][C9001][C9003][C7012][C7013]。
第 12762 号原附表已存，表一有本格对象和速度交叉计数，原一次打印只交指定两方，未授权本次重取、重印或打开混合附表 [C9012][C9013][C9024][C9025][C9026][C9027][C9000]。
本岗已持交接未附两格独立签收的表一投影、完整基表或增量，故现交可以直接接收的程序，未填研究数或把完整基表的缺口记为仅欠增量 [C8888][C8896][C8897][C9000][C9005]。

## R2 原保管进程直接调用 [C9053][C9054][C9065]
每格在本格解包根目录，由已获权的原保管进程按 READ_30G.tsv 取一行执行，原软件清单和包摘要逐格列于表中，两个包彼此独立 [C9052][C9053][C9054][C9062][C9065][C9073]。
有独立签收的本格隔离表一时，AutoBot 用 A04_ab_30G.zip 和下列第一条调用，NDPNet 用 A04_nd_30G.zip 和第二条调用，每格各自只传本格对象 [C9053][C9054][C9065][C9073]。

```python
from runpy import run_path
result, accepted = run_path('cl1329_keyan11/aux_30g/request_ab_g.py')['receive'](target, source, proof, offers, table1=one)
result, accepted = run_path('cl1329_keyan11/aux_30g/request_nd_g.py')['receive'](target, source, proof, offers, table1=one)
```

target、source、proof 和逐项 offers 由独立原证给出，核同格、同批、主视图、原序、全窗、截断前去自车全池、历史范围和锚速出处，资格另核完整合法对，禁止从表值或边际相等倒填 [C8524][C8530][C8531][C8532][C8548][C9053][C9054]。
one 只含 objects、status、speed_mps 三个表头和 models 下该模型，按证据取对应向量，不收共同交集或十层表 [C9014][C9016][C9028][C8524][C9053][C9054]。
若只有已选出的逻辑值、基表或增量，用表中第二种调用，原返回已独立获准且仍有缺项时才使用第三种调用，在同一进程交 original 与 intake，同一字段不二取，未持有的可选参数省略，缺完整基表不得只做增量 [C9065][C8548][C8511][C8530][C9053][C9054]。
AutoBot 使用 F0，需原场景到窗映射、选中与槽外集合、原合法有向对和可换校对，NDPNet 使用 F0-29，需原折序、槽内去唯一自车、槽外集合和完整替换对，已有资格位仅校对，细目逐格列在表中 [C8543][C8531][C8548][C9065]。
A32 的六档对象数按全窗、可换、不可换、未知四态各接一组速度向量，每组保留三档速度和缺速，大于 31 的父档不能与三个子档重复相加 [C9014][C8523][C8524][C8531]。
原证齐时上限每格 24 组，单缺合法资格凭据只接六个全窗组，单缺锚速来源则不接这些向量，仍缺的 120 组历史等字段不能由边际推得，均按原接口标缺 [C8530][C8531][C9062]。
以上个数是字段覆盖与人工验收口径，实际接收须核 result 的待核与缺项，accepted 仅供同一受托域内保管，入口无外发和另读实件功能 [C9053][C9054][C9062][C9000]。

## R3 原三格终收范围和缺列 [C9000][C9034]
三格均仅交原行政出处，第 12808、12814、12815 号各自终收，受限汇总只在原保护域，未获新的研究值接收权，行政终收不能证明每列有值、分母成立或区间有效 [C9018][C9019][C9020][C9021][C9022][C9023][C9035][C9036][C9037][C9038][C9039][C9040]。
- NDPNet 第 12808 号原交接第 22、26 行，A25 对 N6、A27，原生 H 缺列，均值比和配对带留缺，A26 不在该格原批 [C9018][C9035][C8706][C9030][C9056]。
- AutoBot 第 12814 号原交接第 6、20 行，A25 对 N6、A27，同流具备所需列时按 H_top1 接可换窗均值比与同抽配对带，A26 缺原同集证明，不补用身份表 [C9020][C9037][C9041][C9030][C9056]。
- Wayformer 第 12815 号原交接第 23、27 行，A25 对 N6、A27 及原同流 H 的均值比和同抽配对带，A26 和速度分层均不在本格原批 [C9022][C9039][C9042][C9043][C9030][C9034]。
原比值均沿可换窗上 S 减 CG 的均值与原生菜单事后上界均值之比，原抽 95% 配对带，禁止为缺项重算或新开流 [C9010][C9034][C9035][C9037][C9039]。
A03、A05、A09、A10、A11 只核本岗原有归口表第 45、47、51 至 53 行和已持回件，未见新增同号独立回执，沿十二月三十日结束时仍缺即记未查到并停止，不另查 [C8285][C9010][C9000][C9005][C9034][C9056]。

## R4 验收计划和前提文件 [C9059][C9060][C9074]
本机增量依先定计划，原脚本 verify30g.py、计划回执和原输出 records/verify30g.txt 随附，两个包各含入口和十件依赖，独立进程用人工投影逐格核 72 项、均退出零，最小表六行逐行核包和调用语法，未重跑旧业务 [C9058][C9059][C9060][C9061][C9062][C9065][C9073]。
Codex 本会话原取页两页，第 1 至 47 项含 35 条命令和 12 次文件新增，原件 records/session_g.json、扫描 audit_g.py 和 records/audit_g.txt 随附，未检出破坏性、外联、非零及未映射项 [C3479][C9071][C9072][C9073]。
逐行前提、背景和工具见 records/premises_g.tsv 共 128 行，截点后另记取页后核、快照、审计、本交接与绑定文证工具及回执，交叉主线另存，不纳入本件业务范围，无本次服务器命令 [C9073][C9074][C9057][C3295][C3296][C9000]。

```claims
C3295 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C3296 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C3479 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\pages_j.js | ce062d64553d196601fd1d8e482a0edc04ab4e174a18e28f71d366787d8c791d
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8285 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\AUX_QUEUE_29Q8.tsv | c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d
C8511 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3
C8523 | sha | T5\cl1329_keyan11\range_a04_28e\counts_e.py | b6584bf999b740a9bc4f8974433717b5b0ac22f97b1dffdd89400605c69adabb
C8524 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C8530 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C8531 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C8532 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_HANDOFF_ROUTE_H.txt | b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c
C8543 | sha | T5\cl1329_keyan11\range_a04_28h\adapt_h.py | 1694b8566fda7dbf14e332a495cb9397dcc681945098aa8abecc73971bb3a206
C8548 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298
C8706 | sha | T5\cl1329_keyan11\aux_29l_site\site_nd_v2.py | 2bd922c8dde0dc2af86d9ff6d24bfb37742456415c5a72a24eb477cfa74b4eb0
C8888 | sha | T5\cl1329_keyan11\direct_30e\records\a04_held_e.tsv | b971cc7bb6c31a5b624cf103d04a63e6d5e0ee39003ed06aab9d4521f9c2f5ca
C8896 | sha | T5\cl1329_keyan11\direct_30e\HANDOFF_E.md | 162a05b09d2e749209da34912a685097b6d5a418ca00804fcb9cf46831065a44
C8897 | sha | T5\cl1329_keyan11\direct_30e\CLAIMS_HANDOFF_E.txt | b5e1ec3d1893b5cba281c6cf86767bf31618d81619944ac4169cf6b852fb1dbe
C9000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2
C9001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PRODUCE_30G.txt | 2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008
C9003 | sha | T5\cl1329_keyan11\aux_30g\records\zero_g.txt | e866823826c1881e910b3d1a7354691c201537866aa8d0e5010f0b2b7e3cedea
C9005 | sha | T5\cl1329_keyan11\aux_30g\records\sources_g.txt | bcad47a6d5650bc400f0be496f2f92b1ea69ebdedcab2f5155892a1a25fd5712
C9010 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C9012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C9013 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt | 6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c
C9014 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C9016 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C9018 | sha | T5\cl1329_keyan11\aux_29l_site\records\HANDOFF_ND01.md | 1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d
C9019 | sha | T5\cl1329_keyan11\aux_29l_site\records\CLAIMS_HANDOFF_ND01.txt | 3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10
C9020 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_AB01_29M.md | 73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8
C9021 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_AB01_29M.txt | c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006
C9022 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_WF01_29M.md | 4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd
C9023 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_WF01_29M.txt | fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955
C9024 | sha | T5\cl1329_keyan11\four_tables_28g\records\HANDOFF_W28G_RESUME01.md | 95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f
C9025 | sha | T5\cl1329_keyan11\four_tables_28g\records\CLAIMS_HANDOFF_W28G_RESUME01.txt | 23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53
C9026 | sha | T5\cl1329_keyan11\four_tables_28g_print\records\HANDOFF_PRINT_ONCE.md | a53709830ccfb915e986960707e177a4ff956171f4ba66006f742f97a1d98792
C9027 | sha | T5\cl1329_keyan11\four_tables_28g_print\records\CLAIMS_HANDOFF_PRINT_ONCE.txt | eaacdc5441a54aa44b222fcc68ee6c8f5ef8d185237916b5a704cd14e96920ab
C9028 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C9030 | sha | T5\cl1329_keyan11\aux_29l\entry29l.py | fbbb897f5dd741dbe5716b3ae1bfd7f833d9787ec6a1371b3072a0c163bbc55a
C9034 | sha | T5\cl1329_keyan11\aux_30g\records\authority_g.txt | 1f2d7f45970be38416fd6388ba6b226c149bcf36b73b30c87ab7f62456359fa8
C9035 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_NDP_A25_A27_29L_r5.md | 3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51
C9036 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt | 1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6
C9037 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_AB_AUX_29M_r3.md | 690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232
C9038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_EXECUTE_AB_AUX_29M_r3.txt | 16f27ffedaa39e6a0bf7b3f9127f2b6e333bffb995944c36171272f22a06b713
C9039 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_WF_AUX_29M.md | 9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e
C9040 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_EXECUTE_WF_AUX_29M.txt | 09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e
C9041 | sha | T5\cl436_womd_reader_implementation\s12\records\aux_29l_envelope\site_ab.py | 22e603e4e037ad7ee98e054d83aaa9bd96abce74a4f86d695a3da1e8cd006f50
C9042 | sha | T5\cl1328_wf_origin\aux_29l_envelope\site_wf01.py | 1de067d9a45b60fc680cc9f8c3720bbba7daa48ebabab7f7681f1812287f0303
C9043 | sha | T5\cl1328_wf_origin\aux_29l\site_only\wf_site_l.py | 5ba2a6f2fe33ebab2c5c97909bfec1ff220b8709ab43d94fa259f96c66843008
C9052 | sha | T5\cl1329_keyan11\aux_30g\records\lock_g.txt | c9047e8a25b75bcda983f35a2a685013654c7af255f65e8a5817a9a1f6bd6d89
C9053 | sha | T5\cl1329_keyan11\aux_30g\request_ab_g.py | fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84
C9054 | sha | T5\cl1329_keyan11\aux_30g\request_nd_g.py | 00174cb57b77100dde3c7ae078a802110b43f0e370a5152506207c45e8ae2149
C9056 | sha | T5\cl1329_keyan11\aux_30g\records\coverage_g.txt | a4143943b955b20bf43f0a32c2ce5589a2d146843a46e886be1a3f251bea3e28
C9057 | sha | T5\cl1329_keyan11\aux_30g\gate_r.py | 1518e0ca00807c1f7ada975240041ebece076de09ee8f80085eeb05cec7f5a89
C9058 | sha | T5\cl1329_keyan11\aux_30g\verify30g.py | 11daa027eeb92960d1d760c6391a03ac24f636f76ee2b98b5b0fe00292e5b0b9
C9059 | sha | T5\cl1329_keyan11\aux_30g\PLAN_30G.md | 55136cca456a811ebe3f27651a07ae6ba122c95abefa7abe0df02a21a12fca25
C9060 | sha | T5\cl1329_keyan11\aux_30g\CLAIMS_PLAN_30G.txt | 877b7fb8e820f87340ebcd0a0c19fe02b2142409b8cd43b029e1acda07887adf
C9061 | sha | T5\cl1329_keyan11\aux_30g\records\gate_plan_g.txt | 5caf5e1578c51fbc520e577e78cf350deddf6e260aaada26462dc0b5f4dcf7eb
C9062 | sha | T5\cl1329_keyan11\aux_30g\records\verify30g.txt | 5bddb2470d8a7e2d0666988ac60df5ecba56676ea2526c94cd2268d76b0a10a1
C9065 | sha | T5\cl1329_keyan11\aux_30g\READ_30G.tsv | 27e94954c99abe2b6dec62f7c5a516e5e4657e94dcadb24062d5a35bf7a86dad
C9071 | sha | T5\cl1329_keyan11\aux_30g\records\session_g.json | 598afb5b9c4fca38116328b41f86c5301c04fbf0a7fdc072b3a650bb49cf6bfe
C9072 | sha | T5\cl1329_keyan11\aux_30g\audit_g.py | 5cbf7d622ba1755045f8ef16b70f6e4f29ad0059aaf6c5e388298189dabcdfac
C9073 | sha | T5\cl1329_keyan11\aux_30g\records\audit_g.txt | f65297eeb1552115961cb67ab0df31bbf60afe659f0418cb0c3c4bb1620c13da
C9074 | sha | T5\cl1329_keyan11\aux_30g\records\premises_g.tsv | 715f7566f211f5c8044ee6db155efaffa2cb16c2a2913afb93d8122734d5d494
```
