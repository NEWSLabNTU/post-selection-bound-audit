# A04 两格原调用增量验收 30G [C9000][C9001]
Tier 1 - 本机工程验收，仅向统筹交行政记录和普通程序 [C9000][C7012]。
Action: none

## 第零步与边界 [C9000][C9001][C9003]
仅办第二项，派单、填后摘要、相邻回执末行和双技能第七版核符，原路由允许分格复用已有投影，未见与本件理由冲突的具体证据 [C9000][C9001][C9003][C7012][C7013][C8531][C8532]。
沿表一原写端及共同程序，程序只在原保管进程接已经独立核定的同格投影，验收仅用自造计数，不接站，不取实件或重跑已验程序的旧用例 [C9014][C8524][C8548][C9052][C9053][C9054][C9000]。

## 验收计划 [C9058][C7012]
下列各行均用本目录 verify30g.py，脚本及两入口的逐件 SHA-256 见末栏证据，原输出定在 records/verify30g.txt，运行前锁定本文 [C9058][C9053][C9054][C7012]。
- 包内只装本格入口及十件锁定依赖，原相对位置、顺序和字节逐件相同，各格独立进程装载，清单多一个文件名须不匹配 [C9058][C9052][C8548][C8511]。
- 本格主视图同序可接，单换目标模型或原序标识分别拒作 cell 或 source-scope [C9058][C9053][C9054][C8524][C8548]。
- 本格四键投影可接，单加共同表拒作 table-only，单换模型键拒作 single-model，三根表轴各单独倒序须按对应表头拒收 [C9058][C9053][C9054][C9014]。
- 六档四态共二十四组与预存逻辑投影逐组相等，历史仍缺一百二十组，单撤投影则二十四组均待核，单撤一条签收只能留二十三组 [C9058][C8524][C8530][C9014]。
- 满证接二十四组，单撤资格只接六个全窗组，单撤锚速来源不接任何计数 [C9058][C8524][C8530]。
- 整数计数按细档合回父档，四态逐档闭合，单改布尔、父档一个数或第一档全窗一个数分别拒作 window-count、children 或 status-split [C9058][C9014][C8530]。
- 已投影字典与原表投影两种单路均可接，单加同名重复值拒作 one-projection，单加未配独立合同的输入拒作 independent-contract [C9058][C9053][C9054][C8548]。

## 前提文件 [C9003][C9052][C9058]
零步原输出、同格软件版本、验收程序列入本件前提，采集与扫描随本轮交接附，记录范围仅本会话本机操作 [C9003][C9052][C9058][C7012]。

```claims
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C8511 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\bridge_q5.py | 7cf7d4777c28f25a28c0b111eeea27ac6bf22680d17d43355093043df948fad3
C8524 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C8530 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\check_cell_q.py | 120ae3060f65f40ff349d9ee3589ce802cb2e0f3f8c03ad17ac359956429afc1
C8531 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C8532 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_HANDOFF_ROUTE_H.txt | b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c
C8548 | sha | T5\cl_supp04_paired_futures_20261229\next_n\step_p\step_q\repair_1\step_q4\step_q5\step_q7\bind_q7.py | fef8a907d03e51ee61a4299891c77f603e5d85fc422861e83160c2c43dd72298
C9000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\AUX_PRODUCE_30G.md | 5d172ca573dbc1c7c14170ffbf7a356df3fed799c2f9ec563368c926419157d2
C9001 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_AUX_PRODUCE_30G.txt | 2a5df3c665901e83827e9af412ed010c97eed5dc6beb7fed3c61b53d155bf008
C9003 | sha | T5\cl1329_keyan11\aux_30g\records\zero_g.txt | e866823826c1881e910b3d1a7354691c201537866aa8d0e5010f0b2b7e3cedea
C9014 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C9052 | sha | T5\cl1329_keyan11\aux_30g\records\lock_g.txt | c9047e8a25b75bcda983f35a2a685013654c7af255f65e8a5817a9a1f6bd6d89
C9053 | sha | T5\cl1329_keyan11\aux_30g\request_ab_g.py | fadd6c13ecf0049648b611ef490108b6e20ad789514f22bbd6a7fbe83fd0be84
C9054 | sha | T5\cl1329_keyan11\aux_30g\request_nd_g.py | 00174cb57b77100dde3c7ae078a802110b43f0e370a5152506207c45e8ae2149
C9058 | sha | T5\cl1329_keyan11\aux_30g\verify30g.py | 11daa027eeb92960d1d760c6391a03ac24f636f76ee2b98b5b0fe00292e5b0b9
```
