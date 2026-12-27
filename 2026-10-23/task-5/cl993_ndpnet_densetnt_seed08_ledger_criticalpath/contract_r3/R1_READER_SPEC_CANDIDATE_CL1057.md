# NDPNet and DenseTNT WOMD reader specification — companion to r3

Tier 1 - Text specification; any correction remains documentary [N01].
Action: none
Kind: version-page

这些条目写进新模型读取器的规格修订，不进合同正文 [C203]。

- **R1-1 K31 菜单形状、身份、原生分数**：按 K31 的物理名单和顺序贯穿读前、读内计数和种子对连接；逐抽核 N1b 的 31 个角；候选数对齐版读前和评分使用 K2 同一抽次，不能沿用旧常数或只改 reshape [C82][C74][C461][C462][C463]。保留 D、U1、U32、Uall 与随机流 [C14]。原生分数核有限性和第一个最大值，不检和为一；保留逐模态 ADE 与 minADE；原概率类输出仍不可用 [C464][C465]。
- **R1-2 item 12 之后的 S5/S6 钩子**：照 v0.10 的 S1 计算段 [C85]；供体用 item 12 的实际抽取 [C99]；site_index 取 5、6 [C92]；输出只经规格修订新增的行，结构照 S1 的 273–286 号行，换站点名与 site_index [C77][C78][C86]。
- **R1-3 主读取入口（每颗一次）**：进入前对每颗保留的种子核 T1/E8 适用的主账本、回执及摘要绑定。模型若走 E8 事前后备，另外要求事前入账的决定和适用签核，并恢复合同指定的 r2 范围 [C210][C524]。不等待噪声或曲线 [C458]。按 T1 存场景键、动作键、逐动作 ADE、胜者与弃权记录、逐窗 U32 与登记的汇总标量；另存带键的各视图逐场景臂收益、可用性门结果、折号及最终次序身份、共用重抽身份与各次比值的分子分母。不写真值坐标或逐帧误差向量 [C66][C466]。
- **R1-4 第二次噪声读取与第三次曲线读取，两个独立入口**：各核本阶段适用的闸回执及摘要绑定。T3 核本模型三颗通过回执、逐颗四件的准确封存和列名、独立放行与访问项；在打开本颗噪声读取前，先核它的 T1 已完成且已过可用性门；另核模型级门和本次独立放行，不等曲线、不含 O [C216][C525]。只评 N1/N1b 0.1 m 和 N2 0.01/0.1 m [C310][C311]。共用比较核与 T1 同序的最终场景和动作身份 [C467]；输出扰动账本获准的键和逐动作 ADE 给第 1a 步，不写真值坐标 [C225][C226]。候选数匹配只取最终评分窗中 L ≥ 32 者，复用原 U32 行及其原区间 [C452][C453]。第 9 项高支用合同 K31 句式，按达标方法填入，并在仅 N1b 达标时附对应限定；其余 A04 句子不变 [C468]。T4 核三颗回执及独立签核、事前确定并封存列名的曲线范围；在访问前核本颗已通过 T1 以及本颗自己的非空、具名并封存的曲线范围。默认本颗获准的噪声读成功才开；若本颗噪声读省略、负责人另裁顺序，披露这一例外，不免其余任何门，也不能把中断改算省略 [C526]。不补读迟到产物，不开空范围；曲线读取只写获准标量和键 [C66][C526]；跨种子只用已保存的获准键和标量，不写真值坐标或逐帧误差向量 [C66][C217][C525][C526]。展示 N1/N1b 0.3、1.0、3.0 m [C312][C313][C314]。
- **R1-5 联合**：仅在三颗路径上等三颗主读成功齐备；事前获签核的 E8 后备依恢复的 r2 范围，不等第三颗 [C524]。主联合只用签收的主产物，出 W、可解读种子对、第 11 项、有定义的原 T 与投影汇总，不依赖噪声 [C458][C469][C470]。每颗噪声输入有成文处置后，再用保存的键和标量另算噪声联合及有定义的 T′、S′，遵循 K3b 的完整性停止优先级，不重读真值 [C02][C66][C454][C455]。曲线按 T2 保留逐颗量和区间；三颗均过门且有定义的算术平均另报点值，否则记不可用、不作子集平均。只用已存标量，不重算噪声读法 [C217][C219][C456][C457]。
- **R1-6 访问记录**：每颗的主读取、噪声读取、曲线读取分三种，各为独立放行和访问条目，写明类型；未放行或不适用的不产生该类访问记录。按 T2，仅当比较的双方都发生时披露先后；否则标明未发生的事件及原因，不为未执行的读取建访问条目 [C527]。
- **R1-7 种子表**：`common.py` 第 13 行的三颗种子与顺序不变，item 12 的 sidx 照它取 [C81]。

```claims
C57 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1855_NOISE_SCOPE.md | 5 | contains "都同意，尽快安排"
C58 | ruling | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 5 | contains "先把论文主线，结论主句给做好，再补充辅助实验"
C60 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 55 | contains "原生、全部合法删除、全部合法替换"
C65 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "WOMD 上不另开读取"
C66 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "每颗种子读一次"
C74 | output | T5\cl991_ndpnet_densetnt_prescoring_proposal\outputs\K31_COUNTS.txt | regex ^S0 5858 D 148468 R 2996460 O 148468 total 3299254 | exactly 1
C77 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 28 | contains "273 · S1 · L"
C78 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 41 | contains "286 · S1 · Identity"
C81 | line | T5\cl436_womd_reader_implementation\code\womdr\common.py | 13 | contains "SEEDS = (20261006, 20261007, 20261008)"
C82 | line | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 80 | contains "reshape(14, L)"
C83 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 54 | contains "three completed seed status records are required"
C85 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 151 | contains "A new hook after item 12"
C86 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\governing\projection_sign\ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 153 | contains "Outputs are written only through rows added"
C92 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 98 | contains "\| site_index \| 5 \| 6 \|"
C99 | line | T5\cl991_ndpnet_densetnt_prescoring_proposal\PROPOSAL_NDPNET_DENSETNT_PRESCORING_20261206.md | 103 | contains "直接用该模型 item 12a 实际抽到的供体，不重抽"
C203 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\CRITICAL_PATH_NDPNET_DENSETNT_20261206.md | 72 | contains "R1 新模型读取器"
N04 | nocode | A joint step for the noise readings that the reader does not have yet; a specification item, not an assertion about code.
C02 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C14 | sha | T5\cl436_womd_reader_implementation\code\womdr\items18.py | 0d06e9c3d0bf69a2d6643596bd19456eee9ead89a7b390dab67e021122a1cb3a
C210 | sha | T5\cl1026_contract_r3_review\REVIEW_CL1026_CONTRACT_R3_DRAFT_r2.md | d90c18844ef04a37afef9fb417e837d4dde754f5801aba77747499f9e543a618
C216 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 564 | contains "对三颗种子都有签收的通过回执"
C217 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
N01 | nocode | Candidate specification, not an execution or access order.
C225 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 217 | contains "将选定的原动作以同一身份在 B 的 ε 扰动账本上兑现"
C226 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "写出获准的场景键、动作键与逐动作 ADE 标量"
C310 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{14}(0\.1) | 0.1 | exact | single
C311 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 54 | ^.{14}(0\.01) | 0.01 | exact | single
C312 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{19}(0\.3) | 0.3 | exact | single
C313 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{24}(1\.0) | 1.0 | exact | single
C314 | value | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 42 | ^.{29}(3\.0) | 3.0 | exact | single
C452 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 408 | contains "并列冻结版第 5 项对应的 U32 行及其原有区间"
C453 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 558 | contains "得到最终评估窗口集"
C454 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 226 | contains "因输入缺失而无法连接时"
C455 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 232 | contains "牵涉原输入时，先要用户裁定"
C456 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 406 | contains "第 9、10 项每颗种子的量用 98.75%"
C457 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 407 | contains "第 9、10 项三颗种子的算术平均"
C458 | line | T5\cl436_womd_reader_implementation\k31_cl1027\cl1036_d\records\run1_raw.txt | 111 | contains "R8 joint input paths observed ['NDPNet/main/20261006.access'"
C461 | line | T5\cl436_womd_reader_implementation\code\womdr\seed_main.py | 224 | contains "1 + n_occ + 14 * L + n_occ"
C462 | line | T5\cl436_womd_reader_implementation\code\womdr\receipts.py | 429 | contains "14 * tot['sum_kL']"
C463 | line | T5\cl436_womd_reader_implementation\code\womdr\noise.py | 356 | contains "(q < 448)"
C464 | line | T5\cl436_womd_reader_implementation\code\womdr\preflight.py | 131 | contains "np.argmax(p, axis="
C465 | line | T5\cl436_womd_reader_implementation\code\womdr\scoring.py | 56 | contains "stored probabilities do not sum to one"
C466 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 557 | contains "逐窗、逐动作的 ADE 标量与各臂的逐窗收益"
C467 | line | T5\cl436_womd_reader_implementation\code\womdr\joint_main.py | 185 | contains "ordered_ids_sha256"
C468 | line | T5\cl436_womd_reader_implementation\code\womdr\readings.py | 522 | contains "txt = F.quote(244)"
C469 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 389 | contains "它由同一批窗口算出"
C470 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 234 | contains "输入的状态之后"
C524 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 62 | contains "Restore r2 lines"
C525 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 103 | contains "before any T3 access"
C526 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 104 | contains "it changes no other gate"
C527 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\WOMD_ANALYSIS_CONTRACT_R3_CANDIDATE_CL1054.md | 102 | contains "only for pairs of events that occurred"
```
