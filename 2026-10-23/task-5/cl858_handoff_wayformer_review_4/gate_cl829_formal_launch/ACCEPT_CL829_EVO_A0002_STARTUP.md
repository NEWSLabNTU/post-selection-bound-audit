# CL829 EVO 迁移与 a0002 启动读回接受
Tier 2 - 启动身份错误会浪费正式训练；以已绑定配置、运行记录和保留原件恢复。
Action: none

接受本次迁移完成及正式启动读回；这是对既有放行执行结果的核对，不新增启动批准或测试。适用research-core、CL635现行纪律及v5。[C01][N01]

已独立核对报告全部sha声明及两份读回索引下所有返回文件的字节数、摘要；200份输入回执的目标路径、大小、摘要与冻结清单逐项相等。两份迁出台账、controller finished、wrapper exit_code=0齐全。实际迁移15784.90秒，约4小时23分钟。[C01][C02][C03]

三颗目标配置解析回执与原候选摘要相同。首颗进程自身run_record的配置摘要与launch_record一致，source_sha256与绑定源映射一致，身份为cl829-mtr-womd-s20261006-a0002。启动于12月3日03:02（台北），03:09保存的读回已到epoch 1 / batch_idx 154 / global_step 38；这是该快照的运行状态，不代表现在重新查询的进度。[C01][C04]

沿用既有执行安排：训练及逐轮PC副本继续，按既定2048微批和完整首轮计时更新两周总预算。早期速度改善不提前替代全轮工期判断；不减样本、轮数或改配方。不追加数值验收、训练基准或防护代码。[N01]

PC保存快照足够首颗40份参考大小的payload和既有余量。三颗静态保留的约4.04GB差额是后续容量安排，不据此暂停首颗，也不授权提前删除原件；沿用现有每次接收的实际空间核对与负责人既有收尾清理安排。[C01][N01]

关闭范围：迁移回执及冻结输入比较、两个路径承接台账、三颗目标解析、启动绑定、首批及首次更新、PC容量算术。科学验收与不变代码继承两份原放行。本次未作远端查询；完整轮吞吐、逐轮副本及三颗终态未交付，不作完成结论。[C01][N01]

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\STARTUP_CL829_WOMD_EVO_A0002.md | 3f617124c25f5436017ee5186f65e7a37daf06c1feb917a0d4338a0d05278c12
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\MIGRATION_COMPLETION_SUMMARY.json | 9048bf53b03a410478f4195ed33c0d938061f1db428bc190f316e10999b96326
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\concurrent_r2\completion_readback\COMPLETION_READBACK.json | 1eca843df879848b7a6603bbf123865b1d54896b471bbeb08623eda2ef349d7d
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\startup_evo_s20261006\STARTUP_READBACK.json | e4584e0f54f35b321a9efe5f9a903aead18744e203c71f2c4c3da301e4e8f47c
N01 | nocode | Acceptance scope and continuation of existing authorization; no new execution or changed scientific requirements.
```
