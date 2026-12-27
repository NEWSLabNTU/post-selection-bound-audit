# CL1257｜NDPNet 首读前 E-9 决策单

Tier 1 - 错把无法恢复的信号当程序通过会削弱论文主结论。须先锁定本模型判据，未运行全规模植入。[C01][C02][C04][N01]
Action: none
Kind: disclosure

**请单独裁定本页的生成规则和通过条件。** 仅用于 K6 诊断。T1 主量 W4 为 N6 减 C-eval，关键次量 W2 为 S 减 N6，均用全体最终场景配对收益。真实 W2 不预设方向。[C02][C03][C04][N01]

**绑定。** NDPNet / S5，三颗依次为 20261006、20261007、20261008。逐颗主件、清单、权重、回执、S0 和 F0 身份见 NDPNet_E9_REVIEW.json。每颗 5858 窗，3247 窗可替换。保持原折、物理次序及首最大。主视图 F0-29，敏感性 F0-36 的六权重只在 S0 内用原生 sigmoid 分数除以六项之和。[C02][C06][C07][C08][C09][C13]

**建议的植入，仅供批准。** 在自车系令 u 为帧号除以 30，帧号从 1 至 30。z 取原生 S0 胜者末帧横向坐标 y 的符号，零取正。由 PCG64 的 SeedSequence 使用 [125705, 种子序号, 未过滤 UTF-8 字典序号]（两序号均从零起），每帧每轴独立等概率正负 5 mm，各臂共用。P0 在 S0 上加按登记 P3 速度层依次为负 20、0、正 20 mm 的纵向偏移乘 u，再加微扰。P1a、P1b 在 P0 上另加 z 乘 100、300 mm 乘 u 的横向偏移。小幅和大幅用于区分符号错误与幅度不响应，均不作论文门槛。[C04][N01]

P2 以 S0 加 z 乘 300 mm 乘 u 的纵向偏移为目标，在原生首最大替换轨迹中按三十帧平均欧氏距离选最近者，同距取物理首项。以所选轨迹加 P0 的层偏移和微扰构造未来。空菜单用 P0。每颗只替换未来来源。BREAK 在同折、同 P3 和同资格组内，按字典序排列，用独立种子 [125705, 99, 种子序号, 折, 层, 资格位]（层从零起） 做随机非零循环位移，置换相对 P0 的植入向量，单例不动并报数。所有拟合、调参与评分共用该映射。[C04][N01]

**建议的通过条件。** 独立实现按键重算 P10/P3、嵌套拟合、严格门、校正后残差兑现、两视图和共用重抽。CV 门、赢家、弃权、支持数与独立结果完全相同，连续量逐窗及汇总差不超过百万分之一 mm。分别核逐颗 W4、W2 和合并区间，安慰剂保留两侧支持并先算各颗比值。合并只用过门种子，少于两颗不认证联合。另保留 CV 正反分支，不能为造过门样本改真门。[C02][C03][C04][N01]

建议 P0 的两项绝对值均不超过 5 mm。P1 看相对 P0 的 W4，P2 看相对 P0 的 W2。分母用独立同策略、同门、同支持的对应增量，禁止用原生菜单上限。独立增量至少 10 mm 且恢复率在百分之九十五至一百零五之间，P1b 须高于 P1a。若无有效选择、分母不足或打断后仍达同一标准，暂不确认，调查可辨性。建议量级以微扰为参照，未用真实效果定值。C04 的十项故障须在最终版本分别命中，既有合成回执只抵相同路径。[C04][C05][C12][N01]

**尚缺。** 经批准的 plant 与 scientific_approval、独立复算及故障证据、合成来源和隔离运行签发、实际部署及训练表接口。配置的 source、clearance、positive_control 保持空白。C-train 只绑元数据。实测本次输入阶段三颗合计约 86 CPU 秒，约为 24 / 1000 CPU 小时，精确值见 C10。不含单独的部署前散列。未测全预算拟合、逐窗独立复算及打断全链，暂不能报整轮 CPU 小时。[C01][C04][C06][C08][C09][C10][C11][C14][N01]

```claims
C01 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\REPORT_CL1114_H_r3.md | c61d6a42658ef94e04cfd8fcd8542807189ca9869632d22877347c8506d8b9e1
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\NDPNet_E9_REVIEW.json | 59c2c623672813821629b598a6f37b75b2f764a9a90b7a0c19b796b727bc753a
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9375_10.4.42.241\stdout.txt | 38e1b1d8ffcd00e4ae464cbd43b3add11ea6322a7333721dc753eb087dae4739
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\nd_hours.txt | 9ae8d846905812d0ca569df5eab4f04bf8de6e5401736b8cf422b869f18f7491
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\pc_r2.txt | fa043f8cf2495e1a6baccf4f0aea7fa62b547b3323c64db22fd30d63037d7d0e
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\train_refs.json | 6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706
N01 | nocode | 候选参数与验收建议、未运行部分及判断边界，待逐模型裁定。
```
