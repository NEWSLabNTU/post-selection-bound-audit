# 补充 CL1045：把关 CL1043 的读取范围加两份出处文件（准，只读这两份）

Tier 1 - 判错的代价：合同候选里的数字绑到了不对的出处，终审多一轮；恢复途径：候选未冻结，绑定可以重做 [N01]。
Action: none

写于 2026-12-12 21:59，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1041_ASSEMBLY_AND_REVIEW_QUESTIONS.md` 的会话（合同 r3 起草线）[C01]。

- 本件取代同目录未发出的 `GATE_CL1045_SUPP_CL1043_TWO_SOURCE_FILES.md`及其 `_r2`（两次过门被拒：同一处行号引用的标签缺失、随后放在句号之外），只动了那一个标签 [N01]。
- **转发即可执行。** 本件是把关 CL1043 的补充，那一件的各条继续有效，本件只加读取范围 [C02]。
- **支撑的论文句：** WOMD 上各模型读数所依据的分析合同 [N01]。

## 0 统筹的错

把关 CL1043 要求每个数字绑到出处，访问块却没有列全出处所在的文件 [C02]。你停下来问是对的 [N01]。

## 1 答复

**准。** 这两份文件可以读，只用来补绑定 [N01]：

1. 策略阶段登记冻结件 [C03]。候选第 40 行的优化器参数与快照步数出自它的第 128 行 [C04][C05]。
2. NDPNet 与 DenseTNT 的打分前方案 [C06]。候选第 107 行那句话说的是“方案 2.4 含 O 的对应数”，所以绑到方案本身那一行是对的出处 [C07][C08]。

限制 [N01]：

- 只读这两个文件。它们所在目录里的其他文件不在范围内，包括方案目录里的台账快照。
- 绑定前先核文件摘要等于本件 claims 里的值；不等就停下。
- 出处的数值与候选不同：照把关 CL1043 的 B-3 停下并列出，不改数字 [C02]。
- 方案不是登记。第 107 行的绑定只证明“方案里写的是这个数”，不把它当成登记值；句子的措辞不要因此加强 [C07]。
- 再遇到范围外的出处：把它们一次列全（文件、候选行、要绑的数），其余绑定继续做，不用为每一份单独停。

不送审、不冻结，照旧 [C02]。

## 2 照旧的规矩

- 本件旁边要有 CLAIMS 文件，末行是 RESULT: PASS，记录的摘要等于你收到的字节；否则停下 [N01]。
- commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。
- 我读了：两份文件里与上面两行相关的命中行，候选第 40、107 行。没读：两份文件的其余部分 [N01]。

```access
READ  | pc | T5\cl1045_supp_cl1043_two_source_files
READ  | pc | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md
READ  | pc | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1041_ASSEMBLY_AND_REVIEW_QUESTIONS.md | 66a30cf021ce1a832125f78fc3c6171e856f2e375245d39741810b0554ad8db0
C02 | sha | T5\cl1043_ruling_contract_r3_candidate_tags\GATE_CL1043_CONTRACT_R3_ASSEMBLY_AND_TAGS.md | b9daabcf93b82b17dd8c9ac5ca29eb11dec0b330d3bd677fc9d98cec8c89e31d
C03 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.md | 40 | contains "AdamW lr=0.001"
C05 | line | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 128 | contains "AdamW"
C06 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1041_R2.md | 107 | contains "方案 2.4 含 O 的对应数"
C08 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 81 | contains "### 2.4 成本"
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
```
