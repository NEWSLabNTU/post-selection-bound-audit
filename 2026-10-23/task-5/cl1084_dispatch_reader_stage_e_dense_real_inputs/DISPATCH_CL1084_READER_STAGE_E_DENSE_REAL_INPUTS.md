# 派发 CL1084：31 槽 WOMD 读取器戊段，DenseTNT 先行，接真实账本的格式，列清主读取还缺的输入 [C01]

Tier 1 - 判错的代价是读取器带着没接过真实格式的适配去读评估真值，那一颗的读取作废；恢复途径：本段全部在 PC 上做，不连服务器，不读真值，可以重做 [N01]。
Action: run [C02]

写于 2026-12-13 12:33，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `REPORT_CL1036_D.md` 的会话（AutoBot WOMD 读真值审查，读取线）[C01]。
转发即可执行。本件不含读真值、写访问记录、连服务器的任何授权 [N01]。

## 0 为什么现在做，先做哪一个

- 负责人 12-11 19:27 定：先把论文主线、结论主句做好，再补辅助实验 [C26]。主线句后半要每个模型的 W4、W2，前半要安慰剂比值，都出自每颗种子的主读取 [C03]。
- DenseTNT 的三颗正式主账本已经齐了，第三颗今天 11:54 在 133 上结束并读回通过 [C04]。合同 r3 和读取器条目 R1 已冻结 [C05][C06]。所以 DenseTNT 是离主读取最近的一个模型，本段先做它；NDPNet 第三颗账本估明早结束，共用同一条数据库路径，接着做 [N01]。
- 你在丁段之后停下等我，这一等是我的延误 [C07]。丁段时我写过“规格修订文字等我读完规格 v0.3 再写”，现在撤回这条限制：修订文字你可以起草，我读完再过门，见 E-8 [C08][N01]。
- 噪声读取、曲线读取的准入与评分属辅助，本段不做 [N01]。

## 1 现在做（PC 上；一口气做完；工程问题自己修）

期望值由你的验收计划从条文、代码或原始输出读出，我只写性质 [N02]。

| 编号 | 性质 | 它保护什么 | 检查要能判为不过的情形 |
|---|---|---|---|
| E-1 | 主读取的数据库适配按两线真实写出的格式读：元数据键、以窗口与动作为复合主键的预测表、六路六十帧世界坐标、六个原生分数、首个最大值下标 [C09]。动作按数值 i、j 和真实名单对齐 [C10]。全集序号从 cache 按 ID 补回 [C11]。原生分数不走概率归一 [C12] | 丁段的适配是按仿造字段写的，没有碰过真实格式 [C13] | 按字符串序排动作 [C30]。坐标块长度不对的一行 [C30]。元数据里的检查点摘要与回执不同 [C30] |
| E-2 | 用 PC 上已有的真实无标签行把 E-1 走一遍：三颗各 5,858 个原生行，都能读出、有限、首个最大值下标与存的相符 [C14][C15] | 适配在真实字节上跑过，而不止在仿造库上 [N02] | 无 [N02] |
| E-3 | 主读取写出的东西照 R1-3：带键的各视图逐场景臂收益、可用性门结果、折号与最终次序身份、共用重抽身份、各次比值的分子分母；不写真值坐标和逐帧误差 [C16] | 联合与以后的噪声联合不必重读真值 [C16] | 写出里混进一列逐帧误差 [C30] |
| E-4 | K31 的计数贯穿读前与读内：菜单按 31 槽的物理名单，不沿用 14 槽常数 [C17] | 菜单形状错了，W4、W2 的含义就变了 [C17] | 把槽位数写回 14 [C30] |
| E-5 | 没有训练侧 C-train 表时，主读取照常算 W4、W2 与安慰剂比值，W3 记为不可得；不用零表代替 [C18] | 合同写明不得用假表 [C18] | 给一张全零的表而程序照算出 W3 [C30] |
| E-6 | 导入挪到访问预留之前（丁段带下来的那一条）[C19] | 导入失败不占用一次访问 [C19] | 无 [N02] |
| E-7 | **主读取输入清单**（一份文件）：DenseTNT 一颗种子的主读取入口要消费的每一样输入，逐行写：是什么、谁产出、现在在哪台机器的哪个路径（知道就写，并注明出处文件）、摘要怎么绑、还缺不缺。至少覆盖：三颗主账本与回执、动作表、窗口名单与 cache、历史与上下文特征、折表、真值源与定位表、可用性门所需的量、C-train 表 [C20][C21] | 我据此一次性向各线要齐东西，不让正式那次才发现缺件 [N02] | 无 [N02] |
| E-8 | 两个新模型的读取器规格修订文字，按 R1-1 至 R1-7 起草，新文件名带候选字样，不改已签规格的字节 [C06] | R1 写明这些条目要写进规格修订 [C06] | 无 [N02] |
| E-9 | 正对照的全规模方案（一页）：照合同 K6 的要求写明植入关系、独立的判定器、打断信号的对照、逐故障表，以及走放行入口的整链顺序；用丙、丁段和正交那一轮已有的证据填逐故障表，标出哪些故障还没有证据 [C22][C23] | 负责人 12-12 定：每个模型首次主线读取前必须做完正对照 [C24] | 无 [N02] |

说明 [N01]：
- PC 上那三份真实无标签行是 118 上跑出来的原生行，格式与 133 的正式账本相同，数值不是正式账本的数值；它们只用来验证适配，不用来算任何读数 [C14]。
- 真值在哪台机器、读取器在哪里跑、29 GB 一颗的账本怎么到读取器手里，我现在定不了，要等 E-7 的清单。我的约束只有一条：真值不往别的机器复制，账本可以做成带摘要绑定的无标签抽取件再传 [N01]。你在 E-7 里写出你建议的做法、抽取件的大小估计和它依据什么 [N01]。
- MTR 与 Wayformer 的适配本段不做 [N01]。
- 丁段带下来的另两条（噪声准入的一个负例、可用性门不过时噪声与曲线的准入）属辅助，排在本段之后 [N01]。

**不做** [N01]：不连服务器；不读、不列真值、封存件、访问日志和受禁目录；不改 dev35、冻结的合同与 R1、任何已签或已推送文件的字节；不删任何东西。

**工程问题** [N01]：路径、环境、你自己的脚本和检查的毛病，自己修了接着做，次数不限，逐次列出。停下来报的只有：要改判据或登记的量；要碰上面“不做”里的东西；原因说不清。

## 2 要交的

1. 验收计划（上表每条一行；摘要记在第一次运行之前）[C30]。
2. 新候选与检查器，各自的摘要；E-2 的原始输出 [N01]。
3. E-7 的输入清单；E-8 的修订文字候选；E-9 的方案页 [N01]。
4. 到正式读取 DenseTNT 第一颗还差的步骤，按先后列出，每步写谁做、要多久、依据什么 [N01]。
5. 自行修复清单 [N01]。

交付末尾附 claims 块并通过 commit_gate。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注（缺 C 或 N 标签、期望词或代码断言未标、手写时刻），算工程问题，不属纪律 A 第 6 类：补上标签，或改写措辞而不改实质与判据，重新过闸，保留被拒的回执，并列出改了哪几行。出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C25]。

## 3 我读了什么

- 全文：R1 冻结件；你的乙段设计页、丁段报告、甲段附表（NDPNet 与 DenseTNT）；DenseTNT 第三颗账本的交付及其两份记录的关键行 [C06][C01][C20][C04]。
- 部分：合同 r3 冻结件的控制表与读取次序表 [C05]。
- 没读：读取器规格 v0.3 正文（我仍欠，E-8 过门之前读完）；dev35 主读取的完整调用路径；你的候选代码；丙段与正交那一轮的原始输出 [N01]。

```access
READ   | pc  | T5\cl1084_dispatch_reader_stage_e_dense_real_inputs
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_s0pre118\rows
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
READ   | pc  | T5\cl436_womd_reader_implementation
WRITE  | pc  | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\*
```

```claims
C01 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | cfde9557184d0c2d7a833e546e975a7aea6d4b208ec4f609ac9cf427fd8617e7
C02 | exec | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\candidate\accept.py | 9f77c511ade38af8810dea84345e64381b6f60cc95ab0bdf04ae7f01da0bdef4
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "it has no noise-product prerequisite"
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C07 | sha | T5\cl1042_gate_cl1036_d_reader_admission\GATE_CL1042_CL1036_D_READER_ADMISSION.md | 4e4aac4e3e399b1c31fbbbeb7c6dd6f07d74090a5b7fa57d406ef40418cf1910
C08 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | 44 | contains "没有修订规格"
C09 | line | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | 21 | contains "little-endian float64、6×60×2"
C10 | line | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | 20 | contains "禁用 SQLite 字符串顺序"
C11 | line | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | 27 | contains "两线须从 cache 补回该序号"
C12 | line | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | 22 | contains "不得走原概率归一检查后冒充概率"
C13 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\REPORT_CL1036_D.md | 42 | contains "均未核真实账本"
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 8044aa5274ce836aa48b4a9e136cf3a8afca3bb61b02241b540e69ba3b6c63bf
C15 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 11 | contains "不写真值坐标或逐帧误差向量"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 9 | contains "不能沿用旧常数或只改 reshape"
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 115 | contains "without a dummy table"
C19 | sha | T5\cl1042_gate_cl1036_d_reader_admission\GATE_CL1042_CL1036_D_READER_ADMISSION.md | 4e4aac4e3e399b1c31fbbbeb7c6dd6f07d74090a5b7fa57d406ef40418cf1910
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | bb281fec895c0fdc84fdd0d858bc54ce867a820a058c98091509721e7a580ac4
C21 | line | T5\cl436_womd_reader_implementation\k31_cl1027\nd\ND_APPENDIX.md | 31 | contains "历史 pb.gz 不能提供真值"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 76 | contains "require the positive control approved for that access stage"
C23 | sha | T5\cl1061_gate_cl1056_reader_positive_control_pc\GATE_CL1061_CL1056_READER_POSITIVE_CONTROL_PC.md | 7869eacb123dc4954c9da97afaaef418b5448e1be9365cc9ef2a9ee47f64c65f
C24 | sha | T5\cl1054_dispatch_contract_r3_second_review_edits\USER_INSTRUCTION_20261212_2329_POSITIVE_CONTROL_BEFORE_MAIN_READ.md | af2e51411487691e2840e504b2ef4f8408e0c0e6b84739b40b3f0b5791d0ce39
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C26 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C30 | plan | CL1084.E-1:E-9
N01 | nocode | 统筹的把关结论、决定、要求、范围与阅读说明
N02 | nonacceptance | 此句说明性质的用途或分工，不是验收条目
```
