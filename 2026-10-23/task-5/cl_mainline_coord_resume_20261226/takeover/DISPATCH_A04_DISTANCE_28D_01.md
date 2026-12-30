# 28D 续单 01　仅分开两套历史距离 [C13][C574][C628]

Tier 1 - 原点距离与两车同帧距离可能给出不同的有效窗和占比。保留先前全部程序与合成输出，独立核新增分支 [C570][C585][C606][C628]。
Action: none
台北 2026-12-28 12:46。负责人指向主线总表（二），已核原问与原答，沿其明确解释交科研（11）。沿两技能第 07 版与核对纪律 v4。先核第零步，只用 T5 下本单与上单点名的本机文证和共用程序，另建 cl1329_keyan11/range_a04_28d_distance。只接本项，完成后回本统筹 [C13][C27][C574][C575][C614][C615][C628][C1800]。

上单合成版以自车锚点为固定原点，适用于 nuPlan 开发集。按主线总表（二）的解释，本单另版取代其用于 WOMD 距离两列的做法，五模型通用。不改旧输入、手例、期望值、出域限制和其他定义，不改变乙排程。只用全新手造微型例和本机内存接口，不开实物、旧日志、服务器、留出、标签或权限，不重跑原验收 [C570][C572][C574][C585][C600][C602][C603][C604][C606][C614][C628]。

1. WOMD 只在双方同时有效的时刻取中心平面距离。末距只看锚时，历史最近看含锚点的全部历史，分别跨非自车对象取最小。nuPlan 开发保持每个对象到固定原点的末有效与最小再跨对象取小，必须能区分。汇总明确标示定义与单位，不能跨集比这两列 [C570][C576][C585][C628]。
2. 两项逐项统计。无有效对时保留该窗在总覆盖，计该项缺失，不进其分位或格点占比分母。分母零则未定义。至少覆盖移动自车、对象先消失、自车中断、锚时有别的对象、全无可用对，检出错误回填和混算分母。对象原池、资格、速度、其他汇总和逐窗禁止出域均保持。用同一新样本对新旧纯计算结果剔除允许变动的列与口径说明后精确核，其余尤其开发集距离必须同值。不得以不同程序自洽替代手算 [C572][C574][C600][C602][C603][C628]。

先独立写定小例、正反例和验收脚本摘要再运行。只交本机差异、计划、输出、前提扫描、交接说明和相邻回执。拒绝按原纪律，不得扩大试验。上单合成证据单列，真实原域手续仍各自待核 [C13][C574][C614][C628][C1800]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C576 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C600 | sha | T5\cl1329_keyan11\range_a04_28d\PLAN_A04_28D.md | a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5
C602 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C603 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C604 | sha | T5\cl1329_keyan11\range_a04_28d\verify28d.py | 357c703ffa2ec8ac4247c4313c613bbb7172231ee5ccb8c30646c1a36a66f0b1
C606 | sha | T5\cl1329_keyan11\range_a04_28d\records\run28d.txt | 3c96d65f6c222d3858d4cb42ed96f6cf00ec53fc95bb6e9823e1efa79872c48a
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C615 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/distance_question_reply_28d.json | a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
