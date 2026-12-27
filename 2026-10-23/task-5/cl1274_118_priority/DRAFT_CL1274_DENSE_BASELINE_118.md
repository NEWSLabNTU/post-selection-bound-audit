# CL1274 | DenseTNT 118 噪声子集的基准选择与上卡范围 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:08 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**拟写值为 main118。待审，尚未写入。** 本页限 118 的 100 mm 正幅读数子集及原等待器。沿用 133 正式主账本，噪声比较的原生分母和扰动端均在 118。不同主机的输出差另列。只申请按现有脚本一次写入，不申请打开评估源、改登记或启动 NDPNet [C01][C02][C03][C04][C05][C06][C07][C11][C24][C25]。

## 审查前提及风险 [C02][C03][C24]

| 种子 | 118 对 133 的总行数 | 首选编号变化 | 全六路前 30 帧任一坐标超过 1 mm 的行 / 窗 | 各自首选轨迹前 30 帧平均距离超过 1 m 的行 | 来源 |
|---|---:|---:|---:|---:|---|
| 06 | 3,299,254 | 0 | 5,071 / 1,147 | 0 | [C14][C17][C18][C21] |
| 07 | 3,299,254 | 0 | 5,794 / 1,096 | 1 | [C15][C17][C19][C22] |
| 08 | 3,299,254 | 0 | 11,416 / 1,395 | 18 | [C16][C17][C20][C23] |

三张表已到，退出码为 0，各自的来源异常列表为空。按 CL1205 的编号条件通过。08 的超限行数比 06 多 6,345，已作为 CL1202 的异常提交审查。保留分片、权重、原键、旧读数和 07/08 的超限告警。首选编号相同不能推出坐标相同。区别见 compare_main_133.py 第 21–25、47 行 [C02][C03][C14][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24]。

按原决定，逐颗列两份无噪声 H̄、两者有向差和绝对差、对应 T 及超限行窗数。100 mm 效应不大于相应跨机变化时，不解释为输入敏感。现有坐标差不能代算 H̄，当前没有这一判断。完整补充及后续读数仍另签 [C02][C03][C04][C17][C25]。

## 两卡接续 [C01][C05][C06][C07][C11][C12]

- 118 的 N2 零幅两卡及汇总均返回 0，36 片完成。三颗各 3,150,786 行与 118 本机原件逐位相符。GPU0 在 13:30:04 完成，GPU1 在 14:28:02 完成。15:05 观测各空闲 24,109 和 24,140 MiB。原 dense_subset118 会话存在，14:49:41 明报只缺 baseline [C11][C12][C13]。
- 经审查明确同意后，由科研（9）核现有会话、无旧 BASELINE 或冲突、原依赖及 C06 摘要，按 CL1195 既定脚本在 /home/thsxw/dense_subset118_20261214/BASELINE 写 main118 一次并回读。记录条件、每卡两窗与原试验摘要是否一致及首个分片。原会话每 60 秒看一次条件，两个卡各自过两窗检查才推进。只复用该会话，不重复挂、不覆盖、不重试。任何不一致即停报。约 44 小时是既有预算，随卡位与读写变化 [C01][C02][C03][C05][C06][C07][C11][C26]。
- ndp_n1zero118 继续暂停。ndp_job.sh 第 47 行把正式 S0 和本机 S0 同时传入。check_ndp.py 第 5–6 行以及 run_ndp.py 的双来源加载说明正式 R 比对 243，118 仅为附加对照。原等待已返回 9，YIELD 保留。两卡不预占给 K6 [C01][C08][C09][C10][C11][C13]。

**本次审查选项**　同意以 main118 执行一次原基准写入，并接续上述既有任务，或暂缓。若暂缓，原等待条件继续生效 [C01][C05][C06][C07][N01]。

```claims
C01 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C02 | sha | T5\cl1205_dense_noise_118_conditional_ruling\OWNER_CONDITIONS_20261214.txt | 002e92831efc2b21b515812c69899558c899d5d04cb215b63baac0e8d8fec173
C03 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C04 | sha | T5\cl1205_dense_noise_118_conditional_ruling\DRAFT_CL1205_DENSE_T3_ADDENDUM_FOR_REVIEW_r2.md | 9789ea4c87f70a56dd08a99d704cf7d62c9d4588314474b5cfe5b36144e12c75
C05 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 5524d2a1b3c0e1e9d2f22e125576059f476717dc18c7c6e251b175bdad31db22
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 8aaf073c857a0acedb5569e14529bdce30b3bd45376566fa763833f31005ebea
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 39850bd5e8406f2dddc1e731b91d02373fd875594ba2f03533701e9b4b51d9c0
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_status01 | dd758edcda963170d117258a0d0ad78069990e52e84879659882e70c5172e81b
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_total01 | 24004e490cd4774784dce51443ed99ba60d006a3d4a976cc11a1777229573985
C13 | sha | T5\cl1272_118_status_and_k6\REPORT_CL1272_118_N2_AND_K6.md | 685d5e68eb3642e9fff183c787a6053c7448c9a4642895ec61069271591abca8
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_06.txt | 659983f6f193d0ee16ad0c84fc944753670ae2960d53ef280a6ed439bb1dc0e1
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_07.txt | fff5d186d30771637b365f66ce56ca5c6fded456cfc72913746e0d1b983f8ae1
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\code\compare_main_133.py | 6435a53b798a02592bf56224a95456d8d78ee5f28a12f8340920db5e2cc50334
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_06.json | f0af7c35fcb2c22522b9d7aa20995a6d7bfd857cd3889ddb374352d97fe4abc7
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_07.json | 51ad9c2e770cad212e494d19350f177ea48be128d00dd783ea6c35c9bfe64d59
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\result_08.json | 74c8208bf18555368ea7ab9887622e4f84d973de9b0138f3cb5ac22e811c3f0e
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_REPORT_CL1175_DENSE06_118_VS_133_20261214.txt | 4a1477daad453e2c011b001275b35246764d26e18091ac8df76ddd3a5085b737
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_DELIVERY_CL1205_DENSE07_118_VS_133_2.txt | 6580dc791d83e90c2d702e036024d0d574eef9b9354577525f0ad98ddb92203f
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\CLAIMS_DELIVERY_CL1205_DENSE08_118_VS_133.txt | cebe90b8f294c396b93fbe15ef1ef928dd6561d9d602cabeea45e4e3278afe18
C24 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C26 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
