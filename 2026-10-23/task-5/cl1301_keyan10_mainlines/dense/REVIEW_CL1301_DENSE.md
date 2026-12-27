# CL1301 · DenseTNT WOMD · 保留 133 主账，只重制同构建 C-train [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none

科研（10） · 2026-12-15 21:35 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 结论

按 CL1205 继续保留 133 正式主源，噪声分子、分母均用 118。第三方案在科学依赖上可行，当前不能签作同环境方案。障碍是缺少逐颗历史构建和精度记录，无法证明新表与当年的前向相同。未找到冻结合同要求只因重制训练校正表就重做主账的条款。当前不建议先花卡时做表。[C802][C925][C803][C1818][C300]

## 原文与事实

直接阻断来自负责人 N25 第 3–5 行，逐字原件及摘要见 CLAUSES.tsv。“每个进论文的数字对应的主机、软件版本、精度设置、批放置方式，脚本从运行记录读出，注明文件与行号。清单未交付、未经审查方读过，不送签。”跨环境要先交单环境补救及成本。这里把配置和进程实值分开，未增加逐库哈希必须齐全的独立签字条款。[C925][C1818]

- 133 三颗原账的回执、权重、适配器、大小及主库摘要与 D20 第 2–4 行逐项吻合。J08–J10 为旧生成回执，J11、J12 是其绑定代码。两个源码仅第 53 行不同，增加 08 的训练次序校验。第 96–109 行检输入、单项调用、原生六路 60 帧、首个最大、双精度存储。存储类型不代表实际矩阵精度。D23 第 58–71 行与 D24 第 52–67 行及 D21 第 13–20 行补有逐行原跨度与派生核对。故无须为补后 30 帧重建。[C820][C1808][C1809][C1810][C1811][C1812][C1819][C1820][C823][C824][C821]
- 06 读回 J13 第 7–8 行、07 启动 J14 第 7 行和读回 J15 第 7–8 行、08 脚本 J16 第 14 行和独立回读 J17 第 10–17 行能够支持卡号线索、目标环境或回读侧版本。D31 第 26–28 行的 133 版本探测记录了 Python 3.10.12、NumPy 1.26.4、Torch 2.8.0+cu128、CUDA 12.8 和 cuDNN 91002，日期与原作业不同。D44 的重点抽核不补历史软件。三颗均未从这些原进程记录证实实际 Torch、加载扩展和矩阵精度，不能把卡号或后来同路径导入补成实值。[C1813][C1814][C1815][C1816][C1817][C831][C844][C1819][C925]
- 118 另有 36 片来源链，缺实际加载链。D25 第 491–494 行检全长而只存前半，不能把该次结果与 133 拼接成同源 60 帧。旧跨机差包含执行差异，08 首选编号不变仍有 18 行首选平均位移超过一米，不把零切换当作 W 的稳健性证明。[C825][C826][C827][C847][C800]

## 逐量判定

**W4 与 W2 可独立于训练表和噪声，仍须同一次正式主读。** D03 第 43–46、56–62、101、115、119 行。W4 比较 N6 与 C-eval，两臂同用 133 的 S0，按外折及内折分别排除，校正和残差、岭、方向轴、幅度、门均重新拟合。W2 的 S 再用同颗真实候选与数值次序首大，和 N6 同先验列、各自调参，不能单独解释为纯执行器效应。包含回落与无机会窗，最终有效场景成对。三账须齐且原回读获接受，当前无事前二颗后备。支持、输出、主读环境和 K6 尚未验收。独立性不能用来把同一颗拆成多次读取。[C803][C905][C909][C1804]

**W3 要求真的训练表。** D03 第 42、58、64、115 行明定 “never substitute C-eval or a zero table”。若历史构建能复原，逐颗沿用对应权重、原生输入适配、装批和精度从训练 SDC 生成误差 t0−y。速度至少 0.5，九个线性十分位切点、右侧归层，每层至少五个有限样本，30×2 分量中位数，低速不校正。三颗分别重做起跑核对、全量绑定和回读，保留速度及分层依据。这样才可能闭合 W3 的训练到评估预测环境差。输入总体的训练与评估差异仍存在，训练侧分层残差还需记录与消费实现。133 训练输入、适配器可用性和访问许可未核，且不能消除 118 噪声跨机问题。[C803][C832][C925][C802][C1818]

## 读取器与合同

J01 第 50–59、108 行旧 CL436 会取外表。J02 第 41、189–205、326–334 行与 J03 第 199–212、272–284 行表明新候选虽可把 W3 留缺，但进入正式循环前仍逐颗调用 runtime.bound_table。J02 第 137 行训练分层标为 pending。不能只换表文件就宣称正式主读就绪。对实际表核逐颗训练样本来源、表与记录、元数据、切点、支持、检查点和签收摘要，更新 train_refs、到货声明、配置、来源、适配器及最终入口绑定，独测 W3 和 E10 消费。旧表摘要只证明交付身份。若决定按合同留缺，显式传递有原因的缺项，验 W4/W2 无依赖，不把坏绑定伪装成无表。[C1801][C1802][C1803][C834][C909][C803]

保留不变的 133 主账、R9 与折、动作次序和 A1–A5 旧证据，最终释放前按批准范围核其有效绑定。凡换源则重出对应全链。两案都要以最终读取器、两视图、两策略、嵌套拟合、门和联合报告完成 K6 的全规模合成、独立复算、信号打断和逐故障证据。D03 第 76、101、103、115 行与 N05 第 9–14 行不因同定义更换训练表而须改科学公式。若改口径、改变身份门或新增读取，要在首次相应读取前另行定版。118 噪声需另交同源分子分母、原赢家和迁移所需额外产品及访问范围，T3 四件不能私自扩充。无 BASELINE 改写、导出或重建。[C803][C905][C802][C805][C811][C909][C300]

## 新增资源与下一步

ESTIMATE 与 TRAIN_SIZE 只据旧日志估算。三颗训练每颗 36,854 条，31,736 入表，合计前向 110,562。D32 第 41–45 行报告核心 21.4 分钟，D33 第 32–36 行计 1,399 秒，即约 0.389 卡时的 118 单卡墙钟代理。133 同速未证明。J05 第 14–19、26–28、33–38、45–47 行与 J06 的摘要相符。三表加元数据 19,026 字节，计逐记录数组一套 116,114,982 字节。每多一副本再计一套，未含原始训练输入、临时预测、验收及日志。[C1601][C1605][C1606][C1805][C1806][C1807][C1820][C832][C833]

| 方案 | 三颗主读侧预计新增 | 资源与风险 |
|---|---|---|
| A 只保留现账 | 0 卡时 | 仍要补环境与最终读者。118 表与 133 跨机，不能直接消除 W3 问题。[C802][C848][C925] |
| 133 加同构建表 | 约 0.39 卡时，约 116 MB 一套 | 原账及 R9 不重做。需先补历史进程和训练输入条件，重验表、消费者和 K6。[C1601][C1606][C925] |
| B 全新统一主源 | 约 28.40 卡时，双卡分段约 14.39 小时 | 旧 118 两卡任务 50,416 秒乘二加校正。原账、单份 R9 和训练一套约 116.03 GB。多约 28.01 卡时与 115.91 GB，另需全账和派生重验。旧转运链约 0.84 小时仅参考，新增写盘、K6 与等待未计。[C840][C841][C848][C1601][C1820] |
| B 再包噪声 | 含零幅和正幅读数约 171.10 卡时，含曲线约 298.30 卡时 | 两个累计范围，不叠加。曲线本属原计划，不能按第三案节省额计算。另计多副本、未确定的库开销及验收。[C848][C1601] |

唯一下一步为限定在原进程现有的可归属记录中补查缺项，预算约 1–2 人时，不占卡。若另无同次记录则停止补证，第三案不能满足当前签字条件，才将 B 主账与校正单独交负责人裁决。现在维持 CL1205，不签切源、重制、训练访问、K6 或其他操作。[C925][C802][C300]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · D02 [C802] · N25 [C925] · D03 [C803] · J18 [C1818] · D20 [C820] · J08 [C1808] · J09 [C1809] · J10 [C1810] · J11 [C1811] · J12 [C1812] · J19 [C1819] · J20 [C1820] · D23 [C823] · D24 [C824] · D21 [C821] · J13 [C1813] · J14 [C1814] · J15 [C1815] · J16 [C1816] · J17 [C1817] · D31 [C831] · D44 [C844] · D25 [C825] · D26 [C826] · D27 [C827] · D47 [C847] · D00 [C800] · N05 [C905] · N09 [C909] · J04 [C1804] · D32 [C832] · J01 [C1801] · J02 [C1802] · J03 [C1803] · D34 [C834] · D05 [C805] · D11 [C811] · W01 [C1601] · W05 [C1605] · W06 [C1606] · J05 [C1805] · J06 [C1806] · J07 [C1807] · D33 [C833] · D48 [C848] · D40 [C840] · D41 [C841]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C802 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C925 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C803 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C1818 | sha | T5\cl1301_keyan10_mainlines\dense\CLAUSES.tsv | fc3595c019113b5f3e0601c1deb8a31029eb895d2f7cca5e04b1425098e7e95e
C820 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C1808 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261006.json | 431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516
C1809 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261007.json | a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5
C1810 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261008.json | 7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd
C1811 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C1812 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C1819 | sha | T5\cl1301_keyan10_mainlines\dense\PRODUCERS.tsv | 4a2277547caf9cc763f13e6933b2258bb3d3703007b9cdcb5aa399f01af594ae
C1820 | sha | T5\cl1301_keyan10_mainlines\records\reader_review_r3.txt | 9b6ca917de606455b350c502579b5532815fbfc1165dfdffa288e8af1ec2063d
C823 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\export_first30.py | 718563da9cc197675aedbd3898a53fd7a409fcc2d3ecaced38a6ea15aa8cbd32
C824 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\code\verify_first30.py | 5a1deb3be5a0046dc1577f1f75887b9d4914a692ad5ae233175148cd9899bfb6
C821 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1153_export\DELIVERY_CL1153_CL1156_DENSETNT_DERIVED_20261214.md | 9dcb0763d658c5a4a63307c3e3beb246a169df354c95dd75384c293f2e849994
C1813 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_04_readback06.txt | 8c8f2718770afd1808b9366859787dccdd03c1e8ee53f24f7d39ce6d24e2b51c
C1814 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_09_launch.txt | fa818edcbd0ef9e79a75761c114de4ff28da53fbe09d322e73a2fd5d2af85b76
C1815 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_11_readback07.txt | ad4a4cc0742abecb4d760d5ac3b12f4fc86458955bc943777a19104a7c887338
C1816 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_05.sh | b3ad771081130ec6340244b05cab80d5f86dea2a71b04c738dfd7325e2ce5315
C1817 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C831 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_x118\records\fetch133_rows_01.txt | b60779d7a2aa6c9fd707b8be84239f6dd724c6e6b9d72938fa09c0c016f2f183
C844 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\REPORT_CL1255A_133.md | 658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6
C825 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C826 | sha | T5\cl1292_dense118_identity\REPORT_CL1292_118_IDENTITY.md | fa69102e4c6d8bb3a7bceb1a0ce83e33bd72b216a9cbbd324f457ad02ac93946
C827 | sha | T5\cl1292_dense118_identity\GAPS_CL1292.tsv | e3c89018499c5469baf2f00049eac8ebdcb49ce4a9ada7d2e0cceb2e6902bd16
C847 | sha | T5\cl1297_dense118_decision\OBS_CL1297_r2.tsv | dd2a3d145dd1f6f7892574b0240147a1133dbf8804f1f4cb437b41dde07e8060
C800 | sha | T5\cl1297_dense118_decision\REPORT_CL1297_DENSE.md | 3a090020b83dc9bc279e2e3a5ff6c19cf29fab697d60960fb2049d2c1906385d
C905 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C909 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C1804 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C832 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C1801 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C1802 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C1803 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C834 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C805 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C811 | sha | T5\cl1274_118_priority\OWNER_CL1274.txt | 1a54a45c658c607f5520eaa8e238779781909dae90112ff411d60ca7bc7dce01
C1601 | sha | T5\cl1301_keyan10_mainlines\dense\ESTIMATE.tsv | beefc42f786fcea9a858ba012ca29824fd4b512976f099961853675a536879aa
C1605 | sha | T5\cl1301_keyan10_mainlines\dense\estimate.py | b19cd3bfe0d4826cd1ca23aa3dc660d1094a680fff60fec47acab49795e807ab
C1606 | sha | T5\cl1301_keyan10_mainlines\dense\TRAIN_SIZE.tsv | c6eea7b5baacaada783a51156577ebcca79c7e7c11d422546265c61b91482123
C1805 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8358_10.4.42.241\stdout.txt | 94b7981f496bfb1ccc8e175982ab3f6db4bf6566bc8f0d09c0c37fadeeb06c02
C1806 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\final\TABLE_DIGESTS_01.txt | 674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7
C1807 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_ctrain_relay\DELIVERY_CL1192_CTRAIN_ON_241_20261214.md | 12a4f8b1cfff921c27d001044e8be807adb8c17d24c4debcf5f2202ce8fd13d3
C833 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2
C848 | sha | T5\cl1297_dense118_decision\COST_CL1297_r2.tsv | a72cc719917bf9caaccf14626469e42024bd85f785297fa1d492a7be637461b7
C840 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C841 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
```
