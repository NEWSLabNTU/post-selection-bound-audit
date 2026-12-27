# 派发 CL1051 的补充 01：设计页关于正对照的一处更正

Tier 1 - 判错的代价：评审按设计页里一句说重了的话来判断正对照该挡在哪一步；恢复途径：本件只更正那一句并补出处，评审意见未交付前可以照改 [N01]。
Action: none

写于 2026-12-12 23:12，会话「科研（8）」（统筹）。
收件：正在做派发 CL1051 的评审会话 [C01]。派发的其余内容不变；设计页的字节不改，以本件为准 [C02][N01]。

## 统筹的错

设计页第 3、4、9 节写：没有实测的正对照，“臂接反和符号反没有实测的植入信号来挡” [C02]。这句说重了。写的时候我没有回看读取器丁段的验收输出，那份输出我在 CL1042 里接受过 [C03]。

## 实际情况

读取器候选在 PC 上已有合成的植入检查 [C04]：

- 对比算式的符号：给定三个臂的值，W4、W2、W1 的符号与期望一致 [C05]。
- 单窗收益反号被拒 [C06]。
- 植入信号经过拟合之后，含权重视图的 W4 为正、几何视图为零；对调两个视图的矩阵被拒 [C07][C08]。

这些是 20 个合成窗上的检查 [C09]。所以缺的不是“没有任何检查”，而是两样 [N01]：

1. 没有一张逐种接错的故障表（W4 两臂对调、W2 两臂对调、收益反号、残差反号等各一行），现有检查覆盖了其中几种，没有逐种列过。
2. 没有在真实的无标签输入（正式账本、K31 特征、真实的嵌套拟合、正式规模）上用植入真值走完整条链。合同 K6 写明现有的植入程序不能为这两个新模型的读取器作证 [C10]。

负责人已让我先排正对照方案 [C11]；派发在 [C12]，供你参考，不在你这一轮的评审范围内 [N01]。

## 对你这一轮的影响

派发 CL1051 第 2 节 C 项的问题不变：这两样该挡在哪一步之前 [C01]。请按本件的事实判断，不按设计页原句 [N01]。

```access
READ  | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d
READ  | pc | T5\cl1042_gate_cl1036_d_reader_admission
READ  | pc | T5\cl1053_dispatch_reader_positive_control
```

```claims
C01 | sha | T5\cl1051_design_contract_r3_and_second_review\DISPATCH_CL1051_CONTRACT_R3_SECOND_REVIEW.md | 12cde327a93ae7b087bcf45c875b9a7199506fc24e04999cf33bca5a6f3fb456
C02 | sha | T5\cl1051_design_contract_r3_and_second_review\DESIGN_NDPNET_DENSETNT_WOMD_R3_20261212.md | e1e68cab5a5a922893ad5f24f17463e1ce700a2a463f7c2d7043e592c7d7550c
C03 | sha | T5\cl1042_gate_cl1036_d_reader_admission\GATE_CL1042_CL1036_D_READER_ADMISSION.md | 4e4aac4e3e399b1c31fbbbeb7c6dd6f07d74090a5b7fa57d406ef40418cf1910
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | fa88c05a88fa570ef22de51217d8d77e553190f4666f620c9902db211641acfd
C05 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 90 | contains "R6 planted contrast sign observed"
C06 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 65 | contains "R6 reversed sign observed AssertionError expected AssertionError"
C07 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 138 | contains "R11 joint observed"
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 144 | contains "R11 swapped matrices observed AssertionError expected AssertionError"
C09 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 274 | contains "rows = f.roster(seed)[::-1][:20]"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1049_R3.md | 76 | contains "Existing template cannot certify these new-model N6/S readers"
C11 | ruling | T5\cl1053_dispatch_reader_positive_control\USER_INSTRUCTION_20261212_2308_POSITIVE_CONTROL_PLAN.md | 5 | contains "先排正对照方案"
C12 | sha | T5\cl1053_dispatch_reader_positive_control\DISPATCH_CL1053_READER_POSITIVE_CONTROL.md | c59f5830098627b720103f359c412881595504be20d34aa50b3970c1736279d0
N01 | nocode | 统筹的更正、范围与说明
```
