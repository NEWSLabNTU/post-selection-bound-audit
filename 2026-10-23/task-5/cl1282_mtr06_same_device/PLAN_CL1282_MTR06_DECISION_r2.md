# CL1282 | 06 同机精度诊断的事前判定与卡位 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:48 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 1　先定问题
这次只为负责人在 T1 前比较 A、B 的摆放稳定性，不能证明谁的预测更准确。A 保留 medium 正式账加逐场景包络，B 建议最高精度重算正式账并保留配套证书。只交建议，均不自动启动或替代冻结方案。64 路坐标处置独立适用，首选变化按原登记计数，不据此单独宣布原闸失败。抽样证书替全证书仍须另定。CL1245 和 1,358 窗继续暂停 [C01][C16][C17][C18][C22][C23]。

## 2　事前抽样和同一卡位
- 抽样框严格限定 06 F、C 均由 241 生成的连续零基 [0,718)。证书 MERGE 第 2–11 行确认其余来源不适用。用 Python Random(2026121506) 对 718 作不放回全排列，取前 32 项。样本见 C03，既不按旧差异挑选也不替换。两摆放各 21,357 个动作，逐行复用 medium 输出，新增仅 highest 两种摆放，不重算原精度 [C01][C02][C03][C04][C05][C06][C07][C29]。
- #6596 请求第 19、46、54 行用 UUID 绑定 GPU0，回执第 9、18–23 行锁定输入、生产代码和正式开跑。#6597 原运行身份摘要与 C05 一致。womd_production_s06.py 第 12、57–79 行拒绝不同 GPU 环境，核 epoch 40、配置和训练模块。#9422 现场 GPU0 仍为同一块 RTX 5090，UUID 尾 3cc18f。#9423 核历史代码、配置、权重、两账头与原始输入，以及所抽的 96 件逐窗文件，40+96 项一致。两份运行身份和现场构建均为 Torch 2.11.0+cu128，现场 Python 3.10.22、CUDA 12.8、cuDNN 91900、NumPy 2.2.6。身份结论限所绑构建与物理卡，未将当前驱动倒填为原进程自报 [C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C24][C29][C30]。

## 3　计算与读法
正式批 F 为原窗内动作顺序、连续 128、实际尾批，C 为同序单行。保持 32 位与原确定性，highest 同时关闭矩阵乘与 cuDNN 的 TF32。除同精度 F/C 两对外，列同摆放改精度 F/F、C/C。前 30 帧，原始最大单坐标差严格超过 0.1、1 mm 的动作数及峰值分别按全 64 同号、各侧各自首选、实际六路按位、六路交集按号统计。另列首选、六路顺序与集合变化，首选变化时附两侧概率前二间距。各侧首选轨迹帧均欧氏差给动作均值 Aₘ 和每窗最大值的窗均 W。空交集不作零。全 64 的登记调查与超线处置照旧 [C01][C16][C17][C18][C19][C20][C22][C23][C25]。

## 4　固定决策树
先核总覆盖、身份、顺序、设置及有限性，任一失败只停报。以每个窗为一票。若至少一个动作的各侧首选轨迹或六路按位有超过 1 mm 的单坐标差，或首选编号或六路顺序变化，该窗记一次事件。1 mm 沿用原坐标线。把编号及顺序也纳入事件是本次保守选择规则。0.1 mm 仍列调查，不能据此直接推导效应。记 m 为只有 medium 有事件的窗数，h 为只有 highest 有事件的窗数 [C01][C16][C17][C19][C22][N01]。
- **推荐 B**：m>h 且二项符号尾和 Σⱼ₌ₘ…ₘ₊ₕ 组合数(m+h,j)/2^(m+h) ≤ 0.05，且 highest 的 W 严格更小，首选变化数、六路集合变化数、首选超 1 mm 动作数、六路按位超 1 mm 动作数、全 64 超 1 mm 动作数均不增加。只有改善一侧时至少需 5 个不同窗，因为 2⁻⁵≤0.05<2⁻⁴。0.05 只是选择方向的事前标准，符号对称且独立才有通常的尾概率解释。不以几万个同窗动作作独立重复 [C01][C16][C17][C23][N01]。
- **推荐 A**：把上述两精度对调后同样满足，或 medium 的 32 窗零事件、W 不高于 highest 且全 64 超 1 mm 动作数不更多。后一情形仅表示样本没有显示更换的收益，不证明全量相等。两种推荐都不解除坐标线、已知跨机问题或登记审批 [C01][C16][C17][C22][C23][N01]。
- **32 窗不足**：其他情形均不选，包括两边大量共同事件、改善与恶化冲突或方向不清。若只缺少稀有问题覆盖，建议总量 224 窗，沿同序另补 192，须另批。理由是在 718 窗中若至少有 8 窗受影响（≥1%），漏掉全部的概率为 组合数(710,n)/组合数(718,n)，首次不超过 0.05 在 n=224，值 0.049326。这是发现至少一个问题的覆盖设计，不能保证分出胜负。若要精确判定该同机框中两精度事件率差，最多需全部 718 窗，余 686，仍可能方向冲突。不能推广到其余 5,140 窗或其他种子。本轮不扩样 [C01][C02][C03][C06][C22][N01]。

## 5　时长与下一项
- 参考 139 CL1266 已测每动作 3.953048 和 30.753923 ms，21,357 × 两项之和约 741 秒纯前向，另计加载、逐动作核验和汇总。241 的实际耗时未知，单次上限 60 分钟。只允许 GPU0，再核原位和空闲，服务器专用 tmux。失败或超时不重试，不读评估源 [C01][C19][C21][C24][C29][N01]。
- GPU0 下一项预排 AutoBot 留出多对象，WOMD 已收尾。CL1264 仍缺正式服务与调用绑定，需就绪、终审和本次独立许可齐全才交原执行方立即接续。未获批时保持空闲，不设未授权自动触发。GPU1 当前链不移动 [C01][C27][C28][N01]。

SUPERSEDED-OK womd_production_s06.py 是正式 F 的原始执行版本，须与其 RUN_IDENTITY 的 c982acf7 开头摘要相符。nvme_resume 用于另一段接续，不作为该次正式启动的证据 [C05][C08][C09][C11][C29]。
SUPERSEDED-OK ssh_log.py 为 241 原主通道，另一个 cl447_s15 入口不适用 [C26]。

```claims
C01 | sha | T5\cl1282_mtr06_same_device\OWNER_CL1282.txt | af3d53cd85a3697d420b45d9a4d8decc8e6916a75cd548621cdc3afb23d72f1a
C02 | sha | T5\cl1282_mtr06_same_device\draw82.py | 7025673867532178ca16388796245d16e5bd4953c9287a940a0942d621fd5c58
C03 | sha | T5\cl1282_mtr06_same_device\sample82.json | c00ca27faca5b4fa18b989736a1bb7a3ba56a56fcc98894123c83be26fa2fd02
C04 | sha | T5\cl1244_mtr_womd_formal_single_compare\roots06.json | 3d213705448a1abd7d9132504d3fe4953988b2f5b15a8bf7a6952296846ed983
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_certificate__MERGE.json | 170b43c3675032d2d92eaa3d7d49867422ecb8391d10b2a3287299f4972a2e77
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_133_gap_20261211\reserve_cl1067\MTR_WOMD_FORMAL_LEDGERS_20261213.tsv | c08ecf4e4451c45a9426714a1f58b70d425e21f3213c04418987a28a848ab506
C08 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\request.txt | d8506e2019a29be0f540c096c6fdf1bed4eb0c2b58526e31a07e82af0746574f
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6596_10.4.42.241\stdout.txt | 062b792879ff940a011e7837126c671b19f4381f752ef64704a490c8825641b1
C10 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6597_10.4.42.241\stdout.txt | fc7e40ea021857524fcddee9b54a43d7f692cc90740c6118f373d1dfcab66d9c
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_production_s06.py | c982acf726d8bd61f37ea6aa67f76a863f8bfff925fc8fc8cd6f6d7f1afed692
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\gpu0_a0016_20261209\womd_throughput_gpu0.py | f46d41d7b0a308d1f1c68213b61c5a0399bc64b8fcb84791736b086c18422bb2
C13 | sha | T5\cl1282_mtr06_same_device\site82.sh | 76d5d63ef35383b187879652af7e8ff262ded1f3e67679eb339c1d9830ed7161
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9422_10.4.42.241\stdout.txt | 643c3c7907ab9f62f26ba2bfc5e3d15d03e0ffeaae1693ea1d578b8b2a650e45
C15 | sha | T5\cl1282_mtr06_same_device\inventory82.sh | 0e5dc67d7f540764b1c386c03f1dfdd840d821126b8d7295892f276b6bed8eec
C16 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C17 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\REPORT_CL1275.md | b415557d76b2aa608cb150624724a53c9fe7022b7003b774af0540d1cce52267
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C21 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C22 | sha | T5\cl1275_mtr_existing_precision\REVIEW_CL1275_MTR.md | 1fc73d9f8d0550beacdf4dde6e428cf3c25e996642ba6894c61fa71e452a9574
C23 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_PAIRED_ENVIRONMENT.md | 5575012d1b603331df92523d9644743f034ccc8beb808eecd4c1b09a67a2bf37
C24 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C25 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C27 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C28 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1264_offline\REPORT_CL1264_r3.md | 0b755147c0034282de16c2a37391578b3b810a30e320931f62154b2592376fa1
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9423_10.4.42.241\stdout.txt | 7ca3ebdf828b8c962b01f063831d821f2de141a8df604f89ba6a1f0717a96964
C30 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9423_10.4.42.241\meta.json | 64810fe84e9c7034b5d9782971f994fb25f2cf054d2719de2c8cf2cb09394c27
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
