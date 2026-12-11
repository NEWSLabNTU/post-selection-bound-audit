# WALK_CL788 · 实机四窗演练 r4 停步读回

Tier 2 - 实机前向需要符合放行的卡、数据范围和科学判据。按已存回执从停步节点恢复。
Action: none

本文件记录 2026-11-30 实机演练的已发生步骤和待处理节点，接续原 WALK。范围为登记的四个历史窗口、20261007 固定末轮以及 142 的 GPU 0 MIG。全部时点为台北时间 [C01][C02][C03][C04][C05].

## 实际执行顺序

| 步骤 | 父子、时点和身份 | 结果与当时留存证据 |
| --- | --- | --- |
| 第 1 步 [C06][C07] | 142 #169 在 10:52:49 读到 MIG 空闲，工作盘空闲 3,379,978,080,256 B。20261008 在 GPU 1，已完成 82 轮，第 83 轮进行中。241 探针核对了共盘进程。 | 第三颗初始步时是最后 60 个完整 `batch_s` 的中位数 0.398185 秒。两个实验室成员的作业按负责人当轮说明排除出本任务的保护对象。 |
| 241 构建 [C08][C09][C10] | 11:06:40 前置登记追加成功。#3303 的任务父进程在 11:07:06.637 启动构建子进程，11:08:08.147 退出，rc=0。 | 开发 H5 实测字节摘要匹配，历史白名单 12 项。原生历史投影、同锚点与 S0 位级检查通过，形成四个历史分片与索引。结束记账成功。 |
| 迁移与接收 [C11][C12] | #3304 在 11:09:00.590 写完历史包。通过 PC 中继校验后，142 #172 在 11:09:11.053 验证接收。 | tar 为 6,737,920 B，含索引与 4 分片。接收回执和 tar SHA 一致，接收端复核了归档成员。历史包与回执为转运对象。 |
| 标签前验收 [C13][C14] | #173 在 11:09:14.749 完成，rc=0。子进程校验历史索引、四窗压紧及动作身份，并锁定测速名单。 | 4 个 S0、124 个删除、7,409 个替换，共 7,537 行。原覆盖与补齐各两窗。 |
| 模型控制 [C15][C16][C17][C18] | #174 在 11:09:41.028 启动，11:09:56.957 结束，rc=1。r4 在该步启动前验证指定的 GPU 0 MIG，且仅有 GPU 1 上的训练活动。加载 20261007 epoch 150 并运行 40 次单动作控制。 | 4 个 T5 重复全部通过。16 次固定置换全部超过 1 mm，最大 2,450.333 mm，Top-1 保持原索引。控制结果为 hold。该步训练步时从 0.396078 秒基线到末次 0.399629 秒，期间最多 +2.624%，低于 10% 保护线。 |
| 收尾只读 [C19] | 142 #175 在 11:12:24.779 读回。 | GPU 0 MIG 空闲。20261008 同 PID 仍在 GPU 1 跑第 83 轮，最近 60 步中位数 0.397694 秒。 |

## 停步与未执行步骤

后续命令顺序为正式批 128、串行单动作证书、装批比较、访问前裁定接口。此次在固定置换控制处停止，未进入这些命令，也未开始构建登记 (b) 的全量缓存。构建登记和签字下的四窗前置缓存记录已经闭合。放行全文要求继续阶段按演练结果处理，现转审该项失败 [C01][C03][C04][C16][C18]。

本次可写入资源读数的是模型控制的逐批峰值 226.81 MiB allocated、272.00 MiB reserved，单动作前向共 40 调用，前向计时共 2.318 秒。这一测量属于重复与置换控制。正式批 128 和证书账本的整段吞吐、账本大小及两份账本的峰值仍无实测。原预算保留为规划估算 [C05][C17][C20]。

```claims
C01 | sha | cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_01_CL788_REHEARSAL_r2.md | 5b0c3be9836e4b99105ddf62ed141bc6b393b99b728eef0d9f9d7ef27d9e9c3b
C02 | sha | cl788_wayformer_ledger_stage_b/SUPPLEMENT_02_CL788_REHEARSAL_FACT_CORRECTION.md | 4db695d1395a58ff67e70be3124497ba0b1f055b9c16fc214837b4a43ec6cd6b
C03 | sha | cl788_wayformer_ledger_stage_b/BUILD_REGISTRATION_CL788_WAYFORMER_DEV_CACHE_r2.md | bf5d440d84df6598ffc631d8bb7caccf670683ce4683a4363fff1bdc76402e63
C04 | sha | cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md | 31fb0c55588c63702eb5cdfe763ec8ead818b841ffece1505fb47929a998ecf4
C05 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
C06 | sha | cl471_wayformer_training/remote/ssh142_log/0169_10.2.15.142/stdout.txt | 5d01323ad06172c66f13758f1e4944209244a204c2afff9a150777c033efe265
C07 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3299_10.4.42.241/stdout.txt | 49db67733057cd2619fcdef96e49d8566d2a92d4151dddddd2f6030314fa7a88
C08 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_start.json | 4667e8364e7866a789f3f385e953fcfc74b040a511c79cb568eef02691917f78
C09 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/rehearsal_access_log_end.json | ed487f9d662fb52cc2a09eec71e2460a4233c8a8041ccafef03f053bb5113531
C10 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3303_10.4.42.241/stdout.txt | b0b5cefaf7d169e26b290f22a20ef45d9ac084a0cc264dd450fa0a8ae7215796
C11 | sha | cl131_post_seed2_tools/phase_b/ssh_log/3304_10.4.42.241/stdout.txt | 7241bb4b46278ee928eacfafd50ace6e72ddfb0c2c8fd3752530249479dbd1ea
C12 | sha | cl471_wayformer_training/remote/ssh142_log/0172_10.2.15.142/stdout.txt | 04cd049602c91bc145cfd93753846efc9291ef326d114124ab6e2e4c777ad3c9
C13 | sha | cl471_wayformer_training/remote/ssh142_log/0173_10.2.15.142/stdout.txt | 6130a923aa3fb5375e99c30d0cf3dc921f99de946954272a9315af79aacaf302
C14 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/INPUT_PREFLIGHT.json | 50a611b6bbc87176af16a823cd9f427ae3799240c7be0ca9bce38aefc46d29a3
C15 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.before.json | d84d12045b1f71b8964f7245a562731168c04436b6781ee41929240c0d9f0ad8
C16 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json | 1193500afc4f9c7fea6751181585f0d5d0388508273ac4ec13833c959f3ed6a8
C17 | sha | cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.gpu.json | 18a8a9e1371e2952915fc9ddfd99cde1abd0795f52f1404981e3f05e9c82a863
C18 | sha | cl788_wayformer_ledger_stage_b/records/REHEARSAL_174_SUMMARY_RAW.txt | f1cbfd14b0c49fb07ba34eae399ed875273dce5309885a3c510501722b65ff9f
C19 | sha | cl471_wayformer_training/remote/ssh142_log/0175_10.2.15.142/stdout.txt | 3eb6f8b9249ca482c3cc9be6d4a8f13564655d94a68bb89e8d5160f50a5cfa63
C20 | sha | cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md | aa53146ddeffc39abfead340955ac2c9782cd039ed5b4d7fe6011fb1dd09ce45
```
