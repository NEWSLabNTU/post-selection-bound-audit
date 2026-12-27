# CL1302 · DenseTNT WOMD · 统一 B 主账与训练校正来源决策单（未签） [C01]
Tier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.
Action: none
Kind: ruling

科研（10） · 2026-12-15 22:26 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 [C02][C03]

## 建议裁定的事项

建议同意把统一 B 作为下一版主账和校正的准备方向。现行 CL1205 保持 133 正式主源、118 噪声分子与分母。签本页只定下一版准备范围，未授权重建、切换、改写 BASELINE、导出、训练输入访问、K6 或实际主读。没有签字则沿用原账并保留环境缺口。[C01][C04][C05][C06]

## 为什么可以结束历史补查

本轮 SEARCH 涵盖 41 份 DenseTNT 既有记录及代码，其中包括重复回执，不作独立样本。ENDS 第 2–4 行逐颗把 D20、两套生成回执、权重和适配器串联。原生六路 60 帧和每动作单项有证。未见可归属原生产进程的完整框架构建与实际矩阵精度。负责人 N25 第 3–6 行要求每个论文数字从记录给出主机、软件、精度及摆放并经审阅。本次缺的是原值，不额外发明逐库摘要的新签字条款。[C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C05]

- 06 的同机观测、J13 第 7–8 行的独立回读、先前搭建和导入检查只能支持部署或回读侧状态。07 的 server_09_launch 第 7 行可定位 PID 3184313、出生和目标环境，另有并跑及回读，启动目标不能当作运行库和实际精度。[C17][C18][C19][C20][C21][C22][C23][C08][C09]
- 08 的 launch_08 还可把 PID 3964292、起点、原权重及入口对应到本颗生成回执。原入口没有写入所缺实值。后来 133 的 47 个抽核动作逐位一致，支持这些行在该次复放重现，不足以追认整个历史环境。至此结束已许可记录的追查。[C14][C16][C24][C25][C26][C08][C09]

## 哪些论文读数会改变

W4 在 S0 与 C-eval 上检验方向修正，W2 在同先验列、独立调参和候选代价下检验实际选择增量。定义上两者不依赖 C-train，但都用到评估侧。W3 才直接依赖训练校正。现有 118 噪声来源只存了前半，不能补作正式 60 帧主账。133 已有全长，重做的理由是无法证明历史环境。若统一 B 获得验证，可把主读及训练校正的预测环境记录闭合，仍须分别核训练总体与评估总体、过门、残差分层和嵌套校正。不能藉此宣布旧 118 噪声与新源同构建。[C27][C28][C29][C15][C16][C30][C04]

| 路径 | 适用条件和成本 | 代价 |
|---|---|---|
| 133 主账加同环境表 | 只在原三颗进程身份可证、同构建及训练来源获准时适用。目前不成立。以 118 历史训练预测与写表 1,399 秒为代理，三颗约 0.39[C902] 卡时，一套 116,114,982 字节。[C31][C32][C33][C34][C35] | 只补表不能追认主账，零表或借用 C-eval 均不合法。[C27][C05] |
| 统一 B | 同一可审计构建，优先评估 118 两卡条件，三颗主账各 3,299,254 行、训练各 36,854 条。主账以 50,416 秒乘二加 1,399 秒制表，合约 28.40[C903] 卡时，比仅制表多 28.01[C905] 卡时。[C31][C32][C33][C36][C37][C34] | 原生 60 帧、逐颗回读、R9、A1–A5、S0 及双视图、训练表及 E10 记录全部重绑，最终来源的 K6 须另核。[C38][C27][C39] |

按原两卡记录，主账加训练理想墙钟约 14.39[C904] 小时。串接旧转运核验代理 0.84[C906] 小时合约 15.23[C907] 小时。主库估 86,883,606,528 字节，一份 R9 约 29.03[C909] GB，加一套训练约 116.03[C908] GB。每副本另计。原任务前半输出、并跑与主机条件不足以承诺新吞吐，未计后半额外写盘、排队、重验、独审和 K6。此处不含任何噪声重制。[C32][C33][C31][C40][C28]

## 决策栏

□ 采纳统一 B 准备方向　□ 保留原账并暂缓新源准备　负责人 ______　台北时间 ______　此件 SHA-256 ______。[C01][C05][C04]

下一步只按所选方向准备逐颗同构建绑定与全长输出、训练校正输入和回读的操作清单，约 1 人日，零卡时。正式重建及主源生效各需独立决定。原账不销毁，表、噪声和主读不借机切换。[C01][C04]

## 来源与摘要

行号从 1 起，T5 是本机项目根。

G00 [C01] · H91 [C02] · H92 [C03] · D02 [C04] · N25 [C05] · H02 [C06] · W01 [C07] · W02 [C08] · W03 [C09] · G08 [C10] · D20 [C11] · J08 [C12] · J09 [C13] · J10 [C14] · J11 [C15] · J12 [C16] · J13 [C17] · J14 [C18] · J15 [C19] · J22 [C20] · J23 [C21] · J24 [C22] · J25 [C23] · J16 [C24] · J17 [C25] · D44 [C26] · D03 [C27] · D25 [C28] · D26 [C29] · L04 [C30] · G09 [C31] · W14 [C32] · W25 [C33] · D32 [C34] · D33 [C35] · D40 [C36] · D41 [C37] · N09 [C38] · N05 [C39] · D48 [C40]

```claims
C01 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C04 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C05 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C06 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C07 | sha | T5\cl1302_keyan10_preparation\womd\history.py | 293d86542e9c0624a08b6c625faf58fd56026a23b709a43dfc670d96fe061693
C08 | sha | T5\cl1302_keyan10_preparation\womd\SEARCH.tsv | 2052796f425d6ea65299002aa4b67167cd3fb92fa874c300b84e3fdd053107c6
C09 | sha | T5\cl1302_keyan10_preparation\womd\ENDS.tsv | 31630ed96ef28d2a55cb3c216320620f6b25692adfa6a276a1bc3d85e9df72af
C10 | sha | T5\cl1301_keyan10_mainlines\dense\PRODUCERS.tsv | 4a2277547caf9cc763f13e6933b2258bb3d3703007b9cdcb5aa399f01af594ae
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261006.json | 431aca2358d1e7c40bbf2a75e09708495854b0070109ce17b72d9c2bd76ac516
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261007.json | a3034e32c9c2bc92cbe66dff6c60f97870933d4d62dff0228de23d1907ce8aa5
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\receipts\receipt_20261008.json | 7184f55a888f519130af615fc88fd8de041e31533948fe82ab560eb29c40a1dd
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\predict_ledger_133.py | 68cce20c5e9fe84efe049781bb051cb59acdac950693b4a58eec7c317f225109
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\entry_s08\predict_ledger_133.py | cbe4d07fa950cd9380ffe7bf433b13ca09460630f70c2c9b771e256a80e4bf9e
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_04_readback06.txt | 8c8f2718770afd1808b9366859787dccdd03c1e8ee53f24f7d39ce6d24e2b51c
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_09_launch.txt | fa818edcbd0ef9e79a75761c114de4ff28da53fbe09d322e73a2fd5d2af85b76
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_11_readback07.txt | ad4a4cc0742abecb4d760d5ac3b12f4fc86458955bc943777a19104a7c887338
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\env.txt | d7b5c19bd4f61f1b29fc5101db05f2da89b840e3205fa28321e502198f466662
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\prep133\finish_env.txt | c61a0f5cd75611cbaf73ed1086a1423c598cf2b67531ce88d98bc7f6d945227f
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_10_both.txt | c4e8b45d565288443e61d125684723882fcf0d123182186c99c591549afd3340
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense07_concurrency\records\server_15_both.txt | d1b4bcc950f14632bb97305e45bbd08e46af819b1d310f790e645682fbd923dd
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\scripts_r2\launch08_05.sh | b3ad771081130ec6340244b05cab80d5f86dea2a71b04c738dfd7325e2ce5315
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense08_ledger\server_tmux_20261213\CHECK_READBACK_FINAL_02.txt | 9599d9997bf0fe9a20d03ae884a15962df9cb4656a2d5e6ae125076810154cc8
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\REPORT_CL1255A_133.md | 658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C29 | sha | T5\cl1292_dense118_identity\REPORT_CL1292_118_IDENTITY.md | fa69102e4c6d8bb3a7bceb1a0ce83e33bd72b216a9cbbd324f457ad02ac93946
C30 | sha | T5\cl1301_keyan10_mainlines\dense\REVIEW_CL1301_DENSE.md | da0cf02861f752e4b3d9e2a3f51438a411e799dd431bbac7a5b9d3a2c95c992e
C31 | sha | T5\cl1301_keyan10_mainlines\dense\ESTIMATE.tsv | beefc42f786fcea9a858ba012ca29824fd4b512976f099961853675a536879aa
C32 | sha | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 04b23d2a4b1f53a4de73661511d540b6c2ce52f95d77beb7323beeaed4cbc4e0
C33 | sha | T5\cl1302_keyan10_preparation\womd\quote.py | 3c13e65273605e6454b728f9461a6f2ab20641217ee535c20ba5465ffe158cd0
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1148_collect_01 | fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
C38 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C39 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C40 | sha | T5\cl1297_dense118_decision\COST_CL1297_r2.tsv | a72cc719917bf9caaccf14626469e42024bd85f785297fa1d492a7be637461b7
C902 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 2 | ^[^\t]+\t([0-9.]+)\t | 0.39 | exact | single
C903 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 3 | ^[^\t]+\t([0-9.]+)\t | 28.40 | exact | single
C904 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 4 | ^[^\t]+\t([0-9.]+)\t | 14.39 | exact | single
C905 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 5 | ^[^\t]+\t([0-9.]+)\t | 28.01 | exact | single
C906 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 6 | ^[^\t]+\t([0-9.]+)\t | 0.84 | exact | single
C907 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 7 | ^[^\t]+\t([0-9.]+)\t | 15.23 | exact | single
C908 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 8 | ^[^\t]+\t([0-9.]+)\t | 116.03 | exact | single
C909 | value | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 9 | ^[^\t]+\t([0-9.]+)\t | 29.03 | exact | single
```
