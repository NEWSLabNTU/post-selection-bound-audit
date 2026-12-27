# CL1280 | 成对读数的环境条款草案与两种位移口径 [N01]
Tier 3 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:36 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 1　送审条文，未生效
负责人已经要求送签前逐项交付环境清单，审查方读完后方可提请，跨环境的对比优先重建方案与卡时。下文具体条款供审查，不改变已签协议、放行状态或访问次数 [C01][C02][C29][C49]。

**拟议条文**　同模型同颗种子每项成对估计，两臂须出自同一主机、同一软件版本和配置、同一数值精度及同一批放置规则。首选同一进程生成的同一份完整动作账。可对齐的同键前向应保持顺序、同行位置、同批长和同伴集合。若动作本身不同，分别记录实际行号、批长、尾批与组批算法，按登记作等价性核验。不能将同为 128 上限直接记作同一摆放 [C22][C25][C26][C28][C29][C49]。

对照设计本身改变的轴须在读前列为独立对照。R 改批、C 单行、跨机复现保留各自用途，不借此给主比较跨机配臂。若未能满足，停在该模型签字前，列受影响读数、同源重跑量、时间与绑定，另审例外。按原进程和实际分片取证，逐项列卡与驱动、解释器和已加载库、精度、批放置、进程共用性与源码位置。未知保留，不能填入今天的默认值 [C01][C19][C21][C25][C26][C27][C28][C49]。

**差异依据**　在下列合同及登记范围内未找到将四项合并为所有模型所有比较的统一原条款。R3 第 25 行定动作、预测段与计分段。CL1205 第 19–27 行规定 133 与 118 的不同用途，要求噪声分子分母同取 118。附录 01 第 19–20 行和附录 04 第 211、527–528 行区分 R 的容差与 V 原批重放。附录 04 第 514–516 行管未舍入比较。均不能推出统一 GPU 矩阵乘精度 [C22][C23][C24][C25][C31]。
- MTR 第 261、263、266–267 行的正式批与单行证书是有意改变摆放。Wayformer nuPlan 方案第 132、276、319 行区分正式、噪声和训练。Wayformer WOMD 训练登记第 48 行是训练设置。另核策略登记及补充、训练登记及补充、噪声补充、WOMD 附录 05 与勘误。适用专项约定保留，新增统一条款待签 [C26][C32][C33][C34][C35][C36][C37][C38][C39][C40][C41][C42][C43][C44][C45][C46][C47][C48]。

## 2　读表
FLOORS 的 source 列沿用 REVIEW_CL1280_PROCESSES 末尾的编号。每个动作先取各侧首选，再算前 30 帧欧氏差的帧均值 d。A 为所有动作的 d 等权均值，W 为每窗取 max d 后的窗等权均值，均用 mm。W 不取单帧最大。逐位全等覆盖内两者精确为零。只保存单坐标峰值的记录不能还原两者，标 NA。效应列只引用已有可公开汇总。表中 FC、FF、CC 依次是高精度两摆放、正式批两精度、单行批两精度。Call 指 C 的全来源合计。主机分行与合计不可重复加总 [C01][C03][C04][C05][C06][C07][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17]。

| 模型 | A 与 W，依次为 06、07、08 | 效应量与解释边界 |
|---|---|---|
| AutoBot WOMD | V 两列均为 0，R 只有峰值 | 联合 W4 15.406、W2 1.209。单颗和联合不能作直接比值 [C04][C05][C10] |
| Wayformer | WOMD 06、07 的 V 两列均为 0。未据此填 08。nuPlan 243 同机子集重复两列均为 0，142 对 243 仅有坐标峰值 | 本表无可配对的效应值，子集不能为留出担保 [C01][C04][C05][C28] |
| MTR WOMD | medium 全账 A 0.397059、0.403589、0.444686。W 23.429005、23.672389、26.687361 | 效应待定。07 同机也存在显著量级差距，此处只描述数值。06、08 同时含跨机部分，分层见表 [C04][C11][C13][C17][C27] |
| NDPNet WOMD | 每颗 8 个 S0，A 与 W 均为 0.000713、0.000418、0.000100 | 一窗一个动作才相等。全动作不外推，无新效应量 [C04][C08][C18][C21] |
| DenseTNT WOMD | 跨机 A 界 [0.06508,0.06640]、[0.07328,0.07441]、[0.14322,0.15253]。W 界 [9.17968,10.46852]、[8.70166,9.99702]、[10.98239,12.25529] | 含 O，向外舍入。118 V 不含 O，三颗均为 0。无新效应量，不能把跨机区间写成点估计 [C04][C06][C07][C19][C20] |

## 3　折算
由三角不等式，对同窗同目标且已固定动作，首选轨迹 ADE 的绝对变化至多 d，取最大后的窗界覆盖任意固定动作。两条误差之差至多 2W。若两收益各有两个误差项且无抵消，用 4W。共用基线应先代数抵消。按单坐标最大差 e_i 作保守界时，将窗内 max d 替换为 √2 e_i。沿登记权重在最终共同支持集计算，每轮重抽复用同一索引，日或种子权重也须一致。本表列的是过滤前诊断，不能直接充当最终支持集上的区间 [C03][C04][C17][C22][C23][C26][C27]。

最大值或最小值在固定可行集上可取逐项界的最大值。若重新拟合、改变策略选臂、门或可行集，原 d 不能约束跨动作跳变。此时应单列翻转并核对实际被选轨迹。概率加权与保留六路读数也须各自核权重、身份及支持集。这是跨环境核验的判读限制，不对任何效应下结论 [C19][C22][C23][C26][C27][C29]。

```claims
C01 | sha | T5\cl1280_environment_evidence\REVIEW_CL1280_PROCESSES.md | f036306a3a461f35046cc99105068d2ffe3742e5d15e11aca6b00af27be7cbd8
C02 | sha | T5\cl1280_environment_evidence\CLAIMS_REVIEW_CL1280_PROCESSES.txt | 103b19f8e7914b5ebb43c2574944fd3bbd3395fd668193737cbe94c5c08bf451
C03 | sha | T5\cl1280_environment_evidence\floors80_r2.py | 699eee6c81b3e64d01782e98622c4ab336f27c8bbeea6b8e0e75729b6a8a556a
C04 | sha | T5\cl1280_environment_evidence\FLOORS_CL1280.tsv | 946fbb7bbfb7f82f17be12875e34ff48ba0dbce3560c88cd4600bf262de15d52
C05 | sha | T5\cl1278_cross_environment_review\METRICS_CL1278_r2.tsv | 64e2012441e28d595bb3f5e4dc4fec426c3e550e3cb76fd1d94136ef865b7c44
C06 | sha | T5\cl1278_cross_environment_review\INTERVALS_CL1278.tsv | 5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d
C07 | sha | T5\cl1278_cross_environment_review\REPORT_CL1278_INTERVALS.md | 2d345257db10dd4115ecf14a217ca12d465bbb884742181444ded8c680c11929
C08 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C10 | sha | T5\cl1280_environment_evidence\R_V_CL1280.tsv | 139b2da1b3da5a3afd49a1e34d14614422c036d34f68354827cdf8004863fdc0
C11 | sha | T5\cl1280_environment_evidence\means80_241.out | eca50f58bbfcbe6711c7f90f3a784dcc61dcb37d58eb66fc6b21143924d5a5c7
C12 | sha | T5\cl1280_environment_evidence\means80_241.json | 5d65104a7159e26b9fcd81ec8f396dbb0e34db0da9b4a651d8f23eab9e475b2e
C13 | sha | T5\cl1280_environment_evidence\means80_139.out | 6a310bd5cd9b389140b5380ca087fb9f21fa1f8aab706b7f222b43e79eaec35a
C14 | sha | T5\cl1280_environment_evidence\means80_139.json | f45295522f0dc29fe0b3135700e164157323a0fb6318284e72dc85ffe065e218
C15 | sha | T5\cl1280_environment_evidence\PLAN_CL1280_MTR_MEANS_r2.md | e8e65ed6d5a5e00369323382bfb532b18c981e92b2775af5665ecf8f74da9fb8
C16 | sha | T5\cl1280_environment_evidence\CLAIMS_PLAN_CL1280_MTR_MEANS_r2.txt | fc4c0f525f5fa2c1153c912ddb313c5e39f20d74b60353131f9ef90c94da02ff
C17 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C19 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_DENSE_SINGLE_SOURCE.md | e8f25cca140755471e40cfad37deca394a517eb94b5e30b2fb9814d81654dba5
C20 | sha | T5\cl1272_118_status_and_k6\REPORT_CL1272_118_N2_AND_K6.md | 685d5e68eb3642e9fff183c787a6053c7448c9a4642895ec61069271591abca8
C21 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C22 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C24 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C25 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C26 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\REPORT_CL1275.md | b415557d76b2aa608cb150624724a53c9fe7022b7003b774af0540d1cce52267
C28 | sha | T5\cl1273_wayformer_full_standin\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS_r2_cited.md | 2857560f2037e832ff020848787c2377f4ca52e36ee64df05af3900b003a1297
C29 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C30 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C31 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C32 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md | 3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de
C33 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md | 866ddea830b271cbc5ae1003dd87eb105aaba2e1ac1cad61e16dae095144a1dc
C34 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_05.md | dcd7b4bc21eae945ad4af6d9cb3ef4cf82164aff4f6d9751096ae8035e51a40e
C35 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md | 68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc
C36 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_03.md | 91b49f3fae24d45244e84081b9c1c92606e8081bc49ca2ad10c1601dd22bb31f
C37 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md | 6ca9028664c158db26b8ac9b533d0cdada21ba72021222a6c04b1b7d2e6324ef
C38 | sha | T5\cl156_policy_stage_registration\POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_01.md | 1deccd58c35c40fbef5b0b2b7773e4364b2e58c0907cc89255fd68250c220712
C39 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313
C40 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md | 5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16
C41 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md | 14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549
C42 | sha | T5\cl205_womd_training_registration\WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md | 735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35
C43 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_02_ERRATUM.md | 9b1255ffa486ffefa44489c3d582890bfe3c806445f47fc6700a5d20f86a3820
C44 | sha | T5\cl337_noise_addendum03\NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md | ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504
C45 | sha | T5\cl443_wayformer_plan_v0_3\out\WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e
C46 | sha | T5\cl992_wayformer_womd_training_package\WAYFORMER_WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md | 205bfbf986db38dfd77ea5f9fbe9acb9466c451878379b4732dd44af9ca3b53a
C47 | sha | T5\cl909_keyan2_womd_addendum05_freeze\WOMD_REGISTRATION_ADDENDUM_05_FROZEN.md | aec00634c446159585d1c051978fd11d9da50f22c2ae2fa5b98519439685434e
C48 | sha | T5\cl945_keyan2_womd_addendum05_erratum01_freeze\WOMD_REGISTRATION_ADDENDUM_05_ERRATUM_01_FROZEN.md | 2cc536e03e1240c8b570f2809c4ce9d61ed68aa11a04f193a1f45c091d467634
C49 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
