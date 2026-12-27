# CL1298 | NDPNet WOMD · 无噪声主读的独立性和 V 失败边界 [N01]
Tier 2 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 20:46 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 一　建议与事实更正 [C01][C02][C03][C05][C25]

**保留 243 三颗原账，先解决主读环境和 K6 证据。暂缓重建、K6 送签及一切实际读取。** 按冻结合同，T1 可以独立于噪声生产及 V 成立。现有材料尚不能批准 T1。单凭同机重复有微小差异不能作废 W4、W2，也不能证明其稳健。原 V 要求不变，当前不能放行这个模型的 T3 和 T4 [C01][C02][C03][C05][C07][C25][C27]。

更正 CL1290 中可能误读的口径。06 原脚本第 6、10、20–23 行，07、08 各第 10、20、25–27 行锁定同一 243 实体 GPU、项目 venv 和 cuda:0。三份启动脚本均未显式设置 cudnn.deterministic、全局 deterministic_algorithms、cudnn.benchmark。历史进程实际三值、矩阵乘设置、实际加载构建及扩展仍无直接依据。#9412 第 5–6、10–11、15–16 行显示旧日志和回执缺版本字段。项目 Torch 2.8.0+cu128 只是在场两个候选中唯一可用 CUDA 的版本，不能倒填。CL1279 复放 #9414 第 98、110、122 行才是实测 highest、三项 False，见环境表第 2–4 行 [C08][C15][C18][C19][C20][C21][C22][C23][C24][C26][C30][C31]。

## 二　证据与影响范围 [C02][C03][C04][C06][C07][C29]

- **确定存在反例。** #9395 第 24–55 行，06 两窗 653/653 个同键动作，身份、键和值检查没有列错。前 30 帧最大单坐标差 0.00953612 mm，分数最大差约 1.848 × 10⁻⁶，首选改变 0。非零本身足以否定这次观测的全等。C06 第 63 行的 bitwise_equal 统计是 60 帧差与分数差算术为零且首选相同，不能把 0/653 解释为前 30 帧有 653 行的原始字节都不同。第 75、82 行返回码也不等于逐位验收。没有三颗全量 V 回执和故障率，不能归因并行、硬件或某一算子 [C06][C07][C29][C32]。
- **R 与 V 分开。** C04 第 19–20 行、C03 第 211、527–528 行。N1/N1b 零幅走 R，在 WOMD 判前 30 帧、六模态、最大差不超过 1 mm 且首选相同，超过 0.1 mm 要调查。N2 零幅 V 是已存动作字段逐位比对。R 的容差、S0 的实测底噪或小样本首选不变均不能代替 V [C03][C04][C06][C23][C29]。
- **直接受阻。** C03 第 278–282 行，第 10 项第一步须 V 及每颗 R(0.01 m) ≥ R(0.1 m)。此处的 R(ε) 是扰动下的保留量，与上段零幅 R 闸名称相近，含义不同。不能给出后续重测分支及稳定性句。N2 的 R、H̄′/H̄、S、T′、S′ 缺合法噪声读数。原 T_B 在来源和目标过门、动作匹配且两条迁入比皆有时只用 T1，仍可单独定义 [C02][C03][C05]。
- **受共同准入限制。** C02 第 103–104 行、C05 第 12–13 行要求模型三颗通过回执、逐颗已封存且列名的四件读法子集、对应 T1 完成且过可用性门，再逐次单签。06 无 V 通过依据就不能用其余种子拼 T3。第 9 项 0.1 m 的 ρ 和 ρ_b 及候选数匹配在算式上不用 N2，但当前不能越过 T3 单独评分，搜索判读还须三颗过门、六带齐全。T4 大幅曲线只展示，须另行封存、签发和成功 T3，遗漏特例也不撤销模型级闸。不能倒推旧主读失败 [C02][C03][C05]。
- **扩大停线有明确条件。** 数值不等与原账身份错绑分开。C02 第 73、119 行及 C03 第 226–233 行，若追查牵涉原赢家、原动作账身份或次序，则沿实际依赖追溯全部受影响量，包括已有主读，第 9、10 项都停判。缺记录不按弃权。未受牵连的 W 不自动失败。一个零幅反例不足以认定原账损坏 [C02][C03][C07]。

实测底噪表第 2–5 行将两窗 N2 与各颗固定前八窗 S0 复放分列。S0 每窗一动作，因此两种平均相同。两窗 N2 的现成汇总没有逐动作首选轨迹位移，不能用峰值代 A 或 W。无 T1 效应量，不作倍数比较。所有历史实际软件、精度缺项同样适用于逐数字表里的原账臂，不能拿 241 接收机补 243 的预测器。118 对 243 继续停用 [C15][C23][C24][C25][C27][C29][C30][C31][C32][C34]。

## 三　T1 可分离，尚未可执行 [C02][C05][C08][C09][C10][C11]

1. **合同直接依据。** R3 第 101 行写 “it has no noise-product prerequisite, including for the main joint analysis”。第 106 行明确这两模型替换了 A04 原先先过噪声闸再读的顺序。第 70、119 行将原输入第二轮和同输入重测、噪声产品分开。R1 第 11 行写“不等待噪声或曲线”，第 13 行把主联合单列。无噪声 E9 安慰剂和原输入第二轮随 T1 走。独立成立只表示不要求先解决 V，其余约束全部保留 [C02][C03][C05]。
2. **三颗入口与支持集。** R3 第 59–62 行。三颗主账须全部完备且原回读被接受，不能自行退到两颗。C08 第 2–4 行、C11 第 11、27–31 行有来源、回读与 60 帧向 30 帧派生核验。C09 第 12、18–22 行每颗 5,858 窗、3,299,254 行，3,247 有替换，均为最终过滤前。C10 第 9–15 行是读取侧分颗摘录。签前须核拟用版本的有效绑定及训练侧依赖。T1 内再过最终场景与可用性门，不能提前宣称三颗过门。联合按场景先平均过门种子再共用索引重抽。只有一颗过门只报该颗，不给 W 状态 [C02][C05][C08][C09][C10][C11]。
3. **W4 与 W2。** R3 第 43–46、56–57 行。W4 主量为 N6 减 C-eval 的收益，仍须按折核校正、细层回退、F0 岭预测、轴、幅度和出手门。W2 关键次量为 S 减 N6，另须完整实际候选、伪目标、数值键顺序、并列首大和独立调参。两者均按全部最终场景配对。W4 不证明替换价值，W2 不单独识别纯执行器效应。未证同环境时不以首选不变替代出手和选臂核验 [C02][C09][C25][C34]。
4. **S0 / F0。** R3 第 25–30 行、C09 第 18–22、32–38 行。A1–A5 已核原生六路、首选、动作、位姿、折及来源，S0/F0 有输入接通证据。F0-29 用赢家几何与六路端点离散度。F0-36-weight6 敏感性单独做每窗六分数归一及头两名差，各自拟合。输入核对不等于折内真实结果。W3 及训练侧分层另需 C-train，C28 第 9 行仅有到货摘要。R3 第 115 行所述旧代码对外表的依赖须由实际适配器解决，不能用假表 [C02][C09][C11][C28][C34]。
5. **硬缺口。** R3 第 76 行 K6 要求最终读取器、适配器与配置绑定逐故障证据，预置植入、独立复算和打断，合成结果跑全规模、两策略、嵌套拟合、门、逐颗及联合。C09 第 26–28、34–38、47 行还缺最终主链实证与签发。不能借用其他模型或用 V 替代。另有负责人环境硬门、实际隔离、一次访问记账与独立签署。本轮保留缺项，既未送签也未执行 [C01][C02][C05][C09][C25][C27]。

## 四　资源和最小替换范围 [C01][C02][C12][C13][C16][C17][C33]

| 目标 | 当前最低必要动作 | 成本口径 |
|---|---|---|
| 只保留无噪声主读路径 | 不因 V 自动重做主账。保留原 243 身份，补齐运行证据，解 K6 和读者准入。若始终无法核历史环境，原账仍不能送签 | 新增主预测 0 卡时。读者与 K6 费用另计，暂无正式计时 [C01][C02][C09][C25] |
| 查明已见冲突 | 先限 06。有事前批准且证实为对照端缺陷，旧源确实有效时才可能只重做受影响对照并完整重验。不能反复试至相等 | 不能从两窗反例推出只补两窗就够。全量范围由每颗逐键 V 决定 [C02][C03][C06][C07] |
| 必须替换预测器执行环境 | 保留合格权重、名单、折和训练，不重训。每颗被替换的种子完整重做 S0、D、R、O，原生六路 60 帧、分数、首选、身份及回读。替换该颗 S0 参考、R9、A1–A5、F0、K6 和联合绑定。同一比较不得混旧新。仅在其他种子也缺有效来源或须统一环境时扩至三颗 | 06 单颗 122.07–161.14 卡时仅为情景，不能据此认证全模型。三颗主账 414.68–547.44 卡时为情景。以新环境重做比较须重新取得全部适用证据 [C02][C08][C09][C11][C12][C13][C17][C25][C33] |

**增量不能按整套相加。** 成本表第 2–12 行按 C16 第 23 行起和 C17 原计算列三颗规模。原始主账 158.735 作业小时含共卡及 I/O。用 06 一窗 899 个动作默认与严格各两次墙时构成的 2.6124–3.4488 倍推算。严格试验两次相互一致却与旧 S0 仍不同，实际日志没有证明最高精度全组合。若直接套同一窗绝对吞吐，三颗主账约 752.96–828.28 卡时。两种情景不能相加，均非保证上限 [C08][C13][C14][C16][C17][C26][C33]。

- 假设所有行与重建主账等速。零幅 R 若 N1 和 N1b 共路径只算一次，三颗约 377–497 卡时，否则再加同量。V 全主键不含 O，约 396–523 卡时。正幅读法子集约 1,545–2,040，展示曲线约 2,260–2,983 卡时。R、V、正幅及曲线原本即有登记义务，旧产品与新来源不配套时才形成废弃重做。新增量为新主账加各阶段新需工时减去保留方案本来仍需投入的同阶段工时。缺逐颗完成与可复用清单、各臂新旧实测速率，不能给净增总数 [C02][C04][C12][C16][C17][C33]。
- 另列读取侧。C11 第 27–31 行记录历史 243 导出和核验 9,683 秒，C09 第 12 行已有 241 侧 86 CPU 秒、258 秒墙时。重新签收和绑定、独立 K6、正式读取尚不能由此定时。C-train 环境若受影响须另验。第 9、10 项及联合只有获准完整链成立后才可恢复判读 [C02][C05][C09][C11][C28][C34]。

## 现在需要负责人决定的事项 [C01][C02][C25]
本轮维持原账、原 V 和 K6 暂缓，无新增执行申请。建议优先解决可由已有来源关闭的主读条件。只有原环境无法验明且该模型必须入表，或必须取得完整噪声结论时，再按上述范围裁定是否接受重新生产的成本。继续保留且证据缺失则该项留缺，不把未通过当零效应 [C01][C02][C07][C17][C25][C33]。

```claims
C01 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C03 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C04 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C11 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | f009287085ccecd08a57979d3eaf5610de88a5aed2651179877dafd49027ac08
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\stdout.txt | dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1
C15 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C16 | sha | T5\cl1290_ndpnet_rebuild_estimate\hours90_r2.py | 7601d39bad653f708b546f70bfc399791c5b67d2f18384e489b455d57b2f085c
C17 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290.tsv | 6d519fcf55797962af2701484449eb5595ade4dc7ea4eb59584b7a4238da00ce
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP08_243_FORMAL_CL1017.sh | 1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9412_10.4.42.243\stdout.txt | 599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\stdout.txt | ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7
C23 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C24 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C25 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C26 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290_NDPNET.md | 1379dc37d1e1f550c4f785e4de33f0ef2773fd34b6b99c78ba5b4ec7ab4b57bd
C27 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C29 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C30 | sha | T5\cl1298_ndp_v_scope\derive98.py | 727d2bd2a0ce238220e3b9973d45cfa590a5590d10f5feb992eff596d3262573
C31 | sha | T5\cl1298_ndp_v_scope\ENV_CL1298_NDP.tsv | 9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06
C32 | sha | T5\cl1298_ndp_v_scope\OBS_CL1298_NDP.tsv | 89fb8ac395f67295e123f24918afe1b69332e81b85b6c202a7cc0459ec9b4a17
C33 | sha | T5\cl1298_ndp_v_scope\COST_CL1298_NDP.tsv | c1bb42527bec4b2873760e179987d65a534c0da936e76741ba3e4f6bca13f5a8
C34 | sha | T5\cl1298_ndp_v_scope\METRICS_CL1298_NDP.tsv | 8ebc4dcd3049b8452642b2fb5059de1bd677487baae9254aa66cb2d24f514829
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
