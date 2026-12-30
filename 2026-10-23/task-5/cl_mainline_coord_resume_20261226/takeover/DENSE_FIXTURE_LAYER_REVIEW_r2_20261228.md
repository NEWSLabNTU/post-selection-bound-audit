# DenseTNT 两层替身分开验收，原岗接续 [C3000][C3088][C3152]

Tier 1 - 本机工程处置。未批准真实发站或核销 [C3079][C3088]。
Action: none
台北 2026-12-28 01:37。统筹按核对纪律 v4 A5 作工程裁定。前两次本机输出均未通过，保存两版原件、诊断及差异，不能用自行修正条款继续。现在单独授权下列新验收，不改原交付物、原站端请求、实收标准及任何历史判断。原件不复跑 [C13][C27][C1800][C2591][C3000][C3149][C3150][C3151][C3152]。

原岗核第零步后立即办。第二版第 117–118 行把本机包装器故障名当成站端第二个文件错误。第 146–156 行则先算完站端再改包装器或元数据。先用纯打印的局部替身观察确认两层调用次序、实读序号、是否已开始包装、拒绝位置。若原因与此不同，交核，不得按观察追改预期 [C3152][C3153][C3154][C3155]。

- 另立计划。站端成功仍逐个只读 4、5、6 一遍，站端失败仍按原分类和原预期停。所有已经跑过且独立通过的站端用例直接据原输出和原字节核回。仅补前次未走完的外层验收。外层超时、假成功、错请求、错编号、错输出、包装退出及错误流例均给完全正常的内层输入，预期内层成功且读取 4、5、6 后才注入外层故障，外层仍须逐例拒收、不二发。无交班或已耗不准进入原口。各层核对项不得减掉，前版若有未覆盖则事前列出。只在原岗本机新目录，虚构输入、替身，无真实接收和发站。新验收脚本、计划和差异事先固定，一次执行，不合保留首次停报 [C1800][C3079][C3088][C3152][C3153][C3154][C3155]。
- 交原始输出、文证、原请求及逐项核对依据。按原单报可核发范围和真实未满足项。原域一次额度不动，成员混存件、账本、标签不碰 [C3030][C3079][C3088]。

SUPERSEDED-OK test_ack28.post 首次失败仅作历史故障记录，不作为通过证据。初稿因缺旧件用途说明被拒，保留在原位 [C3149][C3152]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\authorize_evidence_28.json | 4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4
C3030 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C3079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json | 9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb
C3088 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md | 31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd
C3149 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\records\test_ack28.post | 0e23c049033792490670a683fef7dbc1e7f5dbf831ab26edcc0003305445b123
C3150 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\records\fixture_diag.post | 71c453c06590ae070a19682fa5d57db411c9ab0f2f48d299f76ddee9bac40b7e
C3151 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\records\fixture.diff | 53562a1d87b7387669132e2ef1b7189db3c484a93636f170675d92ca2218bf7b
C3152 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\records\test_ack28_r2.post | 5c96a6cdff7ddb5589e5aa30beea89661c450fc4880a3d33066ea9c4161ae31e
C3153 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\test_ack28_r2.py | 59a70ae06ecac5532ae6f46284edcaf75c31e3ac12c3d4fbd85d18af0a110bad
C3154 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\test_ack28_r2.plan | dd34a73b6e4d02f3a08727ba105543bca7a64e5b374069b7293eaba2cefbda97
C3155 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\evidence_link_pc_1228\ack28.py | d6f934176c943c73ec7fe71483088f54bae3cf6905e655ed8c163916d26a97f0
```
