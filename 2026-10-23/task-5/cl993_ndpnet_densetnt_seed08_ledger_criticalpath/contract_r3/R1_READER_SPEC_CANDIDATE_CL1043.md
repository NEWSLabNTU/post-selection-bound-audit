# CL1041 R1 reader specification companion candidate

Tier 1 - Text specification; any correction remains documentary [N01].
Action: none
Kind: version-page

这些条目写进新模型读取器的规格修订，不进合同正文 [C203]。

- **R1-1 items18 的菜单形状**：`items18.py` 第 80 行写死 `reshape(14, L)` [C82]。新模型按登记的物理身份把替换收益排成 31 × L（可替换窗的占用槽位都是 31 个）[C74]；D、U1、U32、Uall 的定义与随机流不变 [C14]。
- **R1-2 item 12 之后的 S5/S6 钩子**：照 v0.10 的 S1 计算段 [C85]；供体用 item 12 的实际抽取 [C99]；site_index 取 5、6 [C92]；输出只经规格修订新增的行，结构照 S1 的 273–286 号行，换站点名与 site_index [C77][C78][C86]。
- **R1-3 主读取入口（每颗一次）**：进入前核 T1/E8 的模型级主账本回读，或负责人预先入账的两种子后备与相应签核；算 T1 的范围；[C210] 写出噪声读取与跨种子所需的标量：场景键、动作键、逐动作 ADE 标量、各颗赢家与弃权记录、资格与最终窗口名单、逐窗 U32 值、登记的汇总标量；照 A04 第 8 节第 4 条，不写真值坐标与逐帧误差向量 [C66]。
- **R1-4 第二次噪声读取与第三次曲线读取，两个独立入口**：[C219][C220] 噪声入口在本颗主读取之后。第一颗打开前核本模型三颗闸签收的通过回执、读法子集正幅封存摘要与逐颗清单，以及独立放行和访问项；只评分封存列名的 N1/N1b 0.1 m 与 N2 0.01/0.1 m，不等曲线、不含 O，按登记照旧算读法及其候选数匹配版 [C60][C02][C216][C310][C311]。噪声入口写出扰动账本上的场景键、动作键和逐动作 ADE 标量，供第 1a 步跨种子取数，不写真值坐标 [C225][C226]。曲线入口在本颗噪声读取之后。第一颗打开前核本模型三颗闸通过回执与清单内曲线块的封存摘要、曲线单独放行和访问项；只评分封存列名的 N1/N1b 0.3、1.0、3.0 m 展示块，曲线不进读法[C312][C313][C314]。若缺块，放行前按与已见读数无关的规则确定范围；未封存列名的产物不得补读，除非负责人另裁。两入口只写获准的标量与允许的身份键，不写真值坐标或逐帧误差向量 [C66][C217][C219]。
- **R1-5 联合**：三颗主读取齐时走原联合路径；原入口要求三份完成的种子状态记录 [C83]。三颗噪声读取齐后，用已保存的标量另算登记的噪声联合与 T′、S′ 等跨种子量，不再读真值 [C02][C65][C66][N04]。曲线若逐颗展示，不另跑联合；仅当放行前写定的展示形式包含跨种子的量时，在三颗曲线读取齐后用已存获准标量汇总，不读真值，也不重算噪声读法 [C217][C219]。
- **R1-6 访问记录**：每颗的主读取、噪声读取、曲线读取分三种，各为独立放行和访问条目，写明类型；未放行或不适用的不产生该类访问记录。分别记录并披露每颗、每项封存与该颗主读取及噪声读取的先后，按 T2 [C57][C58][C219][C220]。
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
```
