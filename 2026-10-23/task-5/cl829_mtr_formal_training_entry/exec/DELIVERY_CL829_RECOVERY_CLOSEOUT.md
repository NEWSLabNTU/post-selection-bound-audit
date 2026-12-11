# CL829 受限恢复交付与收尾

Tier 1 - 若混淆已有 CPU 成果与未通过的 GPU 修复，会错误放行后续训练；分项保存结果与开放边界，下一步按独立范围裁定。
Action: none
写于 2026-12-01 21:04。接收恢复补充后完成本机准备与两项既有 CPU 作业收尾；GPU 候选仍不具备执行条件。本记录采用 research-core、核对纪律 v4、提交检查 v5；实读技能及工具摘要见读取记录。[C01][C02][C03][C04][C08][C09][N01]

## CPU 既有作业收尾

两项原作业均自然退出 0，没有重发启动请求或接续流水线。[C02][C03][N01]

| 项目 | 完整保存的结果 | 独立交付 |
|---|---|---|
| WOMD 归因 | 100/100 分片；CL211 486,484、MTR 486,991；参照侧缺失零；额外 507 条均为原脚本 yes 归因 | `DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md` [C02] |
| nuPlan 物理身份与次序 | 20/20 批次；双方各 705,832；逐批双侧差集零；服务器生成成员映射及三颗种子各 705,832 行的次序文件 | `DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md` [C03] |

WOMD 归因不等于正式成员冻结。nuPlan 大清单字节没有独立重读，三个完整参考有序文件的外部摘要未提供；本次证明的是绑定生产过程的完整结果、日志和取回元数据的一致性。两份独立交付保留这些限制。[C02][C03][N01]

## GPU 本机准备及待裁定边界

本机候选、完整配置差异、传输字节及事前验收计划已经保存，29 项本机检查与两项清单反例符合计划；它们没有在服务器运行。完整九轨迹清单保留首次失败、重试、成功及未解析/父子覆盖限界，没有把旧失败改判通过。[C04][C05][N01]

新增的实际发现是：五份成功片段含 `/dev/shm` 具名信号量创建、链接及删除，共 20 个去重调用行；另有字符设备读写打开和自身线程名称接口。原范围检查把伪文件系统整体排除，未单列这些资源。候选保持原写根而未放行它们，故标记为 **NOT_READY_FOR_TARGET_EXECUTION**。原始调用及具体路径已逐项保存，没有到服务器检查或清理这些对象。[C04][C07][N01]

需分别裁定：[C01][N02]

1. CPU 后续能否独立恢复：WOMD 正式成员映射/三份次序，以及成员条件满足后的两数据集聚类。确切准备、执行脚本及摘要见 GPU 准备交付的“CPU 后续与 GPU 验证分开处置”节，本轮没有发送。[C04][N02]
2. GPU 运行时资源边界：具名 IPC 的隔离方式、本进程线程命名及设备枚举 I/O 的准入；边界确定后再另存候选并申请有界目标机验证。本次不申请直接运行当前候选。[C01][C04][N02]

恢复补充明确要求“材料交付后停在远端验证前”，并要求新的范围问题按 A 停。当前停点依据这两条，不将它解释为允许扩大例外表或重启原作业。[C01][C08][N02]

## 收尾证据与阅读范围

118 最后一次绑定查询的原始时间为 `2026-12-01T21:01:20.819716+08:00`，本任务命令标记对应的 GPU 计算进程列表为空。没有操作查询中的其他作业；本轮没有新增 GPU 冒烟、成员扫描、聚类、守护或正式训练。[C06][N01]

本次前提按角色关闭：管辖补充及原直接绑定；本机计划、源和输出；九轨迹完整机器清单与原始资源行；两个 CPU 原请求、完整日志、退出回执及结果元数据；只读收尾原请求。背景抽读与工具误判修复保留在各独立交付和底单，首次标注拒绝及首次清单发现拒绝均未删除。[C02][C03][C04][C09][C10][N01]

未读/未验证：目标机真实 Landlock/CUDA 执行、外部缓存内容和实时 IPC、nuPlan 大清单的独立字节复验、新聚类和正式训练结果。没有据这些开放前提作批准。较早命令扫描与随后新增的收尾请求分开说明，未声称取得完整 Codex 系统审计。[C02][C03][C04][C09][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WOMD_ATTRIBUTION_RECOVERY.md | 81c0241303391ce9aabfa76b9a9894492d87981b5da31a73b1798e7679737733
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_NUPLAN_MEMBERSHIP_RECOVERY.md | 1a4574efca98eef111c82618ac7e314fbe6a5a3a692071cec521023a1289e340
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\DELIVERY_CL829_WRITE_SCOPE_RECOVERY_PREP.md | fe1f26e76e91e99384c7affb4b1a1b4d884a63cd64ba67ea16c7a1c4aab26ba4
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\RECOVERY_ACCEPTANCE_PLAN_CL829.md | 73b5e5488f91600fe26520bbcb0ec6809a04291af119186b1b5d84d93f63e09c
C06 | output | T5\cl829_mtr_formal_training_entry\exec\records\recovery_final_gpu_cleanup_118\remote.txt | regex "cl829_compute_pids": \[\] | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\scope_recovery_ipc_evidence.json | a05035d432264ce29037ae5c963bcb53c108141ebab2b9c1beab090c3133e86d
C08 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\RECOVERY_READING_CL829.md | cdf6c94ac4a6c7fb388679caff5556f5fb67ed24a52e73fc5a3e9f66d197b3d5
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\recovery_delivery_index.json | bdd1e035fcf3c399e1536264511aeb64e8a885de0b61bffb706f421edc6d57c0
N01 | nocode | 本次保存证据、执行范围与开放项的汇总，不宣称候选目标机运行已通过
N02 | nocode | 管辖补充要求的停点和分项后续裁定请求，不是新运行授权
```
