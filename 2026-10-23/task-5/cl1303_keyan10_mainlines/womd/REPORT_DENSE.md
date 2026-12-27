# CL1303 · DenseTNT WOMD 统一 B 主账与训练校正正式准备稿 [C001]
Tier 3 - Unverified premises could invalidate a one-time decision. Preserve the record and withhold new execution.
Action: none

科研（10） · 2026-12-16 00:15 台北 · T5 / cl635_skills_release_active · v6 · research-core 与 research-analysis · 准备与既有证据 [C002][C003][C004]

## 效力与科学问题 [C001][C005]

负责人已定统一 B 的准备方向，不再重问。维持 CL1205，133 正式主账、118 噪声分子和分母均不改。旧环境调查已结案。全长主账有据，原三颗生产进程的有效构建和精度缺证，约 0.39 卡时的单独制表不能解决该问题[C001][C005][C006][C007][C008][C009]。

目标是把同一模型上的事后空间、校准、一次前向修正和实际选择增量放在同一可审查条件下。原件定位在 PROVENANCE 第 2–4 行，已按 D20 的 06、07、08 三个权重和适配器逐颗与 ENDS 勾稽。新输出、环境和回读必须另有真实回执，不能复制旧核准[C010][C011][C012][C008][C013]。

## 读数分工 [C014]

- 评估侧每颗 5,858 个输入窗，3,247 个有替换，2,611 个没有。评估最终总体仍受评分 30 帧有效性筛选，不能提前写成已通过数。K31 每颗按原物理次序核 3,299,254 行，原生六路完整 60 帧。S0、F0 和 CV 不能借用旧账[C015][C016][C017][C018]。
- W4 直接检验 N6 对评估折 C-eval，W2 比 S 对 N6，W1 比 S 对 C-eval。C-eval、内外折、先验、步长与门分开复核。S 另有实际候选查询成本。F0-29 为主，F0-36 用六路原对数分稳定 softmax 并独立调参，不恢复概率类主张[C016][C019][C014][C020]。
- W3 评估训练偏差表对 S0 的收益。训练侧每颗 36,854 条自车记录，历史 31,736 入表。重新核实真实支持和切点。E10 的训练残差统计另有记录级依赖。缺合法表只让依赖项留缺，不能塞零表、换 C-eval，或把预期有效却错绑当缺表[C021][C019][C016][C017]。
- 合同 E9 按同层异场景供体在受体菜单再评，分子与分母支持分列。与 K6 人工植入的旧入口代号 E9 明确分开。SCOPE 第 2–9 行列出 E1–E10、原输入第二轮、D/K 各项、两两迁移、原 T、投影 S6 和联合的依赖[C014][C016][C022][C023]。

## 分项申请与验收 [C018]

PLAN_B 各行是一项独立操作申请底稿。拟先落实 118 同一构建及同窗同物理卡单行，双卡按整窗分片，环境及实际 UUID 另核。preflight 是从已验生产凭据逐行投影的独立草稿。需原程序记录实际 Torch、精度、摆放、完整分区和源位置，不能仅靠申报配置[C018][C024][C013][C009]。

新账全长回读与 R9 单独验证。R9 只承载前半。A1–A5、两视图、历史身份、折、S6、实际供体、原输入联合、独立复算、打断和十项单故障在最终源上重绑。S5 实现仅供对照。主源生效、单独登记差异、实际 K6、T1、噪声与曲线分开办理，未做不得占访问记录[C017][C022][C016][C025][C018][C026]。

## 成本和顺序 [C027]

原两卡跨度 50,416 秒乘二，加单卡 1,399 秒，合 28.3975 卡时。理想 14.393 小时，串接旧导出转运核验代理 0.841 小时约 15.23 小时。旧主作业只存了 30 帧，不含新增写盘、全长回读、现场等待和下游重验。若单卡按等总吞吐顺排则约 28.40 小时再加转运。这是资源推算，不是实测工期[C028][C029][C021][C030][C031][C032][C027]。

三库约 86.884 GB，R9 每份 29.030 GB，表和记录约 0.116 GB，一套约 116.030 GB。源端与接收端同时保留第二份 R9 另加 29.030 GB。临时目录、日志、文件系统和其他副本另计[C031][C030][C017]。

若噪声全新生成且共享 R 零幅，另计 R 31.880、V 23.837、正幅 86.984 卡时。读数噪声新产物旧估约 239.4 GB，曲线另 127.200 卡时、未压缩数值下界 309.810 GB。含主账校正总计约 171.10 和 298.30 卡时，两者嵌套，不能相加，原定工作不算净新增。此处无新开工申请[C030][C027]。

**唯一下一步** 在原执行分工内把 60 帧生成差异、物理分片、进程出证和受限落点定到可审字节。约 1–2 人日，按生成、回读与出证三项各半天量级预留，资源等待未知。其后只先申请 B1 的实际重建，训练侧单独成票。没有最终版本和实际资源凭据前暂不签发[C001][C018][C009]。

## 原件定位

代号对应下列本机原件，行号从 1 起。表内脚本名为同目录候选，待签事项均未执行。

I00 [C001]　H91 [C002]　H92 [C003]　I03 [C004]　W10 [C005]　V79 [C006]　D02 [C007]　W03 [C008]　N25 [C009]　J89 [C010]　J71 [C011]　D20 [C012]　D46 [C013]　J61 [C014]　N12 [C015]　D03 [C016]　N09 [C017]　J60 [C018]　D06 [C019]　J03 [C020]　D32 [C021]　N05 [C022]　J72 [C023]　J90 [C024]　J63 [C025]　W19 [C026]　J70 [C027]　D40 [C028]　D41 [C029]　D48 [C030]　G09 [C031]　W14 [C032]

```claims
C001 | sha | T5\cl1303_keyan10_mainlines\OWNER_CL1303.txt | 066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9
C002 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C004 | sha | T5\cl1303_keyan10_mainlines\RULINGS_CL1303.tsv | 97c9a4a982fff6e320b2a78f1d05097a2682a1f3a7217abc21f5f896dac1920b
C005 | sha | T5\cl1302_keyan10_preparation\womd\SIGN_CL1302_DENSE.md | 542974e5169be8464c863f28828a70372b72a913cb5928fc7a1ec8057fda4cbf
C006 | sha | T5\cl1302_keyan10_preparation\womd\CLAIMS_SIGN_CL1302_DENSE.txt | b405e25bd87e8dd6962400822baad8527b00945f174e218665e1a7cd6bbe2909
C007 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C008 | sha | T5\cl1302_keyan10_preparation\womd\ENDS.tsv | 31630ed96ef28d2a55cb3c216320620f6b25692adfa6a276a1bc3d85e9df72af
C009 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C010 | sha | T5\cl1303_keyan10_mainlines\womd\PROVENANCE.tsv | 7a4589b10e0434173f959171cf8c7371fd7010f1227b87354aa1ad31822e8848
C011 | sha | T5\cl1303_keyan10_mainlines\womd\derive.py | a938a1611d0f30c3562e563d1ac5835fddc6db05e63e9060765ea9fc7044905b
C012 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\receipts_cl1091\LEDGER_DIGESTS_CL1091.tsv | 16ab328cec8df519b368c20b6b36f01a37e011c78cbbaab01de2edcf23c3f712
C013 | sha | T5\cl1297_dense118_decision\ENV_CL1297_r2.tsv | fb237d61f0028e586bf5077305364e3cb7bf51cb36a776bf3e5a324316787f66
C014 | sha | T5\cl1303_keyan10_mainlines\womd\SCOPE.tsv | 3f7d046e964a83aedc46afd5ea966078a52108a2978386d76a6e6ebdf9f051f3
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed
C016 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C017 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C018 | sha | T5\cl1303_keyan10_mainlines\womd\PLAN_B.tsv | 30689e70a0dda53d0fea4ab6f49f94096750106f9b67282eea43f93e1636782c
C019 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C020 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C022 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C023 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\projection\projected.py | 5fb6d2b0e44c24f52a04f8379b9ab6295a93704f58df239fdfcebc418a28c3e1
C024 | sha | T5\cl1303_keyan10_mainlines\womd\preflight.py | 4ff4ef06af998fcfa4197a35068f155041cf463b098738b35669069500c1d626
C025 | sha | T5\cl1303_keyan10_mainlines\womd\K6.tsv | 4010f56f35d034af498c3b7fab72db8f89aaed072af8c8e5fac7bd99a0d596d9
C026 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C027 | sha | T5\cl1303_keyan10_mainlines\womd\COST.tsv | 9d590f39165f46efcf1d13d00db861db62e7da9b9ca7dac5ae46a4146892da59
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1175_armed_main_03 | 0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02
C029 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\codex118_20261215024109 | 0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28
C030 | sha | T5\cl1297_dense118_decision\COST_CL1297_r2.tsv | a72cc719917bf9caaccf14626469e42024bd85f785297fa1d492a7be637461b7
C031 | sha | T5\cl1301_keyan10_mainlines\dense\ESTIMATE.tsv | beefc42f786fcea9a858ba012ca29824fd4b512976f099961853675a536879aa
C032 | sha | T5\cl1302_keyan10_preparation\womd\QUOTED.tsv | 04b23d2a4b1f53a4de73661511d540b6c2ce52f95d77beb7323beeaed4cbc4e0
```
