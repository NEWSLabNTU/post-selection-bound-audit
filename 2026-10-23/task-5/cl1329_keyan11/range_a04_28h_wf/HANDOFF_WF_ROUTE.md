# 28H 补交　Wayformer WOMD 表一字段 [C1400][C1401]

Tier 1 - 错用公共层号会混淆本格速度口径。只接本格计数字段候选，实物复用待证 [C1400][C1406][C1410]。
Action: none

## 1　第零步和选择结论 [C1400][C1412][C1413]

本单、原单和两岗交接均已核相邻回执、填时后摘要及末行 PASS。原共用 route_h.py 第 110–127 行仅给前两格登记表一。Wayformer 交接第 28–30 行保留独立来源和接回条件。两者分工与派单一致。只新增 wf_route.py，不改原件、原验收或条件四 [C1400][C1401][C1402][C1403][C1404][C1405][C1406][C1407][C1408][C1413][C1414]。

**可列候选，实际待核。** extensions.py 第 41–58、112–136、193–200 行的 table1.models.Wayformer 以截断前非自车池分六行，顺序为 ≤14、15–31、>31、32–44、45–64、≥65。每行的 all、eligible、no、unknown 各给一个以窗计的锚速向量，单位 m/s，依次 [0,0.5)、[0.5,5)、[5,∞)、缺失。父子不相加。对应原粗档全窗和可换、粗档否和未知补列、三细档四态 [C1404][C1408][C1410][C1413]。

- 原表程序第 44–48、68–110 行按键对齐并检查池集合。wf_a04_28h.py 第 40–54、90–94、97–120、123–157 行保留场景原序、非自车全池、独立锚速和实际合法对。须由原岗证明同批、全窗原序、同池、主视图、纯历史、真实资格、原锚速来源和缺失规则一致并独立签收。未知仍为未知。公共锚速分档不证明本格锚速来源，common 与公共十层均不可接，不能恢复本格自身速度层 [C1400][C1406][C1409][C1410][C1413]。
- 新接口 wf_route.select(target, proof, native, projected) 第 14–61 行，按 verify_wh.py 引入原共用类型。native 沿原两路，projected 只接带轴序、同批、同锚和缺失同义凭据的 Projection。凭据不足归 pending，位置或含义冲突拒绝，同签同字段只选一次，已签原项优先。无真实映射或读取权 [C1408][C1414][C1415][C1425]。

## 2　增量验收 [C1418][C1419][C1420]

计划先过文证，仅一次新手例。records/run_wh.txt 第 15–40 行逐核 24 个虚构投影及其边界，第 41–56 行拒错格、公共层混接、未知冒否、缺速位丢失及父子错位，第 57–74 行核缺证待核，第 75–83 行核去重、冲突和优先级。第 96、99 行实退均为 0，程序及计划前后摘要一致。未跑旧验收，未开四表或实物 [C1414][C1415][C1418][C1419][C1420][C1421][C1422][C1425]。

## 3　前提、扫描和自用工具首错 [C1411][C1417][C1423][C1424][C1425]

Codex 本回合至验收后取页，底单 records/session_wh.json，逐项前提与节号、工具及扫描原文 records/audit_wh.txt。19 条命令、7 项文件变更。未命中破坏、直连或站点请求。旧清点停项保留。无应补的服务器观测 [C1400][C1417][C1423][C1424][C1425]。

快照后手补工具。自用摘录表达式末尾多一个右括号，扫描尚未启动即解析报错。首式及原报错转录见 excerpt_wh_first.js、excerpt_wh_first.txt，原值诊断见 raw_excerpt_wh.txt。按纪律 E 先记原因及逐行差异 excerpt_wh_reason.diff，另存 excerpt_wh_e1.js，只去该括号。原扫描、预期、底单均不变，修正调用一次，首次扫描 PASS，前后摘要同一。另补分页后核、底单保存、诊断和扫描、本文、gate_h.py 及相邻回执和 records/gate_handoff_wh.txt [C1411][C1416][C1423][C1424][C1425][C1426][C1427][C1428][C1429][C1430][C1431][C1432]。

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
C1418 | sha | T5\cl1329_keyan11\range_a04_28h_wf\PLAN_WF_ROUTE.md | 7ff1eb8d25e6f4dac6fa6716c2ad4ff43efa1d0bb0692a245479000a8c91cab4
C1419 | sha | T5\cl1329_keyan11\range_a04_28h_wf\CLAIMS_PLAN_WF_ROUTE.txt | f20f3efa70820831c67cef34c63e296157de56ed499dd2b3009e00eaf4aadf80
C1420 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\gate_plan_wh.txt | 87995b95d0abf27a5571101188eb5a12856018465455c057a0b93086914163f0
C1421 | sha | T5\cl1329_keyan11\range_a04_28h_wf\run_wh.py | cd70edb2774cbd580c806dd9cd691ccd6dcc04cf3616d4c96a4153237c31fde2
C1422 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\run_wh.txt | 4cf95427e78dbe19a2de78fd8cc3ffabf53b2ed19639cff5042229b3e5049aa2
C1423 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\session_wh.json | 16b19a7bfa9d0ae49f8df7abeb47bf86dd4fbcb3b87b87f7f85c390743d74015
C1424 | sha | T5\cl1329_keyan11\range_a04_28h_wf\audit_wh.py | f0e988fb96dd8d0edf4aae12194c08bb9e203d7434ad291685a82b479588d000
C1425 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\audit_wh.txt | 24504b297042c0cd1671a4170a458cb8bed437f2a89bb10aeb6df6e2b65f978f
C1426 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\excerpt_wh_first.js | da528dc2d0752ed7055fa114038f9a8519d1f2ee6d0cb93bf591fee2e1d860b9
C1427 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\excerpt_wh_first.txt | f080dee1ca118012d4b47b8738f85073a5eb961bfdc7ce9f1ebed2b5d009e236
C1428 | sha | T5\cl1329_keyan11\range_a04_28h_wf\raw_excerpt_wh.py | 89399d513b484fbd549693cc5c0b9507d0c2b96146dd5d7a9f9594310b362226
C1429 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\raw_excerpt_wh.txt | 30eac3e4d70327da2d9dff1511ad4477c237dc065e15ee4d6be4f824d47890e9
C1430 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\excerpt_wh_reason.diff | 9f20189d9cf78b1b911bf3c9b49debf45ccc283d718d9375121200d7b1accc48
C1431 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\excerpt_wh_e1.js | c57226d81af6e874fb00bf9575cc0841d6c88f8f737167af168b7c962c779be2
C1432 | sha | T5\cl1329_keyan11\range_a04_28h_wf\records\excerpt_wh_control.txt | f844285f885d0baafdc5eee98f8fdd4783b81a48145892e9640e092153126be8
```
