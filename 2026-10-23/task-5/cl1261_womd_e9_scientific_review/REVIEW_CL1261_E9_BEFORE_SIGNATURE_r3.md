# CL1261 | 两模型正对照的签前复核与退补 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:44 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**决定。DenseTNT、NDPNet 分别收下输入准备，分别退回读前正对照判据。** 两份方案先补定义，不启动全规模植入，不签发主读。收下的输入工作不重做。读前 E-9 是合同第 76 行 K6 要求的合成诊断，合同第 63 行 E9 是另一项安慰剂 [C03][C04][C05][C06][C07][C08][C11][C12][C18][C19][C20][C21][N01]。

## 哪条判据失去作用

已核两份提案第 15、17 行。候选程序和独立程序的每个汇总量若都相差不超过百万分之一毫米，两个条件相减得到的增量相差至多百万分之二毫米。若独立增量至少 10 毫米，二者的比值离 1 至多 0.0000002，即离 100% 至多 0.00002 个百分点。所以在同支持、同汇总点值前提下，95% 至 105% 的比值要求已由前项蕴含。它不能另证信号恢复。若实际分子另有定义，先写明，不能把结论外推到未定义的量 [C04][C05][C07][C09][N01]。

## 逐模型复核

- **DenseTNT。** 保留原生对数分数的首最大，只有六权重视图在 S0 内作稳定 softmax。输入已经核过。未证明横向信号经校正后有足够余量供 N6 实现，也未证明纵向植入可让 S 比 N6 更优。两项均不能靠跨模型表现补证 [C03][C04][C05][C11][C16][N01]。
- **NDPNet。** 对照两份方案第 11 至 17 行，核心规定一致，NDPNet 随机流常数为 125705，DenseTNT 为 125706。C16 第 109、111 至 120、152 行先取原生首最大，再在相应视图内归一化。选定的编号沿用到归一化之后。外部意见关于文件版本及赢家来源的疑问已从原文和代码解决。两模型本轮可替换窗数相同，不能由模型名推断两者空菜单率不同。信号大小仍须本模型判断 [C05][C07][C09][C11][C16][C17][N01]。

## 外部意见、证据与取舍

按负责人规则以同一份中性方法包征询一次，正常结束，问题、原始答复与接口回执见 C01、C09、C10。外部建议两模型都先修改。采纳区分程序一致与信号可辨、分别说明打断后残余和逐种子判读的建议。以下是协调判断，不代替负责人签字 [C01][C02][C09][C10][C22][C23][N01]。

1. 主视图含自车系第 30 帧坐标，z 的来源存在。它不保证线性拟合能恢复符号。校正用拟合侧逐坐标中位数，细层按拟合侧分位划，粗层按速度档划，不能假定两者嵌套。即使已知植入幅度，校正也可能吸收该幅度。原方案 C04 第 16 行已有类似中位数效应。不能把幅度减微扰直接当 W4 的可达分母，更不能拿未校正的菜单上限代 W2 [C03][C04][C09][C13][C14][C15][C16][C17][N01]。
2. 区分“程序与独立复算不符”和“两者都没识别出植入”。后者不能认证，但不能据此直接认定程序错。门槛作用于哪一个点值、支持集、种子与视图要事前写定。没有足够信号就停报，不以联合平均覆盖单颗失败 [C03][C04][C05][C07][C09][N01]。
3. 打断后若仍有残余，不能因未达原恢复门槛就算通过。P2 交换位移后可能脱离接收窗的可行菜单。打断只能说明指定构造下的现象，不能独立排除所有混杂。请提出可事先解释的界限，先不把任一微扰尺度、禁止出手、调整置换层或新增统计项目定成硬条件 [C03][C04][C05][C07][C09][N01]。

## Return to the original WOMD reader

Prepare a short PC-only wording revision per model for the two outstanding decision sheets. Keep the current signed methods, frozen endpoints, original gates, denominators, folds and per-model authority. No code, test, menu inspection, live inputs or extra run. Keep the existing input receipts. Address only the points below [C03][C04][C20][N01]. Where the sources cannot justify a number, mark it unresolved instead of choosing one from observed results [C03][C04][C05][C07][C11][C18][C19][C20][C21][N01].

- Separate independent program agreement from minimum signal, direction and amplitude ordering. State the exact statistic, units, support, how the reference represents what N6 or S can attain after calibration, and whether any ratio adds information. Do not require a raw uncalibrated upper bound. Explain the roles and basis of the proposed P0 and minimum increment values. No automatic implementation of an outside recommendation [C03][C04][C05][C07][C09][N01].
- Specify the planned BREAK reading including the intermediate case and P2 limitation. Separate mismatch, insufficient information and diagnostic success by seed, primary view, sensitivity view and joint result. Keep the original CV branch requirements and make no new assumption that every seed passes. Return a gated proposal and hashes, no signature or run [C03][C04][C05][C07][C11][N01].

```access
READ | pc | T5\cl1261_womd_e9_scientific_review\REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.md
READ | pc | T5\cl1261_womd_e9_scientific_review\CLAIMS_REVIEW_CL1261_E9_BEFORE_SIGNATURE_r3.txt
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md
READ | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py
READ | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py
READ | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py
READ | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py
READ | pc | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md
READ | pc | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md
READ | pc | T5\cl1257_womd_first_read_inputs\SUPPLEMENT_CL1257A_TWO_INDICES_r2.md
WRITE | pc | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1261_e9_text\*
```

```claims
C01 | sha | T5\cl1261_womd_e9_scientific_review\QUESTION_CL1261.md | d63ad8e512c7fdd32af1459a865400be2e1d2d1fec99f1a83250c5053cc9b552
C02 | sha | T5\cl1261_womd_e9_scientific_review\opinion61_once.py | 1db6c871c51102da788908a8ddc8b0f5d4b52b608d11692f15c249a1d5f6bbbc
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_DenseTNT_r2.md | 1372cc595ae9027ac39c2e460503b256a793a85c300adb3c103845c7bd40bb69
C06 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_DenseTNT_r2.txt | afd3110b0edada15c9b17de3fd802f33b23dbe4e16693b6bfaa7b0d7d655a911
C07 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\DECISION_NDPNet.md | 5f607f5bd441d3f48d5ef5e8cb2a177acc27b2715009a9a470c98d4ddcfca24e
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_DECISION_NDPNet.txt | 1e2f721fc186d9494b5c16846b76ffc9ab71f558a589c73554fdd4bcbd84b249
C09 | sha | T5\cl1261_womd_e9_scientific_review\RAW_CL1261.md | 4f797b025eba4cfa1959a525396e8526c415153e9eede88cd992ffe00d363b3e
C10 | sha | T5\cl1261_womd_e9_scientific_review\CL1261_FIRST_RECEIPT.txt | 885f456627cda0c2f7f1a8a8678ad61df9afac37b50304ce25767a24200f6420
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\CLAIMS_REPORT_CL1257_r3.txt | e0228612fd5950ae98fbb554e66ed69fb6143dcb979545783a4f8ac1394b394f
C13 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl243_core.py | 5ed1a8ced612c8a7ef084bb52cdd61ee7c212a1c4aae3bfa2472a72baf6616e8
C14 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl244_core.py | 97c93bf403e65397d1938591bb2b6a3fe36ab38d8d1b371629cdcd05decdb04c
C15 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\analysis_core.py | 7f1d6e0349f81cf6af88cc50285bd141653e4ee1f1f3b572018a802ecba66267
C16 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C17 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\records\PC_inventory.txt | e3cac5bd3f74a65320bd85ebee781da983cf093eff23e508eb92f798a41f6f2f
C18 | sha | T5\cl1090_gate_cl1084_reader_stage_e_return\GATE_CL1090_CL1084_READER_STAGE_E_RETURN.md | d5f897b5d613bac0726da2edd57c7651698ba98cd7e3f1180ccbb9e8fc6b1e8e
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C20 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C21 | sha | T5\cl1257_womd_first_read_inputs\SUPPLEMENT_CL1257A_TWO_INDICES_r2.md | 33d60b69cb0a7d9dea076d1156d35b37b87752ed8bcfcc4976bd7931db2bdfea
C22 | sha | T5\cl1261_womd_e9_scientific_review\PLAN_CL1261_OPINION.md | 8c940fcb350e46c169f890e572f4395311626d501d431fbca87af31510fb3134
C23 | sha | T5\cl1261_womd_e9_scientific_review\CLAIMS_PLAN_CL1261_OPINION.txt | 98c404891a872dddfd16f9ee0e70327d3b8a2324fb7c41099899fb8ecfaeea80
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
