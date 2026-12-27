# CL1272 | 118 两卡终态、后续等待条件与 K6 跨机准备 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**118 台北时间 12 月 15 日 14:31:21。** dense_n2zero118 在 14:28:02 完成 36/36。两卡和汇总返回 0。GPU0 空闲 24,109 MiB，GPU1 空闲 24,140 MiB，利用率均为 0%，计算进程列表为空。按负责人的安排将这两张卡留给 K6。本次未新增后续计算，未写 BASELINE [C01][C02][C04][C16][C17][C21]。

## 1　实况与结束依据 [C02][C03][C07][C15][C16][C17]

| 项目 | 核实结果 |
|---|---|
| 两路与汇总 | 14:09:09、14:22:47 时为 34/36。GPU0 在 13:30:04 结束，GPU1 在 14:28:02 结束，各自 LANE_END rc=0。JOB_END 记录 36/36、total rc=0，FINISHED_36 存在。汇总和 V 分开核 [C04][C07][C14][C15][C16][C17] |
| 06、07、08 的 V | 14:31:29 核已有 TOTAL.json，每颗 12 片，每颗 3,150,786 行全等。三颗合计 9,452,358 行。不等行、不等窗、首选变化和最大差三颗分别全为零。仅限 118 对本机原账本，不能外推至 133 或 NDPNet [C04][C05][C13][C14][C16][C17][N01] |
| dense_subset118 | 会话还在，已做 0 片。14:19:41 的最后一条等待日志早于作业结束。按 subset_job.sh 第 19–21、28、86–87 行与最新终态复核，n2_over 与 gate_v 已满足，当前只缺 baseline。未写、未触发占卡请求。等待脚本每分钟查一次，按 30 次间隔记日志 [C05][C15][C16][C17] |
| ndp_n1zero118 | 原来只等 n2_over，结束后会自动接跑。为执行 C01 的暂缓，14:09:47 先核作业脚本、指定会话、无在跑分片、无完成标志、原等待条件，再独占写原生 YIELD。14:09:59 按原逻辑 JOB_END rc 9 before the conditions，0 片。该等待器已退出，YIELD 保留，无自动接续。本次未向计算进程发信号 [C01][C06][C07][C08][C09][C15][C16] |

## 2　K6 的无评估源核对 [C01][C10][C11][C12][C18][C19][C20]

- 14:15:12 读取 118 的已知落点和元数据，与 241 的 CL1257 表逐项对照。原窗口表 windows.jsonl SHA256 一致。这个文件不同于 indexes/cache/WINDOWS.jsonl，前者不能顶替后者 [C10][C11][C12]。
- 118 指定解释器与 241 的可执行文件 SHA256 不同，不能凭这一点判数值不同。118 的指定目录未见 241 那套 DenseTNT、NDPNet 六颗 R9、缓存窗口索引和 k31_a.jsonl 的对应落点。核查范围限列明路径，未据此断言整台主机缺件 [C10][C11][C12][C20][N01]。
- **跨机等价未建立。** 核对停在身份层。既有 K6 候选路径使用 CPU。未搬运、未运行数值对照或校准、未接评估源。即使硬件空闲，校准仍有真实 Δ_W 与首次评分的先后依赖，见方案 r2 第 1 节和第 5 节 [C01][C10][C11][C18][C19][C20][N01]。

```claims
C01 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_B.txt | 6758d85b7ec89c3fbf1f23dbc83781236a4d95c99aa3698b08ed4e720349b017
C02 | sha | T5\cl1272_118_status_and_k6\status118.sh | cf871aeaff23730480f4150f39dd437e85cf069306ed640f1b31a138667d62a3
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\n2zero_job.sh | 55b8152904dd68109d14a469046af5e422a5a5f59d33f2bb7119d94daf9d4f86
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 73736ba86c7a82c43581a0dbf1995add45b0ee1b88161884cfcc0a5ba2443c9a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_status01 | 92ae135ea1cfc69d041ba7d501eb2b9928da052c90c07651c680d5980298d1c0
C08 | sha | T5\cl1272_118_status_and_k6\hold_waiting_ndp118.sh | af1b674a62da8fa5e50a8f8be2d93b4ef0cefc1d6e24d71debd49e8b6c833966
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_hold01 | 09bc242df45561c6213ff31707d16f320b3d8d1bdfafe6061489e434478d1212
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_k6_metadata | 812ffd051978fc95f0a10d1559dda94daa154044ddb88223ed804b0237119ab8
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\BY_HOST.tsv | d7c404346cc0ae7f7e9cfef8e9d3ceefe7efe1500203377de2be91ff45707386
C12 | sha | T5\cl1272_118_status_and_k6\k6_118_identity.sh | b45eebf3b37ac1f73c6c4b622b7202ca14bbb85162436243825671c0ac770eb4
C13 | sha | T5\cl1272_118_status_and_k6\n2_result118.sh | d83e059b0f2c8651ea963c14f9b3da224898e52e3c9bdb5189fa91db29589e77
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n2zero118\code\total_n2.py | 13d039ef6216df661ecdbc4c338cd7267e5f275207f1de01a5c77a91429385ba
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_status02 | c340123240c1b3b61aea29b7f02aff6bd81ed3478bd4540f53d387915e22aacc
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_status03 | f0813593b59a851e0a86de19d8df8412aeb76a69d39123bcfaad6d8bc52956c4
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_total01 | 24004e490cd4774784dce51443ed99ba60d006a3d4a976cc11a1777229573985
C18 | sha | T5\cl1268_k6_calibration_and_corrections\PLAN_CL1268_K6_CALIBRATION_r2.md | f64573f41c77b1c60564227d1178d4ad1db32c6653c4a37ad7213ea60a67ca2e
C19 | sha | T5\cl1268_k6_calibration_and_corrections\CLAIMS_PLAN_CL1268_K6_CALIBRATION_r2.txt | 16edfad6c262f531c37c164b75fa8dca212b3dea7dc38d322238932ce177ce35
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C21 | sha | T5\cl1271_wayformer_b_issuance\OWNER_CL1271_REVIEW.txt | 7e5daac7f5e254ba04f62353548acb1e57df7487ddf1a38e448d9a2c6b29da72
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
