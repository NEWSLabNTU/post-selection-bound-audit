# EVIDENCE_CL788 · 实机四窗演练 r4 证据及停步

Tier 2 - 将无标签控制当成装批结果会误判放行。按现有实际执行回执区分每个指标。
Action: none

本件接续启动前 EVIDENCE，保留实际时点、样本、覆盖与未到达的步骤 [C01][C02]。

| 验收事项 | 实测证据 | 结论 |
| --- | --- | --- |
| 放行与构建登记 [C01][C03][C04] | 补充 02 的 SHA 与旁置回执已对上。构建登记的签字字节贯穿 `build_log`。本机开始与结束追加回执证明各一条。 | 范围为四窗的历史输入构建。 |
| GPU 修改 r4 [C05][C06][C07] | 代码清单、r3→r4 差异、四项替身。新护栏验证物理 UUID 和进程归属，使用历史训练计时的 10% 判据，只停止演练进程。实测适配器保留原始前向结果。 | 4 项替身通过，非 GPU 分支逐字相同。 |
| 数据生产者 [C08][C09][C10] | #3300 核对 H5 大小与读取配置元数据。#3303 完成 4 窗原生投影，收到 12 项白名单与缓存身份。历史归档与四分片从 241 迁到 142。 | 实机缓存与接收通过。 |
| 标签前验收 [C11][C12][C13] | #173 输入验收、每窗计数与本次子集测速名单摘要。窗口动作分别为 3,256、714、1,706、1,861。 | 7,537 动作的无标签输入验收通过。 |
| 固定置换与 T5 [C14][C15][C16][C17] | #174 前置回执、模型控制回执、逐窗置换与独立摘要，使用固定末轮、CUDA `float32/highest` 与确定性。T5 的轨迹及概率差皆为 0。 | T5 4/4 通过。固定置换 0/16 通过，差范围 33.407 至 2,450.333 mm，Top-1 翻转 0，`model_check` 记 hold。 |
| 实时保护 [C14][C18][C19] | 模型控制前用 60 个完整步时行定基线，运行中及收尾共六次采样，均以中位数报告。GPU 收尾由 #175 核对。 | 起步 0.396078 秒，末次 0.399629 秒，最大采样比 1.026236。MIG 已释放，第三颗保持运行。 |
| 真实正式与证书前向及对照 [C01][C02][C15] | 未到达步骤，证书策略选串行。 | 正式与证书吞吐、账本落盘量、装批对照、访问前裁定和全量缓存尚无运行回执。 |

置换控制的阈值为 1 mm，并保留 Top-1 要求。修订 03 r10 对正式与证书装批比较的 Top-1 规则有单独条款，固定置换应按其原判据处置。本轮固定置换失败应由审查方和负责人裁定 [C15][C16][C17]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C02 | sha | cl788_wayformer_ledger_stage_b/EVIDENCE_CL788_DRAFT.md | a9203f6187b92052cbf8405adb9944515a656f7edb8b2823298f1c3c084fa65e
C03 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_start.json | 4667e8364e7866a789f3f385e953fcfc74b040a511c79cb568eef02691917f78
C04 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_end.json | ed487f9d662fb52cc2a09eec71e2460a4233c8a8041ccafef03f053bb5113531
C05 | sha | cl788_wayformer_ledger_stage_b/SHA256SUMS_CL788_CODE_r4.txt | 31bb652b4acc956ba15e541a3a46e3c9cb0d2c816e7341db23d63b3124896914
C06 | sha | cl788_wayformer_ledger_stage_b/records/RUN_STAGE_B_R3_TO_R4.diff | 9b84706e591679e712a2c7afbf79b09adb581d3658d889bb2289d6e7da2256b4
C07 | sha | cl788_wayformer_ledger_stage_b/records/GPU_R4_TEST_RAW.txt | 10c07b297c89fbad127ee1584ad5c697edb78cb5d6729ec3260f29e7ac633377
C08 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3300_10.4.42.241/stdout.txt | 6723607d327fe176a8849c16ecb0414ca0393c22c146807f41598e20f543012b
C09 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3303_10.4.42.241/stdout.txt | b0b5cefaf7d169e26b290f22a20ef45d9ac084a0cc264dd450fa0a8ae7215796
C10 | sha | cl471_wayformer_training/remote/ssh142_log/0172_10.2.15.142/stdout.txt | 04cd049602c91bc145cfd93753846efc9291ef326d114124ab6e2e4c777ad3c9
C11 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/INPUT_PREFLIGHT.json | 50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3
C12 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/WINDOW_COUNTS.json | ecf98a45cc1835f3000748692dc2054d13296e6387a6223444b68cebb0f222d7
C13 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/SPEED_WINDOWS.json | ca9920d941e79f28e104138152abf2bc4cfb0b12ca55105136b69ca933bccbc3
C14 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.before.json | d84d12045b1f71b8964f7245a562731168c04436b6781ee41929240c0d9f0ad8
C15 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C16 | sha | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C17 | sha | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C18 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.json | 18a8a9e1371e2952915fc9ddfd99cde1abd0795f52f1404981e3f05e9c82a863
C19 | sha | cl471_wayformer_training/remote/ssh142_log/0175_10.2.15.142/stdout.txt | 3eb6f8b9249ca482c3cc9be6d4a8f13564655d94a68bb89e8d5160f50a5cfa63
```
