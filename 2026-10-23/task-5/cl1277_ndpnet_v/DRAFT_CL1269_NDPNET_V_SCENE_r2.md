# CL1277 | NDPNet WOMD 零幅 V 与逐场景解释条件，修订草案 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:38 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**本次只审文字。** 三颗完整 N2 回执尚未在本稿齐备。保留原 V 及其失败记录。撤回 CL1269 的全局最大值作为均值界及十倍要求。不得据此启动重建、替代旧账、签发读取或解释结果。完整回执齐备后再定稿、做跨家族复核，并附合同 R3 原文供审查方阅读，之后才考虑送签 [C01][C02][C03][C10][C11][C21]。

## 1　补救记录
- 已经试过严格模式。CL1073 第 9–13 行、#7273 第 6、9、13、16 行所核为 243 的 06 单窗 N1，严格算法、cuDNN 确定性、关闭 benchmark、CUBLAS 工作区 :4096:8 一并设置。两个新进程互比 899 行逐位相等。对旧 S0 两次均有 899 行坐标和分数字节不同，坐标最大差 8.9320565×10⁻⁸ m，首选未变。说明这一次重复可恢复，不证明已满足 N2 对旧账的 V，不能单独归因给某个算子。不按严格模式重建 [C01][C04][C05][C06][C07]。
- 两候选环境与原作业的关系见 CL1279 第 10–27 行。默认小样本复放前 8 窗各一项 S0，没有替代全动作检查。版本证据按实际程度列报 [C01][C17][C18][C19][C20]。
- 正式 V 按附录 01 第 20 行、附录 04 第 211、280 行要求零幅 N2 原分批逐动作逐字段字节一致。06 启动检查两窗 653 行覆盖，前 30 帧坐标最大差 0.009536122 mm，首选无变化。已有非零即不逐位相同。0/653 是含 60 帧和分数的算术联合相等数，不能当作前 30 帧逐行字节统计。未证明全量通过。R 的 1 mm 线不移用于 V [C08][C09][C10][C14][C15][C16]。

## 2　逐颗并列的拟议处置
保留原程序和原判定。仅提议对 NDPNet WOMD 的 V 不通过情形，另列能否按实测数值底判读的偏离分支。原顺序、真实支持、分母、R、两幅度顺序要求、权重和其他停止条件均不变。没有负责人另签不走此分支 [C01][C03][C08][C09][C10][C11][C21]。

1. 逐颗先核动作身份、顺序、缺重、非有限值与支持。记录全量同序六路前 30 帧每窗全部动作的最大单坐标差 eᵢ，全局峰值 e、分数差、首选变化、原 V 的逐字段结果。另列每动作首选前 30 帧平均欧氏位移的动作均值、每窗最大值的窗均值和对应效应。只有峰值时均值缺报，不能反推 [C01][C02][C09][C10][C11][C15][C19][C21]。
2. 以 TABLES_243_01.txt 第 1–3 行原单位逐颗比较 e，显示值 06、07、08 依次 0.0228882914、0.0228891004、0.0228206445 mm，等号不触发。超过对应值或任一首选变化即停报查因，不自动判败。S0 每窗一项，完整 N2 每窗多项，比较机会数不同。这是排查线，无错误率或可接受性保证 [C10][C12][C13][C21]。
3. 在同目标、同支持、固定动作且首选稳定时，任一帧欧氏位移≤√2 eᵢ。距离之差受位移限制，帧均误差亦然。两个误差相减的收益至多变 2√2 eᵢ。固定菜单上的最大值也满足此界。两个收益之差，保守用 E=4√2 × meanᵢ(eᵢ)。若比较双方界不同则取 2√2 × meanᵢ(eᵢ¹+eᵢ²)。共享项可证明抵消时先抵消。保留实际登记支持、先种子后场景或相应分层结构，重抽每次按同索引、重数和权重同时计算 d 和 E [C03][C10][C11][C21]。
4. 对每一项报告 d 和 [d−E,d+E]。对分位端点分别取全部重抽下端与上端的同序分位数。只有整个包络下分支、排序、符号和登记判定线一侧的余量均保持，才作受限解读。其余记“相对实测数值底，证据不足”。这是对应两次已测摆放的扰动界，不替代抽样带，也不保证未来每次运行受同一界约束 [C03][C10][C11][C21]。
5. 重新拟合、门改变、选臂跳变、概率权重变化或比值分母近零时，固定动作界不能直接外推。先在已批读法内核实际被选路径、分母及分支稳定性。没有同一证据时按不足处理，不以坐标界代替整套策略的稳定性。三颗完整 N2、独立意见、审查方回读与签字仍待齐 [C02][C09][C10][C11][C18][C21]。

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C03 | sha | T5\cl1269_ndpnet_zero_floor_draft\DRAFT_CL1269_NDPNET_V_FLOOR.md | 8b91213db4e5d8dd73feb677db418ed0679e56642913fc3fb2b74f07f5cf6d83
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\stdout.txt | dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\meta.json | 899608315b302981eef3ff19c460e89923505e2dd2ec448f6e89ec438dcc1384
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\PROBE_CL1073_r2.py | e30172d712bd1fa6430ba0829c8e49638ca16904dcd68db4fb597ab26fb98673
C08 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C09 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C10 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9392_10.4.42.243\stdout.txt | d0b65ec9ebcab18e0ad8dee477ba9b7b0b9c4dc909313ce9da687e3303903271
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C17 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C18 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C19 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C20 | sha | T5\cl1280_environment_evidence\REVIEW_CL1280_PROCESSES.md | f036306a3a461f35046cc99105068d2ffe3742e5d15e11aca6b00af27be7cbd8
C21 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
