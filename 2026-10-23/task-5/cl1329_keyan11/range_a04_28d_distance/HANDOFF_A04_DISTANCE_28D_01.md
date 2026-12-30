# 科研（11）A04 距离分列增量交接 28D 续单 01 [C01][C02]

Tier 1 - 若混用末有效与锚帧、混用两列有效分母，会误述距离覆盖。用固定的新手例逐域复核并保留原程序 [C01][C47][C48][C628]。
Action: none

## 0　第零步及取代范围 [C01][C02][C41][C43]

派发正文、相邻回执、填时后摘要、末行 PASS、说明及第 07 版两技能和 v4 已核。上单原令及已交文证相符。原稿用固定原点统一了两列，续单依据主线总表（二）对 WOMD 的明确解释改为同帧定义，未见与本次理由相反的证据。前次合成只按原交接记既有范围，未开旧日志、未运行旧验收。乙不变 [C40][C41][C42][C43][C574][C575][C585][C600][C614][C615][C628][C1800]。

## 1　交接代码和定义 [C44][C45][C46]

并用 history_d1.py 和 summary_d1.py。records/distance_d1.diff 是相对原两件的完整差异，反向还原已核。只取代旧 WOMD 两列的算法，增加汇总定义。保留原池、资格、有效位、速度、非距离统计和汇总出口 [C42][C43][C44][C45][C46][C602][C603]。

- WOMD。原合法历史输入内，按有效掩码交集取同帧自车与非自车对象中心平面距离。nearest_last 只取锚时最小值，不回填早退对象。nearest_min 包含锚时，也保留早退对象在先前共同有效帧上的贡献。自车中断时不计该帧。没有有效对只令相应量缺失，窗口仍进覆盖数。原接口对全段没有任何历史的非法对象轨迹仍按上单报错，区别于合法对象与自车没有重叠有效帧 [C01][C45][C47][C48][C585][C628]。
- nuPlan 开发。仍取各对象末有效位置、各有效位置到固定锚原点的距离再跨对象取最小。汇总 distance_definition 明示各列所用定义、米及禁止直接跨集比较。两列各用自己的有效窗取分位和格点占比，分母为 0 则未定义。缺失不当 0 计 [C45][C46][C570][C576][C628]。

## 2　仅增量验收 [C47][C48][C50][C51][C54]

先固定六个新造例和手算预期，分列移动、先消失、锚时另有对象、自车中断、无可用对及锚时才最近等情形。计划文证通过后一次运行。原始输出 records/run_d1.txt 第 187–188 行两条 PASS，第 205、208 行核对进程和外层均实退 0。核前后新旧绑定程序摘要不变 [C47][C48][C49][C50][C51][C52][C53][C54]。

1. 五个 WOMD 和三个 nuPlan 开发标识都各自对照六组手算。WOMD 反例中，早退对象末距回填、忽略另一锚时对象、在自车缺帧时计算距离、历史不含锚点都被识别。只覆盖本机共享计算分支，模型名切换不能证明原域适配 [C47][C48][C54][C57]。
2. 六窗合成 WOMD 末距有效 3、历史最近有效 4，两者缺失各自保留。分位、固定格点、空分母与可换子集核符，反例覆盖混用分母、空值回填。按相同新输入，核先后输入不变，只从双方明确的 WOMD 分区去掉两列并单独核新增定义，剩余规范汇总字节完全相同。开发域只去新增说明，含两列距离的原汇总全部同字节。单改速度有效数或开发末距有效数均能识别。未做跨集数值比较 [C47][C48][C50][C54][C57]。

## 前提底单和破坏性命令扫描 [C55][C56][C57]

本轮 Codex 可见调用按原执行模板和实际调用顺序转录至 records/calls_d1.json，records/audit_d1.txt 是扫描原件。按本稿节号列前提、背景与工具，含新增件逐份摘要、两项通过记录和外调点。未覆盖解释器、既有绑定程序内部、动态执行及其他会话。扫描尾部手工补列 audit_d1.py 自身、原扫描输出、本交接、相邻文证及 records/gate_handoff_d1.txt，均按相同独占留证模板。无服务器命令。真实历史入口、有序支持、实际候选和逐格执行手续沿上单各自待核，非本机例的缺件。本轮不读实物、不做分层收益或原域模拟 [C01][C49][C55][C56][C57][C572][C614][C1800]。

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_DISTANCE_28D_01.md | bd4336b4092e134a61fb5512687f79da2f7a8b7f864d71959eeaf82218e3718b
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_DISTANCE_28D_01.txt | 8cf7dd912387ddc0e18156aaff4675508827da4fddba0b287a20fc7b5e382317
C40 | sha | T5\cl1329_keyan11\range_a04_28d_distance\start_d1.py | 4ec022ff1146400cb35251fa83cabb4d64486ccc086cc1e18c37f22acd5179f7
C41 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\start_d1.txt | eb23271b1ca8dc9f9a769391d6926f599613483ffb776b79fb898039957ca4fd
C42 | sha | T5\cl1329_keyan11\range_a04_28d_distance\derive_d1.py | 89508478afba6c64756df940733795fc39ba47a311c995e01e94bc9729c32c63
C43 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\derive_d1.txt | 8b0de59d7cacf3fdffa997f16564dfdae2723d44336821fc409f79b6337579bc
C44 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\distance_d1.diff | 2488bcca40738d7baa243294866d7e89f857bba1ec072ae1adc25b66899e9bd2
C45 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C46 | sha | T5\cl1329_keyan11\range_a04_28d_distance\summary_d1.py | 98e9885902d7df6bbf7d0fec255f0868638681ce3fc579445c189e7c22edbe36
C47 | sha | T5\cl1329_keyan11\range_a04_28d_distance\cases_d1.py | c3cc53b9716df7a857d7a8a8837573fda1d7af5d5d76fef802e3a5a8382f9d16
C48 | sha | T5\cl1329_keyan11\range_a04_28d_distance\verify_d1.py | 1daaf491c0d384ad4febf797996c1cce3502e872726f4f304e1f0a0dc32cf971
C49 | sha | T5\cl1329_keyan11\range_a04_28d_distance\gate_d1.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C570 | sha | T5\cl_mainline_range_table_20261224\NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md | 1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc
C572 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/owner_A04_diagnostic_28d.json | d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d
C574 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md | d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c
C575 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt | 5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3
C576 | sha | T5\cl162_policy_pipeline_code\code\cl162\features_v1.py | aed1535f657420decc03812d684b1d27409ce2040e59cfd8898ef72e62d91bb5
C585 | sha | T5\cl1329_keyan11\range_a04_28d\method28d.txt | dcd9d74e7461dc934841a57867ae1f111b90431dcd3e0d39d4a414052112b00e
C600 | sha | T5\cl1329_keyan11\range_a04_28d\PLAN_A04_28D.md | a59861b6c0dc74882764f3611bf553c7ff5bcd73a7c9ea081907d9815877fdc5
C602 | sha | T5\cl1329_keyan11\range_a04_28d\history28d.py | 03103cf2898edc3775238fed83ad4abed58282e128b2eca85310bd1c7357dc04
C603 | sha | T5\cl1329_keyan11\range_a04_28d\summary28d.py | 06cdbb97d8410f152819d544cc55ca18406de517c30dc75eca838006f108fa59
C614 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C615 | sha | T5\cl1329_keyan11\range_a04_28d\CLAIMS_HANDOFF_A04_28D.txt | 42220e862804ba81efec27c8c786d7fcf6c56010a4b2d2a2129f1a8b88542693
C628 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records/distance_question_reply_28d.json | a3b352a7857272eab940dbd6fcff495e54d83d3702fa54451ca90580829bf799
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C50 | sha | T5\cl1329_keyan11\range_a04_28d_distance\PLAN_A04_DISTANCE_28D_01.md | 4136b109cbdffc6af1e95a20df2fe30f8319673ac20fda6ffd7a7cf3bb4dc9d0
C51 | sha | T5\cl1329_keyan11\range_a04_28d_distance\CLAIMS_PLAN_A04_DISTANCE_28D_01.txt | 785ef853bcf922051485c337259f3fd959e3db2fb4b242182511d2127aa88590
C52 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\gate_plan_d1.txt | f9aedcad590e316ab3ae461ea2398f9d9d1fa51d7ac658bf5755116586efcabc
C53 | sha | T5\cl1329_keyan11\range_a04_28d_distance\run_d1.py | e3c48c15c7f3c4c1eb1bb1bbcd28aced096b66c9d681a81708507f7644021dde
C54 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\run_d1.txt | 06e8698d8c2a622cd3916f1229f08c2f19b55228dfc447811bf53b2797f47582
C55 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\calls_d1.json | 00f47479ecd6f912b500c677dc42d5ac8846e38c5571debea8641137a9c67462
C56 | sha | T5\cl1329_keyan11\range_a04_28d_distance\audit_d1.py | 5110829dfda3edc3582197822019ba8124aae10b4304a8077723073045d8633d
C57 | sha | T5\cl1329_keyan11\range_a04_28d_distance\records\audit_d1.txt | fed09dc1af7135be3486e90a491a4fd310535ceacc4c3b275789628941be7d8c
```
