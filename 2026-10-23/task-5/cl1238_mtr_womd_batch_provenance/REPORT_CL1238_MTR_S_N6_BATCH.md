# CL1238 | MTR WOMD 主比较的批组成 · 只读核对 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 01:32 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 结论与范围 [N01]

已核。W2 的方向是 S(F0) − N6，比较的是两臂总收益，单位毫米。两臂共用同窗同颗的 S0。N6 使用该行并做下游修正；S 的替换行可能和 S0 在同一批，也可能在另一批。即使最终选中首批里的动作，后面批里的候选也可能参与竞争。不能把这两臂当成始终同批的配对。依据为 WOMD 登记第 360、429–434 行及读取器第 206–220、259–263 行。[C01][C02][C03][C04][C05][C06][C07][C08]

已核范围。只读正式生成源码、各颗现存的动作计数、登记、适配器与计分代码。CL1027 的 reader.py 第 1 行仍标为合成提供者，CL1152 记录的是接线证据。这页说明登记与代码中的预测来源，不宣称实际计分完成，未运行读取器、拟合、评估或重新前向。[C02][C03][C10][C11][C12][C13][C14][C15][N01]

## 从预测到账本行 [N01]

- 已核。editor.py 第 31–40 行和 reader.py 第 36、62–73 行要求，有可换入对象时除目标外 31 槽全占。每窗第 0 行为 S0，随后按槽依次删除，再按槽 o 从 1 到 31、候选 i 从 0 到 L−1 枚举替换。L 是窗外候选数。没有候选就没有替换行，此时槽也可能未满。[C03][C08]
- 已核。womd_throughput_gpu0.py 第 434–473、555、589 行逐窗从头按 128 行切，保留尾批，适配器逐批前向；adapter.py 第 69–71、89–91 行复核批长。替换的零基序号 g = 32 + (o−1)L + i，批号为向下取整 g/128。L 为 1–3 时全部替换和 S0 同批。L 至少为 4 时首批容纳 96 个替换，其余在后批。首批含删除动作，后批全是替换。证书路径是单行批，paired_mtr.py 第 97–106、120–131 行沿用正式选择，不能用证书替换主路径。[C03][C07][C08][C09][C10][C11]
- 已核。三颗正式行清单的下列序号有相同动作计数。由公式展开，4615 为 125 行，93 个替换全在首批。5660 为 218 行，186 个替换中 96 个同批、90 个后批。5304 为 993 行，961 个中 865 个后批。1162 为 838 行，806 个中 710 个后批。这是可选行分布，不代表实际被选比例。[C07][C08][C13][C14][C15][C18]

## 从账本行到两臂 [N01]

- 已核。reader.py 第 150–173、190–195、210–215 行按每个动作自己的分数取首选轨迹，S0 取 Y[0]。cl298_core.py 第 99–109、118–133、274–300 行仅在替换行中选取，cl259_core.py 第 157–167 行对同分取首个最大。出手后取已选行动量，未出手保留共同基准。这里的删除行不参与替换选择，仍参与首批的模型计算。[C03][C04][C05][C06][C07][C08]
- 已核。cl298_core.py 第 174、306–343、367–379 行及 cl259_core.py 第 84–125 行中，N6 通过分层查表、内积符号、步长与门槛构造修正；没有为 N6 再发一批 MTR 前向。两臂均从共同 C-eval 收益加各自增量。共同项在差值中相消，候选轨迹和决策上的数值变化仍可保留。噪声诊断的 N1 是另一条路径。[C01][C03][C04][C05][C06][C16][C17]

## 影响判断 [N01]

推断。位置、同行有效对象数、尾批长度随槽号、候选数而变，与两臂的用法有结构性关联。最大值选择、首选轨迹切换与是否出手的门槛都可能使误差不对称。不能预设零均值或只影响区间宽度；也不能由零幅坐标差直接推算 W2 偏差。具体选择频率、方向、幅度及是否影响结论均未测。保留正式与证书的原有区分，未改判据，未将待裁定段并入。[C01][C03][C04][C05][C08][C10][C11][C16][C17][N01]

```claims
C01 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C02 | sha | T5\cl1027_k31_womd_reader_line\DISPATCH_CL1027_K31_WOMD_READER_LINE.md | 9e5c6c7caa4700efb031760d1553008d29bc43dcee42ecbc7bf225d0410558b0
C03 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\candidate\reader.py | 62556a4b3b28f9fd964525111444e2304d688f43511eddaa1a2c8808d06ac497
C04 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C05 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C06 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C08 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\editor.py | 048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259
C09 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\label_free_entry\work\mtr_adapter.py | 34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\mtr\adapter.py | a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\mtr\paired_mtr.py | 89a0ae8501b96d78528e67f6e83860e109e06faf9e2a7574dea748c186cd2f6b
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1152_pc\STATUS_CL1152.md | 167564a117b183d532cb5ce86f9411cad6dc1d6db2c84f61251aa9169d15506d
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\s08_build_01\pkg_241_s08\formal_LEDGER_s08.jsonl | 0b0e27f8b08bf43f06bf2454e92543837f11107c61e364daa22d8deda2272e55
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_241\formal_LEDGER_s06.jsonl | 808d09961d7a1a2ad301e204dc64fd5d6c21b56eecb268ccc8e96afdc8a77a87
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1138_gpu1\build_03\pkg_133\formal_LEDGER_s07.jsonl | 3fb6de34ffcbdc414f468ba5ae400173bacaae84564c1003ffdc7fd57f01c2a4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1172_r_full\v3\verify_zero_seg.py | b81af91e817fb2526499fd6b8d0b29d0bc1c331bed6cedd2116688ebc99b4f12
C17 | sha | T5\cl1189_ruling_mtr_womd_zero_top1_last_batch\RULING_CL1189_MTR_WOMD_ZERO_TOP1_LAST_BATCH_AND_R_COUNT_RULES.md | 68d4af8dd0ffed2ffadc9a94dca66143d239de5dc1103d04ed2b0083bfe560e9
C18 | sha | T5\cl1237_mtr_zero_mechanism_241\SAMPLE_CL1237.json | 6b116d231f6ee79238272dbd7af2e306a9e5e78872ebc1e57146169347e9881e
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
