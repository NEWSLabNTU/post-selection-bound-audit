# CL1207A｜单次事先安排的排程暂停，同一签字单的条件和核验续页 [C08][N01]
Tier 3 - A false restart basis can invalidate the training history. No live change.
Action: none

科研（9） · 2026-12-14 21:12 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
已核。负责人有条件签署 C08 的最终摘要，限定 142 GPU1 上 07 为 Wayformer nuPlan 留出前向的一次事先安排的排程暂停。这是登记外偏离。决定与 07 的验证或测试表现无关，原来三类理由保持不变。先补齐状态核验并交回。工程放行另核。没有修改原签字单、登记或服务器控制文件 [C07][C08][C15][N01]。

## 原 11 项逐项范围

| 项 | 142 合成 CPU 对照所见 | 说明 |
|---|---|---|
| 1 | B 受控停在第 1 轮末 | 终态、完成轮次、请求生效位 [C09][C10] |
| 2 | B 与连续 A 第 1 轮检查点相同 | 比较模型参数和缓冲、优化器、学习率调度器、随机状态、epoch、global_step，并核循环、回调及键集合 [C09][C10][C14][C15] |
| 3 | B 与 A 首轮步记录相同 | 按整行对齐训练记录 [C09][C10] |
| 4 | C 恢复后第 2 轮从批 0、步 3、样本序号 0 与 1 起 | 验证采样轮次、起点与顺序 [C09][C10] |
| 5 | C 与 A 第 2、3 轮相同 | 非空步记录、全段样本暴露次序和检查点分项摘要，含权重、AdamW 状态、LambdaLR 进度和随机状态 [C09][C10][C14][C15] |
| 6 | 漏恢复 Python 状态，比较失败 | 反例检出 [C09][C10] |
| 7 | 漏恢复 NumPy 状态，比较失败 | 反例检出 [C09][C10] |
| 8 | 漏恢复 Torch CPU 状态，比较失败 | 未走 CUDA 分支 [C01][C09][C10] |
| 9 | 漏恢复加载器生成器，比较失败 | 影响取样与工作进程随机性 [C09][C10] |
| 10 | 移位一批，样本与步骤比较失败 | 顺序错位检出 [C09][C10] |
| 11 | 恢复起始轮次写错，入口拒绝 | 元数据与父检查点不符 [C09][C10] |

已核补测。首跑和恢复入口的 entry_checkpoint.py 摘要相同。提取其第 46–63 行两个函数，241 GPU1 在 21:01:48–49 通过独立合成序列化回读。CUDA 状态张量及恢复后下一组 Python、NumPy、Torch、加载器和 CUDA 抽样均相同。07 正式配置精度 32-true，无活动缩放器。独立启用的合成 GradScaler 保存时比例 128、增长计数 1，恢复后下一次更新至 256、计数 0，与连续支一致。没有改 07 精度。该项只验证状态往返，没有执行完整 GPU 训练 [C01][C02][C07][C11][C12][C13]。

已核登记范围。CL675 第 26–29 行、CL676 和 CL829 的约束是严格确定性模式开启、绑定软件硬件、精度、随机源和环境。两个原生注意力自编算子不受严格报错机制覆盖，整体训练没有逐位复现承诺。**续跑未经真卡逐位验证**。CPU 测试和 241 单项补测不支持声称完整模型等价 [C03][C04][C05][C06][C07][C09][C11]。

## 实施时只追加本页附件，原文保留

- 在前向放行且 07 尚未初启时，先前向后初启，登记「未使用，作废」，不得把机会带到后续。若 07 已起，全部依 C08 的停、核、续约束。工程核验未通过不得发请求 [C08][N01]。
- 续接后保留停前最后 5 步和续跑最初 5 步的原始训练损失、轮批号、步号、学习率及对应记录摘要，少于 5 步注明全部可用记录。5 步是本次记录建议。按实际日志并排核对，禁止用训练曲线决定何时暂停或挑选检查点。非有限、异常跳变或无法判断时停止、保全并报告，不私定阈值或改结果 [C08][C14][N01]。
- 继续绑定 C08、请求、轮末原件、同源副本核验、停续时间和前向终态。当前状态为合成核验完成、未发生真实停续、未消耗此次例外。此页不批准正式入口或科学登记变更 [C08][C09][C11][N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\entry_checkpoint.py | 1ebb830f4264d4da9c97247c475bffdb4957f93559fc0135fe6cfbfdde9ca3b6
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\entry_determinism.py | 54e99293bec350ea6803cebbb2dce0008cc7d7240e23239bfea3c4c5a93eae4f
C04 | sha | T5\cl675_mtr_determinism_deviation_draft_r2\DEVIATION_DRAFT_MTR_DETERMINISM_20261127_r2.md | 817b12b48eae0f3a8e67216b0c354189c57f58da7bd71abbe4f2624f77630de4
C05 | sha | T5\cl676_supplement_01_to_deviation_draft_r2\SUPPLEMENT_01_TO_DEVIATION_DRAFT_r2.md | f303b76e33f695aa9ba76ea797eef8adbed84989bf7b9bcb649eefdcf786b2da
C06 | sha | T5\cl829_mtr_formal_training_entry\DISPATCH_CL829_MTR_FORMAL_TRAINING_ENTRY_r2.md | 2f57bffb7384b9d371c2f0f416a9d70a26a4b7cca09cd688662d1062873b89cd
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C08 | sha | T5\cl1207_mtr07_resume_equivalence_142\RULING_SIGN_CL1207_MTR07_ONE_SCHEDULED_PAUSE_r2.md | b849cb60996e49936c2c0d8e0219ded3e2e45f21c96c4329ccbe5d0b794801a6
C09 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2869_10.2.15.142\stdout.txt | 9b4e0509a06dcde863325f599aeb2a387333e799bcb1d0c89bacfe0b3e134561
C10 | sha | T5\cl1207_mtr07_resume_equivalence_142\test07.py | fe624e0153fec6288cf73ccbbebb6ed212920554764019d005f91fc70465b787
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8964_10.4.42.241\stdout.txt | 7ed2c8655d26bfe41737b08999ba408b484d4dc1d5ac81076f69bc957f7d820e
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8967_10.4.42.241\stdout.txt | 3c064c4b413db731743a0a09801897fa3cb8c73f2510d95643c73b23b4d2d36f
C12 | sha | T5\cl1207_mtr07_resume_equivalence_142\PLAN_CL1207A_CUDA_RNG_r3.md | 4505c50aeaf8ccba2a989f971365b6615029c649c8fe1c6eb56c65573529f586
C13 | sha | T5\cl1207_mtr07_resume_equivalence_142\rng241.sh | 0785c004c259df8c65a82048e5029af6790b73392c00bf70636ec12c8d583dc3
C14 | sha | T5\cl1207_mtr07_resume_equivalence_142\compare.py | d87fbe62e246fa7848dcc335ebb4762247ec4e1d956cdf56ecaaf8462aecc7f3
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
