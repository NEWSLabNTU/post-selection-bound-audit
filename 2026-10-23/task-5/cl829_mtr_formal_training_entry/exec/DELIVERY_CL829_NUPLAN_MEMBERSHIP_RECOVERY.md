# CL829：nuPlan 既有物理成员作业收尾

Tier 1 - 若把部分批次或生产端摘要误称完整独立重验，会误用训练人群与次序；保留原作业的完整日志、身份绑定和产物元数据。
Action: none
写于 2026-12-01 21:02。依据受限恢复补充，核对纪律 v4、提交检查 v5。[C01][C02]

243 原作业 PID 2617863 已自然退出 0，退出回执绑定的成员工具与输入规格等于原请求；最后一次状态读取看到 20 个进度批次、无日志持有进程、stderr 为空。PC 包装器的观察时间为 `2026-12-01T21:00:24+08:00` 至 `2026-12-01T21:00:25+08:00`。服务器时钟存在此前已记录的偏差，不把其 UTC 完成时间当作 PC 时钟读数。[C03][C04][C05][N01]

只读取回完整 stdout/stderr、源退出回执和 complete 元数据；它们之间相符。20 个批次的 MTR/Wayformer 身份差集为零，双方计数各为 705,832；原工具包含根内和跨根的重复身份拒绝，原作业退出 0。[C03][C06][C07][C08][N01]

| 服务器原请求产物 | 行数 | 生产端登记摘要的载体 |
|---|---:|---|
| membership.jsonl | 705,832 | complete 元数据 [C06][N01] |
| order_20261006.jsonl | 705,832 | complete 元数据 [C06][N01] |
| order_20261007.jsonl | 705,832 | complete 元数据 [C06][N01] |
| order_20261008.jsonl | 705,832 | complete 元数据 [C06][N01] |

产物根为 `/mnt/disk1/thsxw/mtr_formal_243/membership_transport_retry_v1`。成员表保留物理身份和参照键到 MTR 组名的映射，三个顺序由绑定的参照回放工具分别生成；本次没有再做一次 H5 扫描，也没有把四份大清单传回 PC。[C06][C07][C09][N01]

三个 `reference_expected_sha256` 在原输入/结束元数据中为 null。因此本次记录的是绑定代码和配置下生成的完整回放摘要，不能称为与独立完整参考有序文件的摘要相符。大清单的字节摘要来自原生产端登记，本次收尾验证的是完整日志及 complete 的传输身份和一致性；后续消费前再按登记摘要读取相应产物。[C06][C07][C09][N01]

第 0 步来源、既有请求、实际生产代码、次序代码、退出回执、完整日志、complete 和只读取回程序按前提关闭。未读项为四份大清单的独立字节重验、任何新训练标签或新数值实验。恢复材料的较早请求扫描未覆盖这次随后取回，新的原请求和 SSH 原始回执单独保存在 `records/nuplan_membership_completed_243/`，其中的远端代码为标准库读取、摘要及编码；没有源扫描调用。[C01][C03][C04][C06][C07][C09][N01]

本次没有接续聚类、GPU 验证或正式训练；受限恢复的后续禁令仍有效。[C01][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_membership_completed_243\source_exit.json | 3d2d7edf47af241da656099b5d43110d00fb054b926b3ba71515a8e0fd831f68
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_243\request_source.sh | 95eaa9908941e999b38fde2aa54def24b96bb9862c08265bfd40a4dc194f4e3e
C05 | output | T5\cl829_mtr_formal_training_entry\exec\records\cpu_durable_243_recover04\ssh_log\0001_10.4.42.243\stdout.txt | regex "progress_rows": 20 | exactly 1
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\records\nuplan_membership_completed_243\complete.json | dacd43f8364519de8e523c821d0ec30175559fd736b4ed3342f6a07084862bbe
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\fetch_completed_nuplan_membership.py | 58158b09b4cc11439b8eb9fd5421147ba06ebcf098b472187270beec2737834d
C08 | line | T5\cl829_mtr_formal_training_entry\exec\build_membership.py | 84 | contains "seen_reference.intersection(ref_members)"
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\reference_order.py | 6f9af198d47e779c835e5c9d24c0423ee4685836a9168d049e9d68c6c51f8eee
N01 | nocode | 原作业身份与已存输出、读取范围和开放前提，不宣称独立大文件或数值复验
```
