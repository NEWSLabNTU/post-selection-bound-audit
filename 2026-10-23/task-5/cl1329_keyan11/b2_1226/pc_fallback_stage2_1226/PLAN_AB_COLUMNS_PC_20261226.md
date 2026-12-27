# 科研（11）｜补位表原列接入的局部验收计划 [C90]

Tier 2 - 存增量与总量减校准的零位不同，会把补位窗分错。只验本次 AutoBot 改动，冻结后才跑以下合成例 [C01][C90][C96][C99]。
Action: none

## 第 0 步与增量范围 [C90][C91][C93]

派发与相邻回执摘要、填时后正文摘要、末行均核符。原稿首颗表头有四对金额列，旧提取只对其中两对复核。原核收仅及本机模拟和公开文证，实际有无零位冲突未知，未见相反证据。此前验收、原稿和正式读数不在本轮运行范围 [C41][C42][C82][C83][C84][C85][C90][C91][C93][C95][C98]。

本计划只验 C96 相对 C42 的差异。四臂顺序为 CG、S、Sdonor、N6。基线 B、总量 T、存增量 I 以毫米记。新表仍取 T−B，乙部仍取存 S、存 N6 和存 N6 非零位。金额沿用 max abs(I+B−T) ≤ 0.001 和原 W2 复核，零位按浮点精确等零判。真开可为零，真关两种数都应为零。只在确无真位的代理分支要求两种零位完全一致 [C01][C08][C41][C42][C90][C96][C98]。

## 验收计划 [C96][C99]

同一检查脚本为本目录 synthetic_columns.py，SHA-256 为 60ff3f790503f30f995ccdfabd05319016e880cc8c0b3f60d8d55a9a18847648。绝对定位相对 T5 的路径见 C99。首次运行前留本页与相邻回执摘要，执行后留脚本、依赖前后摘要及每项观察与预期。例内来源摘要与 test_c、test_n 只作合成占位 [C99][C96][N01]。

手例 A、B、Z 的校准分别为 32、−8、16，四臂增量分别为 (0,7,−1,0)、(0,−3,1,2)、(0,0,0,0)。A 的 CG 和 N6 及 Z 的 S 真开零。独立手例 P 的基线为 32，增量为 (0,5,0,0)，仅 S 有真位。每个反例都从原例重新派生，只改一项 [C99][N01]。

| 性质与脚本 [C99] | 来源与必须通过的观察 [C01][C08][C90] | 单处修改与预期拒因 [C96][C99] |
|---|---|---|
| 四对原列与算序 [C08][C96][C99] | 核 A、B、Z 四臂增量。P 仅存 S 改 5.0005 时新表 S 仍为 5，乙部对照为 5.0005，仍在原容差内 [C08][C41][C99] | P 逐臂分别只把一个存增量加 0.25 应拒 ab-W，分别只缺一个增量列应拒 ab-column [C96][C99] |
| 真位优先与旧对照 [C01][C08][C99] | A 四差依次 0、0、0、−7，B 为 −3、−4、−5、0，Z 全零。乙部对照依次为 7、0、0。逐臂真位单核 [C41][C99] | 只改 S 的来源为代理应拒 prefer-bit。只给 B 真关的 CG 存增量填入 2 的负 54 次方应拒 closed [C96][C99] |
| 代理零位相合 [C01][C90][C99] | P 四差为 5、5、5、0。校准加 2 的负 54 次方再减校准得到零，反向用 32 后一浮点档模拟总量单改 [C99][N01] | CG、Sdonor、N6 各只改单一存增量为上述小量或单改总量为下一档，两个方向均拒 ab-zero。只撤掉 CG 缺位确认应拒 absence [C96][C99] |

## 前提文件与破坏性命令扫描 [C94][C100][C101]

前提按末尾清单逐件定位。C90、C91、C92、C93 支撑本单范围，C01、C02、C04、C08、C41、C42、C84、C85、C95、C96、C98、C99 支撑三项预期。C06、C07、C23、C24、C43、C44、C48、C49、C53、C54、C55、C58、C82、C83、C103、C104、C105 为原交接及写端背景。工具 C94、C97、C100、C102、C106、C107。原审查工具按绑定清单读取。最初为读取范围而新增的 C92、C93 位于前轮目录 pc_fallback_1226，见到派发第 17 行后仅在新目录新增，C94 已逐字核同并保留两处，未修改旧交付 [C90][C94][C95][C98][C101][N01]。

本轮 Codex 自有记录第 98641 至 98846 行扫描原件随附 C101。第 98836 行的 del 仅为合成内存字典操作。记录中的研究文件名是被读源码中的字面量或筛选词。动态路径按 C94、C97 展开，派发列名证据只取指定行，未另读对照日志。扫描后仅整理本页清单、写新稿、用 C102 核本页。没有服务器操作或本次合成必需而缺失的文件 [C90][C94][C95][C97][C98][C99][C100][C101][C102][N01]。

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md | 7891d3aec209916b00def29e4a2e852c43d615f6414afe2980601d755ddb6e1a
C02 | sha | T5\cl_mainline_threeway_20261226\CLAIMS_NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_2.txt | 28089ff3b7e987a6b27d1f597a420015b5331d6d3b55b67eec0083e8f55c48fe
C04 | sha | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 890ca0de8955b2f679be0e73af37fb8b379e0245fa5fe2cd6623893cf788bc30
C06 | sha | T5\cl1329_keyan11\b2_1226\deliv3\B3_ITEM4B_SPEED_LAYERS_R2_20261226.md | bab991fbcba31506e1ba3ada5942f2febafef41912391e424af169c231d60470
C07 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_FALLBACK_TRANSFERRAL_20261226.txt | 9019e95e139e179ab586108609df829de18a584875ee5870ee4578ed842532e4
C08 | sha | T5\cl1329_keyan11\b2_1226\b2_item4b_01.py | b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683
C23 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_FALLBACK_PC_20261226.md | c966943896b750615e8b8059c5c37929423dc4eb2dae75a0723bb0e14577f4c1
C24 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_FALLBACK_PC_20261226.txt | 0b97ea805fa913f71eb583ce70373476a666d27f9f37401ae7de9fba8a320e07
C41 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\fallback.py | f91673ba66f56722d6925bfe4befa9363fce33f4af6d5a5495039ac718c77a2b
C42 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\columns.py | 044f6e2c8e8cc1d7e6107e4b8fc545f11ac63c8f970072b57fa84ca537f3659c
C43 | sha | T5\cl1329_keyan11\deep_1225\deep_02.py | 72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2
C44 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\run_fb.py | e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579
C48 | sha | T5\cl1329_keyan11\b2_1226\pc_handover_1226_01\STEP1_WOMD_R5_20261226.md | ec87f7ca30353ac57e4e168922694e7312d3892ccd23a53150124ecd7b8f4e8f
C49 | sha | T5\cl1329_keyan11\b2_1226\deliv\B2_BATCH2_K115_FSTAT_ITEM4A_20261226.md | c1ca19d83f10a998501216f0e7c2e99411f741dcef995a60ff2675c4c3e348a9
C53 | sha | T5\cl1329_keyan11\b2_1226\fstat_keys_01.py | 0b7cb6d329ac832010af4f6abd1f1f63e74f53d0f564ad58db48993c80888ce2
C54 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\paper_g.py | 75098c6681e20ef7ecea3a2e5461cde6ed4ac66d3f940983c7ae2036b911c8d7
C55 | sha | T5\cl1329_keyan11\b2_1226\deliv3\CLAIMS_B3_ITEM4B_SPEED_LAYERS_R2_20261226.txt | ee69e5a650f37a28dbe96cd89880f28521509eadce48f46b5739ac3b07739ea3
C58 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\records\g_ref.json | 7c288695f5693850bf53eb707a2e4f9e517fcdf82b9984f679d5125013f2c8a2
C82 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\FALLBACK_PC_HANDOFF_20261226.md | aed6ed6cae5601e84ee7808784127aed5d49aab6ee267263224b335783ce835f
C83 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_1226\CLAIMS_FALLBACK_PC_HANDOFF_20261226.txt | d22ee9d949f5555f3072f07b3587e8d490b7c943b2508aefe1f929a4df74e219
C84 | sha | T5\cl_mainline_coord_resume_20261226\takeover\audit_fallback_handoff26.py | a8af2d59dbe45fc8e863f6f3e2d2520475effe2a4f25225cbc8fdcbf3c5be796
C85 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_fallback_handoff26.txt | d66b4a82a40d4d2668fdca25a9cfa1e81c3e167ecf7f38bee5bb8bcc734b30e8
C90 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.md | c95318e24ace7d6f66d39abbd3c8c3a1443919ac5ab6b089a7ae5b9edb0e0db7
C91 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_AND_DISPATCH_FALLBACK_COLUMNS_20261226.txt | 592b6932cec6fc8113efd79a2eb5fa06a09937283ea21c75b130da377b4c78bc
C92 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\zero_columns01.py | 7ab113397cfd242f9d627353963316a21aaa447c4d28b9eb7f62a849b3df2f08
C93 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\zero_columns01.txt | 4ff85fff3faaca545a5c157e8bc7f7f7095ddf177170e910ec312fe09a0e63c1
C94 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scope02.py | a41f01050a4990116e01847c8fcdefa933d6f76a6c5b788d52c30666c5c226df
C95 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\scope02.txt | 0ebe8417c89ab59fb7179aed783fb046ea4e397a41b8cb3b59b14275c8c80c0d
C96 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\columns_ab02.py | 6d1ceb3b3ab30935e92594b775bef46d0211b6fd0534df67c5eb702affc04066
C97 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\source_columns.py | 519c147fa3a52ce0bbfe620d1d09ec93441aed1449e349869e151862c1eeed63
C98 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\source_columns.txt | 3e7eb4227ff6a17973477a8f65ae47449eba394569a352c008170b1e42d0eba7
C99 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\synthetic_columns.py | 60ff3f790503f30f995ccdfabd05319016e880cc8c0b3f60d8d55a9a18847648
C100 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\scan_columns.py | 7002679500fec7bfb2a4a7dd9a93c9ffeff9a7e4a98f64dd92ed73ec5946fa0d
C101 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\records\pre_scan.txt | c892a70aef61272472794fe0593b153292e5c11d9e1a77171fa36a3b92fc92c7
C102 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_stage2_1226\v6_columns.py | 6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c
C103 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C104 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main.py | 267040b9982aa3a2ed48eb5225f96023666e97c41abd241f13a9a7b59d922d6e
C105 | sha | T5\cl1329_keyan11\dense_t1_sum\join_supp\code241\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl245_core.py | d41f915f55ff9bc309a9167ade3752531f64e6c3bbfeb4adee79f5b35df482fb
C106 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C107 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
N01 | nocode | 仅本机工程范围、构造手例、人工审读与待核条件，不作现场或研究结论。
```
