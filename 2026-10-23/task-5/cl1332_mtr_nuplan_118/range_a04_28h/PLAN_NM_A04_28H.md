# NM 28H　MTR nuPlan 开发集虚构输入路由验收计划 [C1101][C1102]

Tier 1 - 错接窗序、车日或可换性会改变开发集覆盖口径，按预先写定的手例在本机纠正 [C1101][C780]。
Action: none
台北 2026-12-28 17:31。第 07 版 research-core、research-analysis 与核对纪律 v4。第零步两件技能摘要、七对文证、转答及纪律见本轮原件。原岗只核第 11 行的本格接口，按第 16 行隔离噪声旧停点。未见与本格分工相反的依据 [C1101][C1102][C1090][C1800][C1105][C1106]。

输入限本目录无实物的符号手例、字段约定与共用历史类型。只认本机接口，不取得原域资格。三窗刻意不按字典序，首末两窗对象数一致。每个反例只改一处，每次从同一基例独立取值。手写预期及错误类别先见核对脚本第 7–29 行。各条的符号、手例与源字段的用途分列如下 [C1101][C1712][C1714][C1758][C1804][C1107][C1110][C1111][C1112]。

- P1　本目录 verify_nm28h.py 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08 第 35–41 行。按本岗 28D 第 15–16 行，原全选 Z、A、M 依序接 Ref、Window、Menu，中心为 ego。只把历史流改成字典序须在 history-key 拒绝。另核主视图、全窗、漏窗、构建索引、重键及锚时 [C1712][C780][C1111][C1112]。
- P2　本目录 verify_nm28h.py 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08 第 42 行。按本岗 28D 第 17 行与共用 28D 第 14 行，三个符号窗依独立同键索引接录制与车日，首末共享录制和车日。只换索引录制须在 day-key 拒绝。另核空车日、缺凭据及异批 [C1712][C1714][C1111][C1112]。
- P3　本目录 verify_nm28h.py 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08 第 43–53 行。按本岗 28D 第 21–24 行，保留锚前 20 格与锚帧、布尔缺口、早退候选与独立锚速。手例锚速 7、缺失、0，掩码无效处为空。只去掉一个候选的全部有效位须在 cand-empty 拒绝。另核纯历史位、双凭据、时间、中心锚、原槽掩码、非布尔位、长度及负速 [C1712][C1758][C1107][C1111][C1112]。
- P4　本目录 verify_nm28h.py 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08 第 55–59 行。按本岗 28D 第 28 行，保留独立原池顺序并排除自车及填充，手例非自车 33、1、33。仅换一个同长度的池身份须在 pre-cap-roster 拒绝。另核未证全池、自车误计、槽外顺序、重复在槽身份及填充槽 [C1712][C716][C1111][C1112]。
- P5　本目录 verify_nm28h.py 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08 第 60–64 行。按本岗 28D 第 29 行与前次核收第 30 行，实际替换身份对、已核空集、未知各自保留。只改一条替换后的身份顺序须在 R-post 拒绝。另核模型、窗键、漏动作、替换自车、换入错位、缺证与空表混用。沿共用资格接口核三态，不运行归约 [C1712][C780][C1107][C1111][C1112]。

手例第 81–117 行和核对脚本第 15–29、66–78 行逐例对应。只认指定错误类别。原程序及其旧验收不复算。核对入口为本目录 run_nm28h.py，摘要 4408d52911745aec2e2912893a8c817ff59e45e14e44c213d3a11e426d1e5e3a，由本岗将本计划填时后摘要及旁证摘要作为前件，原始记录独占新建在 records/accept_nm28h.txt。只耗本机工程时间，不开真实加载器、现场、距离或计数计算。交接时合附本轮前提底单与原样扫描 [C1101][C1800][C1110][C1111][C1112][C1113]。

```claims
C1101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_RANGE_AND_SOURCES_28H.md | b4cc90f38fe193f181d1e9199f0ace8d9b3304872e0afe3f517bbfcfd7ba1d6b
C1102 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_RANGE_AND_SOURCES_28H.txt | 35b58e2f6c3aa321d1e44287dbb2dd91395e818e6ca4094aed22146761d7510f
C1090 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_aux_resume_28h.json | 29bbd2c5bc4f756ef07d583bb4ff298573c86344da72a3f985937d6f39560acb
C716 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_A04_COUNTS_AND_VIEWS_28E.md | 3a491bcdb338e7562d2d9ce86343663d4c71bbc613496f5fed0f2bedf9ee8218
C780 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_RANGE_AND_DIAGNOSTICS_28D_r2.md | 4087ce68730744abcac658ad4c8c208ebdae3daf0422b7ae8c1c0a2246ba121e
C1712 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28d\HANDOFF_NM_A04_28D.md | ccc84ef1a9a05135eec8bc3f0b27d7c0c3c50124b83084bda1e4ea4052a14577
C1714 | sha | T5\cl1329_keyan11\range_a04_28d\HANDOFF_A04_28D.md | 66655272415609e0ed836f4521e795524565cdc182ff261b19d357e7260b45ec
C1758 | sha | T5\cl1329_keyan11\range_a04_28d_distance\HANDOFF_A04_DISTANCE_28D_01.md | ead42cd66ba4c23cde7087bd0d09f1d692243469d8865295a874e2fc93d8d09c
C1804 | sha | T5\cl1329_keyan11\range_a04_28e\HANDOFF_COUNTS_28E.md | 2286d1bacf22732e6a92c281eec49d5ece95ed9dd7d8fc99d84cae627be005ae
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1105 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\step0_nm28h.py | fb65800804659e94265737ebddaf47fdb5b0934a7f4d5632e8097d08e6970997
C1106 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\records\step0_nm28h.txt | 49d19575310267c8810be3c938c4b57739ef4e39a35bcee77eebed77a2c2f203
C1107 | sha | T5\cl1329_keyan11\range_a04_28d_distance\history_d1.py | 7caeb89e867544c3aceb342f662d82c3046469895f3747af4361261408dea281
C1110 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\nm28h.py | 77cc4168d05914e628e412172f48a3144bd5860008f6aa9b5b075e0eb96c708a
C1111 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\cases_nm28h.py | 6b7754cff3b95115b34f4b56dd8fc81f3a5d651995fbb20c493ab79c246224ad
C1112 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\verify_nm28h.py | 8132a2a5659f67a348c9fbeef6c000cd0814b6a101c9a444e225821fccb56f08
C1113 | sha | T5\cl1332_mtr_nuplan_118\range_a04_28h\run_nm28h.py | 4408d52911745aec2e2912893a8c817ff59e45e14e44c213d3a11e426d1e5e3a
```
