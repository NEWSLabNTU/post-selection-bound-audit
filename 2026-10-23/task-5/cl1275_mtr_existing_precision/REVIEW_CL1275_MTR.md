# CL1275 | MTR WOMD · C 的登记用途和 139 同机复算 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:03 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**C 进入登记敏感性读数。** MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md 的签署 B 第 261、263、266–267 行规定，F 是主账，逐窗按连续 128 动作和实际尾批前向。C 每次一动作，须覆盖全部动作。每颗在同一次获准访问内先算 F 的原始量再算 C，回执分开。选择、拟合和支持集固定在 F，C 不重拟合 [C02][C03][C04][C15]。

第 266 行引入修订 03 §5A。涉及自车主账最优可达量、策略与分项、门槛、描述量、加性、排序、迁移、概率加权 ADE 与 minADE。第 263 行分别绑定完整 64 路和实保留六路。噪声和非自车独立账本不进入双读。故不能把 C 仅作一次批大小单测，也不能把 C 改为主账或改成抽样后称完成原登记 [C02][C03][C04]。

## 同机 medium 已完成 [C05][C06][C07][C08][C09][C10]
139 原账 CPU 只读，无新前向。07、08 共 68 窗、38,550 动作。以下是前 30 帧最大单坐标绝对差，不是欧氏帧均值。身份变化的行不能解释成同一条轨迹的小扰动 [C05][C07][C09][C10]。

|原 F 对原 C|动作数|超 0.1 mm|超 1 mm|峰值 mm|original.tsv 行|
|---|---:|---:|---:|---:|---|
|64 路同编号|38,550|38,550|38,550|2,467.791|74 [C10]|
|两侧各自首选|38,550|34,173|4,376|1,303.885|75 [C10]|
|限首选未变|38,499|34,122|4,325|10.582|76 [C10]|
|保留六路按位置|38,550|38,550|18,153|17,299.782|78 [C10]|
|限六路同序|38,293|38,293|17,896|56.000|79 [C10]|
|保留六路的交集按相同编号|38,550|38,550|18,015|56.000|81 [C10]|

首选变 51，六路顺序或成员变 257，其中集合变 107。4 个指定窗和 64 个随机窗合并，仅描述这批动作 [C05][C09][C10]。

## 三颗全账 [C14][C15][C20]
每颗 3,150,786 动作，来源见 TABLE_CL1244_SOURCES.tsv 第 2–6 行。下表按种子求和。08 的集合数为第 5、6 行 4,674 + 2,396 = 7,070，替代 REPORT_CL1275 第 41 行的 6,938。合计 4,445 + 6,408 + 7,070 = 17,923 [C05][C14][C20]。

|种子|首选变|有序六路变|集合变|F / C 来源|
|---|---:|---:|---:|---|
|06|1,529|14,023|4,445|241 / 241 有 718 窗，241 / 133 有 5,140 窗 [C14]|
|07|1,472|17,368|6,408|139 / 139 共 5,858 窗 [C14]|
|08|1,737|19,574|7,070|139 / 139 有 3,645 窗，139 / 133 有 2,213 窗 [C14]|
|共 9,452,358 动作|4,738|50,965|17,923|混合来源不能单归因于放置 [C14][C15]|

## 精度与停点 [C01][C02][C03][C04]
MTR 设计第 282–302 行通过 B 第 266 行移入。修订 03 第 7–10 行要求同权重、同输入、精度和确定性设置一致。超过 0.1 mm 查因、超过 1 mm 的比较查明前不能解读。核到的是配对一致性，未找到要求 WOMD 必须 medium 或 highest 的指定值。DenseTNT/NDPNet 的 R3 不能替 MTR 指定精度。训练交接第 60 行为 32-true、medium，训练入口第 232、301–302、570 行无验证载入器，不能填独立验证精度。原推理脚本第 243–245、704、719 行与三份实际身份第 1 行支持 medium [C02][C03][C04][C16][C17][C18][C19][C21][C22][C23][C24]。

highest.py 第 157–195 行只存汇总。summary.tsv 第 26–28 行显示最高精度两摆放首选和有序六路均未变，但 64 路中 25 个动作超 1 mm。限定首选或六路各自只能界为 0–25 个，最大值在 0–237.511 mm 之间。固定摆放改精度，首选变 389 / 398，有序六路变 1,464 / 1,479。不同编号时不能用同编号峰值约束实际首选或按位六路。缺失格按 bounds.tsv 第 122–136 行保留，未代填、未补跑 [C11][C12][C13]。

当下两方案均不选。跨机 C 按主机补齐只能处理来源，07 已在同机仍有差异。提高精度可以改善这批动作的身份稳定性，却没有清除坐标超线，也不授权减掉 C。CL1245 继续暂停，08 两段 1,358 窗不并入，首次读取前由负责人裁定并固定精度和证书覆盖 [C01][C02][C04][C05][C10][C13][C14][C20]。

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C03 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C04 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\REPORT_CL1275.md | b415557d76b2aa608cb150624724a53c9fe7022b7003b774af0540d1cce52267
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\CLAIMS_REPORT_CL1275.txt | 0c9cfebb9fc1b5e6cf05cdc26eaedad76031344ad40a3fbd60a0fb432a5b1da3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\compare.py | 028d7fb1a1579a2809f824a8a2669017d71e589c8d803f5864c86abc3bcdfbd3
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\read.sh | d9729c14a0cd97a60c7caa9959c6ec7a963ca83998ab2379abe895a282387842
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\tables.py | a2b4d93be90a8a3310bf61734ad0004b3b6acd72174704da724f138af040e962
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\original.tsv | 54e1597d2838a2519bf792c7b5e4dc02d4d4e8c4eba0a6777fa86a41a3f15d82
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\bounds.tsv | c3381265d6bfcd72da199dd1c02997431c2db98d76b2f89f4b0ff20fc95126cd
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C14 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\HANDOFF_CL829_WOMD_241_20261206.md | 3fc2fe3dce88982f313615f4472dd8eb7f39a9b2542788175d711d6e25cc8ae4
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\records\entry_evo_6124\train_entry.py | 2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\label_free_throughput_20261206\womd\tools\derived\womd_throughput.py | 8cf38d3d187a0ac6f4bd7b2fab302c581eeeae61e125f54773a3bdb2e7443f05
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\241__s06_formal__RUN_IDENTITY.json | 0f81d9197123a7ce04205ac533a505de42b2621c64d0e388ab14c7aadb1bfb27
C20 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C22 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C23 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s07_formal__RUN_IDENTITY.json | d971beb42aef050f7b2029fff3ed42d0ee7f90c430d07ccb2014f419b821d790
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1118_inputs\copies\139__s08_formal__RUN_IDENTITY.json | 4a24b9192c59612ee4cf7cc56785e5f55541ed369bb958694c41ba44c8cc01ce
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
