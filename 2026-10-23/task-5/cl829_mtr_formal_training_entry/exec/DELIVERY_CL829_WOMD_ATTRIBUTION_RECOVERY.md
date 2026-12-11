# CL829：WOMD 既有归因作业收尾

Tier 1 - 若把归因结果误当正式成员清单，会改变后续训练人群；保留原作业与结果，成员冻结另作核对。
Action: none
写于 2026-12-01 20:55。依据恢复补充的既有 CPU 作业自然完成与只读收尾范围；核对纪律 v4、提交检查 v5。[C01][C02]

241 原作业 PID 192586 已自然结束，退出码为 0，绑定源字节与原请求相符；服务端退出回执的完成时间是 `2026-12-01T12:52:54.558078+00:00`。本轮没有重发扫描请求，也没有发进程信号。[C03][C04][N01]

| 已存输出中的量 | 观察值 |
|---|---:|
| 分片数 | 100 |
| CL211 参照记录 | 486,484 |
| MTR 构建记录 | 486,991 |
| 参照侧缺失物理身份 | 0 |
| 额外 MTR 物理对象／表行数 | 507 |
| 原脚本描述性归因 | yes: 507 |

上述量来自取回的完整原 stdout、汇总与 TSV 的相互核对；源端日志摘要、传输文件摘要及表行数均由已保存的收尾脚本比较。两个身份字段沿用原脚本。额外对象的 yes 表示关联到 CL211 跳过的场景；不据此决定训练成员。[C03][C05][C06][C07][C08][N01]

本次只读取回既定输出与日志，没有再读 H5 或训练标签。WOMD 的正式物理成员映射、全局重复核对及三种正式次序清单仍未由本次交付产生，不能把归因完成等同于该项冻结完成；不触发成员扫描、聚类或 GPU 流水线。[C05][C09][N01]

第 0 步与收尾前提：恢复补充及相邻回执已核；源请求、原脚本、只读状态 stdout、退出回执、完整取回结果及收尾比较器按前提关闭。范围来源是补充 01 的运行后取回要求及本次恢复补充；当前未读取外部缓存、开发/留出/评估数据，也未验收新的 GPU 候选。[C01][C03][C04][C05][C08][C09][N01]

原始文件位于本任务 `records/womd_attribution_completed_241/`，含 summary、TSV、完整 stdout/stderr 和源退出回执；生产端仍是原 CPU 作业。恢复材料的命令扫描没有覆盖这次随后发生的取回请求，后者的原始脚本与 SSH 回执单独保存在同一收尾目录；读取代码为标准库文件读取、摘要与编码，没有启动源扫描。[C05][C09][N01]

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_scope\SUPPLEMENT_CL829_WRITE_SCOPE_RECOVERY.md | 2c2ee158faee4a880092000789e474323dcdf9ffe2be9e528056f3ee6127bfd0
C02 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_attribution_completed_241\source_exit.json | 1e426b74354a603a7fe303ae0211068ce6002aefd583d663803dbf30c671a5d4
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cpu_timeout_retry_durable_241\request_source.sh | fb54486213434481d8447d8b5ef86e56897ce577de95c3d302b50b0f9fb90030
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\fetch_completed_womd_attribution.py | 77c195eadf20e019607313bfb8303cbc16f0cd5a5469cf27a003839d0a92e2ae
C06 | output | T5\cl829_mtr_formal_training_entry\exec\records\womd_completed_readback.txt | regex "cl211_only_keys": 0 | exactly 1
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_attribution_completed_241\summary.json | 99d19184db1967d98183e1f8f1772b08b1f676e081663fd8488281ac41238544
C08 | sha | T5\cl722_mtr_trial_dispatch\supp06_womd_train_extra_keys_241.py | d62cdc9a86c55a10b5af327587859481f41dc0f1baf5585065663a7384f643b3
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\womd_attribution_completed_241\womd_extra_mtr_training_keys.tsv | 0e8e99a1a88e3e64f2de7f1048f7aa69e0966ba8c7435e778ef6d0cb8266958d
N01 | nocode | 执行记录、保存输出的解释及本次未作项目，不宣称其他候选实现已通过
```
