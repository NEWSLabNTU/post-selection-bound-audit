# 28K　科研（11）单格接线首次验收计划 [C2400][C2401]

Tier 1 - 部分列在旧归约后丢失，首颗顺序和门位会影响比较 [C1611][C1624][C2402][C2421]。
Action: none

## 1　第零步和新缺口 [C2400][C2401][C2402][C2403][C2405][C2422][C2433]

本单、28J 交接的两份回执末行、填后摘要和来文相符。原答要求能独立做的工程立即接续，与本岗条款相符。原稿已能从 Cell 归约，但 cells_g.py 第 212、215–236 行未在 aux 中传 NDPNet 的 N6_abstain，首颗定序和整批汇合有额外依赖。新件直接接核过的单格内存投影，不调旧入口，不从合并列倒推 [C1611][C1624][C2400][C2402][C2405][C2421][C2433][C2438]。

新件 cell_k.py，复用 28J 及 28I 的纯内存函数。只做新增列到现有函数。原轴、原计数、合法性与同集绑定由上游负责。例子均虚构，不调真实解码、不读研究材料、不接站。第 07 版及 v4 适用 [C1902][C1903][C2400][C2402][C2441][C2442]。

## 2　正向比较和单改反例 [C2441][C2442]

下表每行都用 cl1329_keyan11/aux_nd_28k/verify_k.py，脚本与原路径、完整 SHA-256 见 C2442。共同小例按 p、q、r、t 排列，四窗中后三窗可换，替换数依次为二、四、六，按原层切。三颗中间一颗未过，另外两颗的 q 增量一高一低。过关均值按窗为 S 的 0、6、9、0，N6 的 0、0、3、4，CG 的 0、1、2、3。基线逐窗非零。期望按原式手算。分解四项顺序是单 S、双开、单 N6、总差。层差顺序为 W2、W4、W1、S 减 CG。手例分数按原值精确比较，旧容差不变 [C1611][C1617][C1624][C1626][C1641][C1714][C1937][C1939][C2442]。

|性质与脚本 [C2442]|必须通过的手例与来源 [C2442]|单改一字段及预期拒因 [C2442]|
|---|---|---|
|A26 原同集投影 verify_k.py [C2442]|AutoBot 逆序行无动作位，按原同集条件投影，S 减 CG 共同、其余、组差为 2、5、负 3 [C1611][C1626][C2006][C2402]|首颗 q 替换数改零，eligibility [C2441][C2442]|
|A26 直接组 verify_k.py [C2442]|无计数时原掩码给同三项 2、5、负 3 [C1937][C2402]|首颗第二行键改为首行键，bijection [C2441][C2442]|
|A25 AutoBot verify_k.py [C2442]|无层和 CG，真位与代理，四项为 3/2、1/2、0、2 [C1611][C1617][C1714]|未过颗的 t 总量改零，ab-baseline [C2441][C2442]|
|A27 AutoBot verify_k.py [C2442]|按键对层，四项大减小为负 10、4、负 6、负 8 [C1611][C1641]|末颗 t 只改折，fold [C2441][C2442]|
|A25 NDPNet verify_k.py [C2442]|首颗原序，另两颗逆序，保留开而为零，双真位四项为 0、2、0、2 [C1611][C1617][C1714]|仅首颗 p 去 N6_abstain，partial-nact [C2441][C2442]|
|A27 NDPNet verify_k.py [C2442]|同一投影均无 N6 位，A25 留 per-window-flags，层率 missing，四项层差仍为负 10、4、负 6、负 8 [C1611][C1937][C2402]|首颗 q 只改 W2，nd-W [C2441][C2442]|
|A25 Wayformer verify_k.py [C2442]|原列位置两代理，四项为 3/2、3/2、负 1、2 [C1611][C1617][C1624]|未过颗 arms 去末列，wf-arm-shape [C2441][C2442]|
|A27 Wayformer verify_k.py [C2442]|按旧 CG 增量加 B 再扣 B，四项层差为负 10、4、负 6、负 8 [C1611][C1624][C1937]|只截首颗基线向量，wf-baseline-shape [C2441][C2442]|

## 3　前提文件与原输出 [C1903][C2400][C2442][C2443]

先由 gate_k.py 核本文，后用 python -B -X utf8 verify_k.py 单次执行。记录写 records/verify_k.txt，逐条列观察值与预期。核对脚本前后摘要不变，前提底单、破坏性扫描及自用编辑工具例外随正式交接。既有 28J 试验不重跑，实跑仍另核权限 [C1903][C2400][C2402][C2405][C2441][C2442][C2443]。

```claims
C1611 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C1617 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\B3_CROSSWALK_20261226.md | e5f9c68d0d85828d6aea0ae58a901362e712ba4895733a45105fcd1cb3d960e0
C1624 | sha | T5\cl1329_keyan11\four_tables_28g\cells_g.py | e4d8ebd57c316858b52968de4fd9bf9a4eaaba635e93252b419f673c1669b9c8
C1626 | sha | T5\cl1329_keyan11\four_tables_28g\old_g.py | 23dd39c0a8f1c9f1fa8e0c5c5e208c689691963c770135bc509a1f13ef9669ec
C1641 | sha | T5\cl1329_keyan11\aux_28i\aux_i.py | b4aad771745c648c6fbb386d8fd145bce77410f14ea8af315e5b3c130dfa608d
C1714 | sha | T5\cl1329_keyan11\aux_28i_key\aux_i_key.py | 125b82840ba47b5e19b8c41662f1c2d5951db21c70798c82970428a7d61e6dfd
C1902 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1903 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1937 | sha | T5\cl1329_keyan11\aux_nd_28j\cells_j.py | 8a01bf3f1f27059ad9cd60c35b520d67763ab5daf7e9cd01727ed2ce356b4825
C1939 | sha | T5\cl1329_keyan11\aux_nd_28j\reuse_j.py | 1c9395538b0e3777ae27cdc7b37aeaa62680154b0364e581a4d453aa150853a0
C2006 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C2400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_TO_EXECUTION_28K.md | 68965e22036ef95dd59f14bcb2d71d5ada4c5a29821b99f2dde7792032fee433
C2401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_TO_EXECUTION_28K.txt | ea3f11576b1ba08cc3ba825a4c79c79fdac76dad94534a85896c306bcd11f446
C2402 | sha | T5\cl1329_keyan11\aux_nd_28j\HANDOFF_AUX_J.md | e6d922ce71adf87c66e7320abb1881dc3cd505bc5895b4001591611b5491161f
C2403 | sha | T5\cl1329_keyan11\aux_nd_28j\CLAIMS_HANDOFF_AUX_J.txt | 3b75710c68dfb4638399eb5953ee19fea52725a2b6336638166e8a88d181b52f
C2405 | sha | T5\cl1329_keyan11\aux_nd_28k\records\zero_k.txt | 96e3fbf2ee29c6dac23b150a1eba255a8db5ae3b2c4e8795b3ddbfeda833096f
C2421 | sha | T5\cl1329_keyan11\aux_nd_28k\records\port_k.txt | d362ed051329b3043e5743a0e960df9184f127d3e652ea4d2c29c6925547323a
C2422 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_and_status_28k.json | 4a60ed2d7126775e83420448d1a28c6724e91efaf28a9a8d71249b4bec025adb
C2433 | sha | T5\cl1329_keyan11\aux_nd_28k\records\scope_k_e1.txt | abc027e5cd760d30a1932ad0c227ba58ce25f42be6a7874806ab820000e95bcb
C2438 | sha | T5\cl1329_keyan11\aux_nd_28k\records\legacy_k.txt | 0575e445e318d58cf9168321b821e44eb03b47916297e1a8e1259fbbfe95165d
C2441 | sha | T5\cl1329_keyan11\aux_nd_28k\cell_k.py | 3f559c49fd04d6a78706f9e90e926a779ba7b8c3fef506373038601ca86c0cea
C2442 | sha | T5\cl1329_keyan11\aux_nd_28k\verify_k.py | cf272f5059a19aac1626b061c27fda1004474d4d3b03ddfa70f186beb327c745
C2443 | sha | T5\cl1329_keyan11\aux_nd_28k\gate_k.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
```
