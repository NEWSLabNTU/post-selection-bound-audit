# CL1045 补绑定回报：合同候选和原 R1 均已过闸

Tier 1 - 若误绑原始出处，合同里的科学数字会失去根；冻结前按原行复核可以恢复 [N01]。
Action: none

CL1045 两份获准原件摘要匹配，核对值未发现不一致。合同候选 v6 PASS，零旗标；R1 逐字节未变，原通过回执继续适用 [C01][C02][C04][C08][C09][C10][C12][C13]。

- 合同第 40 行：策略阶段登记第 127 行补绑批量；第 128 行补绑优化器，学习率科学记数法换算与正文相同，两个 beta 和快照步数也相同 [C01][C04][C12]。
- 第 41 行：原登记第 149 行的十个目标动作率按次序一一匹配 [C01][C04][C12]。
- 第 107 行：方案第 81、83 行分别绑定原章节号及两组前向次数，证明旧方案自己的表述，不把方案升格为登记 [C01][C04][C13]。

差异限于三行加标签和追加声明；去掉标签后正文完全一致。首轮门拒来自动作率声明内正则的字段分隔符，拒绝回执已留，修正仅涉及正则语法；最终脚本在实跑前已绑定记录 [C01][C02][C03][C04][C05][C06][C07]。没有新发现的未授权出处；未查看两份新增原件的目录兄弟文件，未送外审、未冻结、未读取真值 [N01]。

终审仍需回答：模型有种子未通过可用性门时，通过种子能否单独读取噪声或曲线？同一颗没有进行噪声读取，能否随后读曲线？本文不裁定 [C11]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.md | e914be0656e8ae70d225c8424dfc956b211d4d32b2e60fea8ec0d65b741c7d1c
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045_R2.txt | 1efaef862729df7e46ab8c9056b543083e23357ac8ce20d015196be1e536267d
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DIFF_CL1043_TO_CL1045_R2.diff | fd4e91115130b572edb00328aba3716206f9db0026b476378571c3facc3af3b6
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\CL1045_BYTE_CHECK_AND_BINDINGS_R2.txt | 4c0ff041a8bb5e56093884037b9aa8caceab916f225d101b7d937674735fea16
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\tools\check_and_bind_cl1045_r3.py | 0b778fbfe7a88c719bd34358d715de9d357a2cafb1a2fd2a45bfbc89e478c866
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\ACCEPTANCE_CL1045_R2.md | d6a9f1e5a433ed95f1efad9d2591efb5bf849c32209b8ecbc7d45e39088fb456
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1045.txt | cb2ed43b4f259ea9f3f4b3d6a932fbca63620c909ab3df805536e3feb1ac3f2f
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\R1_READER_SPEC_CANDIDATE_CL1043.md | 42d864987074835096c6865ea9764568376f9ce66a061db80035045d71a8e189
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\CLAIMS_R1_READER_SPEC_CANDIDATE_CL1043_2.txt | 46739c611b0fb756b02d7c1cfb5fd0a8c9ca115a95c9ef037acd8132d10090ca
C10 | sha | T5\cl1045_supp_cl1043_two_source_files\GATE_CL1045_SUPP_CL1043_TWO_SOURCE_FILES_r3.md | d11af7747582e4e15b00cc7cbd2616aad5a36df62304bef23c3f3425f15fce61
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\REPORT_CL1043_ASSEMBLY_AND_SOURCE_BINDINGS.md | c210c6c5d2613d46f7f86aeb55e4cea9bf0c48565ee8ba5d5d18c765b18591ab
C12 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C13 | sha | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 56d8d5df4e313294fa397ccb5739de4eea862cd3b8b6efebe71d96f6698d1b82
N01 | nocode | 执行范围、授权边界及恢复说明。
```
