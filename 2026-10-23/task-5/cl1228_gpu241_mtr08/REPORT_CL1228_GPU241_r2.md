# CL1228 | 241 两卡接续与 MTR WOMD 零幅复核 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 00:07 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核 · 12 月 14 日台北时间

CL1219 后 GPU1 本机两段均正常结束。最后日志为 ZQ_DONE rows done on this host: 2 last answer of the table: NONE_LEFT 和 RUN_241_S08_END rc 0 2026-12-14T23:28:04+08:00。等待器已取尽本机可领段。两个 hostcheck 通过，计算都退出 0，分段完成标志、结束记录、分段清单摘要、队列和核验程序摘要吻合。共用检查点 SHA256 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6。无未完段需要从检查点恢复。仅确认本机两段，不能据此认定全种子已验收 [C01][C02][C06][C07][C08][C13][C14]。

| 半开区间 | 计算起止 | 结束件 | 核验回执时刻 / 队列登记 | V 逐位相同 | R 不过 / 有 N1 的窗 | 不过窗末批行 / R 总行 |
|---|---|---|---|---|---|---|
| 4500–5250 | 22:06:30–22:49:05 | END_20261214T224904.json | 22:53:10 / 23:25:34 | 750/750 | 65/403 | 2503/358763 [C01][C02][C03] |
| 5250–5858 | 22:49:12–23:25:34 | END_20261214T232533.json | 23:27:55 / 23:28:04 | 608/608 | 54/327 | 2479/303428 [C01][C02][C03] |

## 已核 · 技术完成，R 两段均 NOT_PASSED

首次统计脚本错误要求每个 V 窗都有 R 行，断言失败。原件与失败回执保留。按原核验器第 175–182、196–215 行改为 N2 验整个区间、R 逐序对 N1，重核两本账及 R_WINDOWS.jsonl 的清单摘要。只改我的统计对齐，未改原校验、数据或队列 [C03][C06][C15][C16][C17]。

两段 1358 窗中有 N1 的 730 窗。只超 1e−3 m 为 119 窗，只变 Top-1 为 0，两项都有为 0。对应末批 4982/662191 行。两段末批恰 128 行均 0 窗。前一段满批最大差 0，后一段恰 1 窗满批最大差 0.0012526512145996094 m，超过 1e−4 m，亦超过 1e−3 m。按 CL1189 第 3 节第 5 项报原因不明，CL1200 未豁免。不能归因于末批。停止该项后续判断，留原件待三颗和补量一起处理，未重跑或放宽阈值 [C01][C02][C03][C04][C05][C06][C16][N01]。

## 两卡 · 现场与排程推断

23:55 查进程，未见我方 GPU 作业。12 月 15 日 00:05:49 查余量，GPU0、1 分别 25983、30455 MiB 空余，利用率 98%、91%。mtr08_share 存活，wf31_cl1019_a01 窗格已退出。共享进程不代表前向已排队 [C01][C02][C03][C07]。

- GPU0 目前无我方任务，无结束估时。主线优先给 AutoBot 多对象留出。Q6 与分组还在准备，尚无正式访问令。CL1200 排除接 08，NDPNet 的目标是 133 和 139。未找到既获批、无需新访问又能干净让回的任务。未设自动起跑 [C03][C05][C09][C11][C18][N01]。
- GPU1 本机队列已结束。下一候选为 Wayformer WOMD 08 的 P7。P6 在 241 落地且验明后才能生成包，实际包需另过审，不能用 P6 的转运等待器代替 P7 的授权。可用时刻未定，未设自动起跑。Wayformer B 合成只用 CPU [C03][C08][C10][C12][N01]。

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9040_10.4.42.241\stdout.txt | ed078c95df678fdc8cc6219a8d292bd5cd8f40e4262502291120efac55e1fa62
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9041_10.4.42.241\stdout.txt | 2d07f8397656f29302133ae03233ac932aabdad66188b6dc16ec6c7bdb955ed2
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9048_10.4.42.241\stdout.txt | 0e2e03e95202cb1556bbbff29b64d4d91aa278a902d1ecd98a198a7833f46ae9
C04 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C05 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\zero_queue.py | 26c1cebcbd9641ba0bad8e48ed913ac78de1d4782b94d300529876edd1ec54c9
C08 | sha | T5\cl1219_241_runtime\RECEIPT_CL1219_241_r2.md | 33fb8ad11d562f42100fcd709c8e362615e4e3ccdc0ad24ab2c96417046afde2
C09 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C10 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C11 | sha | T5\cl1225_owner_q6_and_boundary\DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md | 9e342039cd208910345f6b08f4a67541b65c30adc82da0bace5ef6dab89c12c5
C12 | sha | T5\cl1229_wf_b_rehearsal\SUPPLEMENT_CL1229A_SYNTH241_r3.md | 3b2877f1fe9cdccd30401082aecada2292609f256e421504f91b8fe8938eb61c
C13 | sha | T5\cl1228_gpu241_mtr08\tail08.sh | ca4285caf2b56388d513148b246dd3ccdc02491be1c16a0f1ab2a70dbfb20ec8
C14 | sha | T5\cl1228_gpu241_mtr08\status08.sh | 329367e4debeaede9763dc591ab365d768b4fddb7101dccc944b61ee225af615
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9045_10.4.42.241\request.txt | 06fe4720801966d97a861757b8dad3fdec0113454d3ee62e66e6711d18e3c716
C16 | sha | T5\cl1228_gpu241_mtr08\checkR_n1.sh | 78a062aa4936a1e6a197376a10675f72b23e9325e2e10e68b4ab404796f4a81d
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9045_10.4.42.241\stderr.txt | 52fdfed770456fa53fd719f3072fbc2826bf9b2137069aefbf38a40d9beff342
C18 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
