# 28H 增量验收计划　Wayformer WOMD 表一字段 [C1400][C1401]

Tier 1 - 把公共速度层当作本格速度层会越过原判据。只验分格计数投影和凭据路由 [C1400][C1410]。
Action: none

## 1　第零步 [C1400][C1401][C1412][C1413]

本令、前令、共用交接和 Wayformer 交接均核相邻回执、填时后摘要及末行 PASS。共用端第 126–127 行未给此格表一入口，另岗适配第 123–157 行只给内存三件，表一第 131–133 行分模型与公共两路。与派单判断一致。旧停点和条件四不变 [C1400][C1401][C1402][C1403][C1404][C1405][C1406][C1407][C1408][C1409][C1410][C1413]。

## 2　验收计划 [C1400][C1414][C1415]

各行共用 cl1329_keyan11/range_a04_28h_wf/verify_wh.py，SHA-256 b06d6f4861199aa572fb00fdbd68c1bb8b09a08065523ab3c4bb0484929148b1 [C1415]。在 T5 用 python -IB -X utf8 -u cl1329_keyan11/range_a04_28h_wf/run_wh.py 核程序和本计划前后摘要并调用该脚本一次。范围只到 wf_route.select 的新路由及其与原选择器的重合判定。仅用符号和凭据位，未接原适配流、四表或任何旧验收 [C1400][C1408][C1414][C1415]。

|性质与出处 [C1400]|手例及预期 [C1415]|各单改一处的反例与预期 [C1415]|核对件和摘要 [C1415]|
|---|---|---|---|
|本格字段 [C1408][C1410]|手列六个对象档与四种状态，逐项核 24 个分格向量且不推定近静止、动态、距离或速度全指标|仅换模型、域、其他格路径或把父档索引改为子档均拒|[C1415]|
|独立凭据 [C1400][C1406][C1409]|同批主视图、原序全窗、完整池、历史、资格、速度与缺失同口径且独立签收才作候选|上述凭据逐一撤下各仅待核。单改批次、序、池或视图的符号为相反证据则拒|[C1415]|
|公共项隔离 [C1400][C1410]|只接本格原锚速三档含独立缺失位|单换公共交集、十层、本格层号、速度定义或删缺速位各拒|[C1415]|
|资格三态 [C1409][C1410]|未知向量只进 unknown|仅将路径、位置或定义之一换成 no 各拒|[C1415]|
|同一字段只取一次 [C1404][C1408]|同绑定重合保留已签原粗档、原补列或原细档。倒序及重复投影不增项|单改投影绑定使其与另投影或原项冲突均拒。单撤签收不得抢占有效项|[C1415]|

## 3　前提与命令扫描 [C1411][C1412][C1413][C1417]

前两节的行政和普通程序前提、行号见 records/zero_wh.txt。新件限本机本目录，沿用第六版文证工具。Codex 本回合扫描、逐项底单和原输出随正式交接附上。不接站，不增实物权限 [C1400][C1411][C1413][C1416][C1417]。

```claims
C1400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A04_WF_REUSE_CHECK_28H.md | 939060db4a485286a4241ec54a93eb88ca79cc7aba351748e720f4d2881fcc18
C1401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A04_WF_REUSE_CHECK_28H.txt | 14b33fa2729e99e6bd2da1c162c7f305356acfc24f86a792f4473003fe31b50a
C1402 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C1403 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C1404 | sha | T5\cl1329_keyan11\range_a04_28h\HANDOFF_ROUTE_H.md | d6bc845d581aa0f1d27cb1f34ea0d67de1df259ffb5e484cad79e1c2a9b86a7e
C1405 | sha | T5\cl1329_keyan11\range_a04_28h\CLAIMS_HANDOFF_ROUTE_H.txt | b7cd74a498c106ae5bd4befc182a8512c9fa19dcb1eb24c544d941038ef9ca3c
C1406 | sha | T5\cl1328_wf_origin\range_a04_28h\HANDOFF_A04_WF_WOMD_28H.md | bcf4dc21e69972436c452e7f8f5ade136849515c4213d800c3f41252e9f0bd0b
C1407 | sha | T5\cl1328_wf_origin\range_a04_28h\CLAIMS_HANDOFF_A04_WF_WOMD_28H.txt | b087b805256f6a842501a7e54a4f72ca1602091e99f11da47c639884e68d5f12
C1408 | sha | T5\cl1329_keyan11\range_a04_28h\route_h.py | 88d6c73a3fab49c8340af564be1e80764899bea2de9736d58f336bc3659d9e44
C1409 | sha | T5\cl1328_wf_origin\range_a04_28h\wf_a04_28h.py | 4cdf17be269ff2457666b994b8e5a7ca7834b8198acef014954156e3931b6526
C1410 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C1411 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1412 | sha | T5\cl1329_keyan11\range_a04_28h_wf\zero_wh.py | 98b1accd61199e2a6ed11173fb24b9d3698dee92f2564a9ec1d1600dd2ecbd01
C1413 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\zero_wh.txt | f9702324c0421dcb4d3cbe6804dbc22ff8af49a0947a2ee63e6af4a0cbe6c158
C1414 | sha | T5\cl1329_keyan11\range_a04_28h_wf\wf_route.py | bd6984a4bfd0243e8d30032fd291c91f36fd2fd6f8004287946a9ea5532ee15d
C1415 | sha | T5\cl1329_keyan11\range_a04_28h_wf\verify_wh.py | b06d6f4861199aa572fb00fdbd68c1bb8b09a08065523ab3c4bb0484929148b1
C1416 | sha | T5\cl1329_keyan11\range_a04_28h_wf\gate_h.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1417 | sha | T5\cl1329_keyan11\range_a04_28h_wf\pages_wh.js | 304df5cc0f9f9134ba0495dc2b8b23c28fdd6a0f2a844ba727da567fb08f0c51
```
