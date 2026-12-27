# CL1320 · 五模型正负部与逐窗事后对照 · 共用裁定记录 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-17 22:20 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

本地登记。唯一科学依据为负责人指令第 32–51 行，原字节摘录随附。后续各组合直接引用本记录及原文，不重新表决。此处不改已签条款，不作原始预登记或外部时间戳证明。[C001][C002][C005][C006][C007]

提出时已知 AutoBot 两域原结果，含留出 S 对 N6 约 +3.794 mm、固定出手后对等概率动作约 +7.076 mm 和按出手与否的贡献。仅第一项是 D。已有读数不能解出损失负部，故为事后分析。其余四模型尚未向本协调端交付正式比较读数。按当前时点写定，保留各线正式冻结和签署次序。[C008][C009][C010][C011][C012][C001]

WOMD 使用原外折 C-eval，nuPlan 使用冻结 C-med。三秒首选 ADE 越低越好，按 mm 计。仅单次 S(F0)，不变更步长、门、弃权或合法菜单。同颗同窗同折或同一冻结拟合、同支持先算 X＝C−S、Y＝C−N6、D＝X−Y，再取 a＝X⁺−Y⁺ 和 b＝Y⁻−X⁻。负部为非负幅度。每颗只增 h_S、h_N、p、q，即 X⁻、Y⁻、a⁺、b⁺ 的全体加权均值。WOMD 同场景先合合格颗再等权平均场景。nuPlan 窗到录制、录制到车日、车日到总体逐层等权，再按原规合系统。包括空菜单和弃权。[C005][C013][C014][C015][C016]

以原 D 的均值扣净少损失 h_N−h_S 得净多改善。补表报两项反向代价 p−E[a]、q−E[b]。校验 D＝a＋b、p＋q＝E[D⁺]、R＝E[min(C,N6)−S]＝E[D]−h_N＝E[a]−h_S。未舍入 R 正、零、负分别表示 S 在样本上仍领先、追平、落后于事后二选一。即便 R 不正仍可有净多改善。限两臂事后选择，不能由此断言因果、显著或超过所有不换对象方法。只报描述点值，原八项、重抽、带、Δ、双带和扩模型规则不变。仅新增量缺证留缺格，原主量、身份、支持矛盾依原规停受影响项。[C001][C005][C009]

AutoBot WOMD 限另批旧表一次。AutoBot 留出随原追加评估，重现、主结果和留存封好后同次算，与小格开关分离。Wayformer WOMD 用 F0-36，DenseTNT 和 NDPNet WOMD 只用 T1 F0-29，MTR WOMD 只用正式 F。Wayformer 和 MTR nuPlan 各自唯一连接内计算。新增统计不推迟主读，不增加受限访问、前向、改源或外发权限。[C001][C017][C018][C006][C019][C020][C021]


```claims
C001 | sha | T5\cl_mainline_next_after1319_20261217\NEXT_KEYAN10_AFTER_CL1319.md | 3765457794336096effa7b80411a0af5b9c80100cb734e822879b1e29ed43ed1
C002 | sha | T5\cl_mainline_next_after1319_20261217\CLAIMS_NEXT_KEYAN10_AFTER_CL1319.txt | 58e459bc6ea658f16dd8d2588a37b351f338e5dd49dc76594ff786c5e4e13e1d
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1320_keyan10\OWNER_SECTION2.txt | bc4287382f3e7898c9f6e4d49e2da2e252a6a69cfc48f4c4db175ee67704b191
C006 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C007 | sha | T5\cl1311_keyan10\FREEZE_WF_CL1311.md | 1cb79c731bb68b36619530ca02a5e4e39025860b212bb6a5833ad3fa23a26fbb
C008 | sha | T5\cl1319_keyan10\SUMMARY_CL1319_r2.md | 57d6fef870834a42f92a4d1938c14c259e248b56c5631369ebd0714ecf4cf5e5
C009 | sha | T5\cl_mainline_review_1319_20261217\REVIEW_CL1319_r2.md | d7912b2633640710b2455f00275ec53c43f1e6605adc06aaa0785c7897a110e5
C010 | sha | T5\cl_mainline_fable_followup_20261217\VERIFY_GAIN.txt | ed648a78c414fa8f116294733a50b04a38d59417e7cdd13614ce1420847e030c
C011 | sha | T5\cl1303_keyan10_mainlines\paper\BANDS.tsv | e522b4c344582e938464cf8411bb5749c98971b2d1e58f7e71d9d3c122c4551f
C012 | sha | T5\cl1304_keyan10_execution\paper\CONTROL.tsv | 5181dc44cf5ffbecf8b90d9136bcf32cb191bf3f45fc5d1d2439319c08a5bba3
C013 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C014 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C015 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C016 | sha | T5\cl1303_keyan10_mainlines\paper\REPORT_TABLE_r2.md | 9400e27c6d3454297ab72aabe7cd183ac561609d4fe06f581de8039891437422
C017 | sha | T5\cl1235_q6_owner_record\RECORD_CL1235_Q6_COUNTS_A_r2.md | 33f18c3e8654f7b5a54235260231144cc992604612c8b4bc6f69c8de095e49e7
C018 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\DISPATCH_CL989_WOMD_OPEN_READINGS.md | 90c8f309472f0f6b440f580fbfcbb6893ac91e40eefa2192d29be86d42d46399
C019 | sha | T5\cl1318_keyan10\dense\main_candidate_CL1318.py | ddbbb97939d45eee55732c912ffdd601bccae112066bd08edbac49439f3b3c8c
C020 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C021 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
```
