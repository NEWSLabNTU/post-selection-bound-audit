# NDPNet WOMD 首读：固定决定记录（交负责人签）

Tier 3 - 若有错，首读会在错的口径下读，读过不能重读；签字之前可以改正 [N01]。
Action: none

写于 2026-12-24 13:44，主线总表（二）（Claude 对话）。本记录填时后的摘要，填进放行件的 fixed_decision_sha256 一格 [C01]。**它不是首读批示。**

## 一　决定

NDPNet WOMD 首读只用 243 上已有的三颗正式账本，不做新的前向。每个对比只在同一颗、同一本账、同一个窗内配对。不含噪声产品。不做 118 对 243 的成对比较 [N02]。

程序是照这四条写的：噪声为假、跨环境配对为假、只在同颗同账同窗内为真，三项不合就停 [C02][C03][C04]。

## 二　依据

- 负责人审阅环境清单（CL1278）时的答复：“四、NDPNet。不采用严格模式全量重建。”同一条末句：“118 对 243 混合核对维持不启用。” [C05]
- 负责人收 243 零幅结果时的原话：“同意你的分析和建议。我也不建议全量重建。” [C06]
- 合同 R3：首读不以噪声产品为前提 [C07]。
- 数值来源记录写明评估这一侧新增前向为 0 [C08]。

## 三　签字时要知道的三处

这三处是披露项，不是已经解决的事 [N02]。

1. **原账的生成环境没有直接证据。** 环境表写的是“原进程未证” [C09]。负责人的环境签字门槛第一条（先交环境清单并经审查）已办：他读过那份环境表 [C10][C11]。“历史精确版本没有直接实证”这个缺口还在。签本记录，就是接受带着这个缺口读。它不进臂间的对比：W4、W2、W1 的各臂都从同一本已存的账算出 [C08][N03]。
2. **同条件重放不逐位相同。** 零幅结果：N1 06 全长最大差 0.285635 毫米，首选不变；N1 08 有 12 行首选变化，在同一窗；N2 06 有 4 行超过 1 毫米、10 行首选变化 [C06]。首读用的是已存的那一份，不重放，所以读数本身是确定的。要披露的是：换一次前向，账本末位会变，极少数窗的首选会变 [N03]。
3. **W3 和 B−W3 用的训练集校准表出自 118，评估账出自 243。** 数值来源记录写着训练集那一侧的预测在 118 上跑 [C12]。负责人的环境门槛第二条说，同一对比两臂跨环境，要先给重跑为单环境的方案，不得以披露代替 [C13]。**我的判断：** 这里两臂的预测都来自 243 的同一本评估账，不是把两台机器的预测逐窗相比；跨环境的是校准表的来源。W3 是次要读数 [C14]，不进主句。118 与 243 的差在微米量级：NDPNet 在 118 冒烟时，零幅臂与主臂最大差 8.58e-6 米 [C15]。所以我建议照披露处理，不为它推迟首读 [N02]。**备选：** 读之前在 243 上重做训练集前向、重拟校准表。118 上这一步实测 63.7 分钟 [C16]，243 上没测过；之后数值来源记录、数值清单摘要和空跑都要重做 [N03]。**这一处请负责人签字时写明选哪个**；不写明，按我的建议（披露）办 [N02]。

## 四　请负责人签的

回“签署 NDPNet 首读固定决定记录”，并就第三节第 3 处写一句“照披露”或“先重拟”。签后本记录不改；要改，另出更正件再签 [N02]。

```claims
C01 | line | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_DRAFT01_20261224.md | 56 | contains "固定决定的记录摘要"
C02 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 326 | contains "noise=False, cross_environment_pair=False,"
C03 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | 327 | contains "config=pin),"
C04 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\env_link_pc.py | 86 | contains "require(evidence['fixed_review'][k] is (k =="
C05 | line | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 11 | contains "118 对 243 混合核对维持不启用"
C06 | line | T5\cl_mainline_ndp_lock_20261224\LEDGER_SNAPSHOT_NDP_20261224.txt | 2 | contains "我也不建议全量重建"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 101 | contains "it has no noise-product prerequisite"
C08 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\numeric_sources_ndp_r2.json | 1 | contains ""fixed_evaluation_new_forward_count": 0"
C09 | line | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 28 | contains "原进程未证；严格试验 Torch 2.8.0+cu128"
C10 | line | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4 | contains "必须先交付该模型的环境清单"
C11 | line | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 3 | contains "负责人已读 GATE_CL1278"
C12 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\numeric_sources_ndp_r2.json | 1 | contains "The training predictor ran on 118"
C13 | line | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 5 | contains "不得以披露代替"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | 58 | contains "W3 is pending without its table"
C15 | line | T5\cl_mainline_ndp_lock_20261224\LEDGER_SNAPSHOT_NDP_20261224.txt | 3 | contains "零幅臂与主臂最大差 8.58e-6 m"
C16 | line | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\records\numeric_sources_ndp_r2.json | 1 | contains ""training_on_118_measured_minutes": 63.7"
N01 | nocode | 分级说明
N02 | nocode | 主线总表的判断、建议与安排
N03 | nocode | 我从所读记录和代码得出的推断，没有另行实测
```
