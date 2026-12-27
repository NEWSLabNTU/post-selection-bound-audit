# EVIDENCE CL1017-20：MTR nuPlan 07、08 这两次训练之后要用到、只能在运行中留下的东西 [C01]

Tier 2 - 判错的代价是训练跑完却缺登记要的检查点身份、尝试谱系或卡型记录，事后补不回来；恢复途径：开训前逐行查清由谁写下 [N01]。
Action: none

写于 2026-12-12 12:15，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要它 | 是什么 | 由谁写 | 只在何时能得到 | 怎么核 | 状态 |
|---|---|---|---|---|---|
| 登记：用指定运行第 40 轮完成时的检查点，保留尝试谱系 [C02] | 第 40 轮检查点及逐轮 NAS 副本 | 训练入口，配置的副本字段；与 06 相同，只换了种子路径 [C03] | 训练进行中，逐轮 | 06 已有 40 份 NAS 发布回执作先例 [C04] | 由运行保留 |
| 登记：每颗的身份、尝试与轮次谱系、源与归档摘要、回执 [C05] | 运行身份 a0001、配置摘要、runner.json、training.json、terminal.json | 启动器 [C06]、训练入口 | 开训时与结束时 | 07/08 配置里的身份字段只换了种子 [C07] | 由运行保留 |
| 负责人 12-06：附录逐颗写训练卡型 [C08] | 准入记录中的卡身份，08 含 MIG 是否在列 | 启动器写 admission.json [C09] | 开训前一刻 | 读 admission.json | 开训时取得 |
| 修订件 f675e90e：MIG 上补验收 [C10] | ACCEPTANCE_RESULT.json 与 NAS 归档 | accept_mig08.py [C11] | 开训前 | 链只认 PASS 才往下走 [C12] | 开训前取得 |
| 登记里没有要求初始权重的条款 | — | — | — | 我在签名稿中检索 initial，没有这类条款 [N01] | 不需要 |

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec
READ   | pc  | T5\cl858_handoff_wayformer_review_4
READ   | pc  | T5\cl1017_ndp08_243_and_118_reuse
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\DELIVERY_CL1017_19_A_MTR0708_CHAINS_20261212.md | 53c234cce10ed2be9aa240b7d24a27f6e81830597633defff7c0fd8b07ec058b
C02 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 75 | contains "use the checkpoint at completion of epoch 40 of its predesignated run"
C03 | output | T5\cl1017_ndp08_243_and_118_reuse\CONFIG_DIFF_MTR_NUPLAN_06_07_08_20261212.txt | regex mtr\.replica\.path | exactly 1
C04 | line | T5\cl829_mtr_formal_training_entry\exec\server_todo_20261211\SERVER_TODO_BEFORE_1229_MTR_NUPLAN_20261211.md | 22 | contains "已完成，40/40 轮"
C05 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 364 | contains "Original executor returns designation, attempt/epoch lineage, source/archive hashes and receipts"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 84 | contains "start_new_session=True"
C07 | output | T5\cl1017_ndp08_243_and_118_reuse\CONFIG_DIFF_MTR_NUPLAN_06_07_08_20261212.txt | regex fields\.run_identity\.value | exactly 1
C08 | line | T5\cl829_mtr_formal_training_entry\exec\nuplan_chain_estimate_20261211\records\LEDGER_SNAPSHOT_20261211_1200.txt | 7317 | contains "允许 MTR nuPlan 08 在 MIG 上训，论文附录逐颗写明训练卡型"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\launchers\launch_08_a0001.py | 47 | contains "save('admission.json'"
C10 | sha | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\tools\accept_mig08.py | 90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_chains_20261212\package_r1\chain_mtr.py | 194 | contains "if res.get('result') != 'PASS':"
N01 | nocode | 统筹对证据行的判断
```
