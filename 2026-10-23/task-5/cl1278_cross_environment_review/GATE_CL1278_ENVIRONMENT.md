# CL1278 | 论文数字的环境清单与读取前审查 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 15:45 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 本次处置
**未送签。** 负责人已将环境清单和审查方读过的回话列为每个模型申请 T1 或同级读取的前提。现有证据未齐，任何一项空白都没有用当前安装版本补作历史运行证据。相邻 PASS 仅审本文引用，不能放行运行。[C05][C06][C01][C02][C03]

**会被质疑。** 关键问题是两臂的动作是否稳定地落在不同主机、不同计算路径或不同行号，因而读数可能同时反映算法差和计算差。首选编号相同仍可能出现米级轨迹移动。先把两臂放回同一计算环境，再比较同窗结果。已发表式汇总不倒推环境。[C03][C04][C06][C15][C24][C33]

## 读表与当前缺口
ENV_CL1278_r2.tsv 的 35 行按同一账本和比较族归组。W4=N6−C-eval，W2=S(F0)−N6，W1=S(F0)−C-eval，W3=C-train−S0；前向、后续处理和对照的机器分开看。METRICS_CL1278_r2.tsv 列原数和推算。两张表最后一列的 C 编号**只查 SOURCES_CL1278_ENV_r2.tsv**，从数据行 2 起列出原件在 task-5 下的路径和 SHA。正文引用则查本文末表。脚本从运行记录提取数值、匹配键和版本，用入口及裁定解释缺项。只读取已存记录，未追加前向或评分。[C01][C02][C03][C04][C35][C36]

模型 | 数字、主机和设置 | 审查状态
---|---|---
AutoBot | WOMD 单对象 W1–4 的账本在 241，最高精度、每窗上限 128；R 运行 Python 3.10.22、Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900。06、08 的 R 用卡与 F 不同，三颗 V 均过。多对象 k=2、3、5 的复现子进程同一版 Torch，原账重现每颗 2,427,836 动作。nuPlan 开发三颗在 241，highest，128。[C03][C04][C23][C35][C36] | 🟠 尚不能把 R 的软件字段复制给当年 F 或每次多对象子进程。留出应用机不证明原前向环境。需补原头、子进程身份、各读数后处理绑定，按动作键对齐批位置。见环境表 2–11 行。[C01][C02][C03]
Wayformer | WOMD 06–08 在 241，预检 Torch 2.11.0+cu128，float32/highest，正式窗内连续 128 和实长尾批，单行证书分列。nuPlan 开发前向在 142 A100 MIG，241 保存副本并做开发拟合准备。06 原头、07/08 调查记录见同版 Torch 和精度。[C03][C10][C11][C22] | 🟠 142 与 243 的 31 窗比较有差，243 不接生产。保留 142 原链，不混入 243，额外 0 卡时。按分片核模型和软件字段，待 08 后链、正式读数环境及后续留出路径另验。见表 12–17 行。[C03][C04][C22]
MTR | WOMD 正式账本 F 06 在 241，07、08 在 139，三份身份均 Torch 2.11.0+cu128、medium。N6 用 S0 下游修正，S 在该窗候选中选择。S0 固定首行，候选行号、同批内容和批长可随动作改变。[C03][C15][C24] | 🔴 06 证书 C 的 5,140 窗在 133，08 的 2,213 窗在 133。08 两段零幅在 241 对 139 原账。证书对照混有主机差，S 与 N6 并非两台机器分别算臂。另有同机放置差。见表 18–27 行，nuPlan 不套用 WOMD 设置。[C03][C15][C20][C24]
NDPNet | WOMD 三颗正式源均为 243，逐动作单图。CL1072 原查见两个 Torch 安装记录，无法证明原进程导入版本；2.8.0+cu128 实测只绑定严格试验。118 包第 47 行同时引用正式 S0 和本机 S0。[C03][C12][C13][C14][C19] | 🔴 不启用 118 对 243 的混合核对。243 本机重复也有非零差，补齐三颗 V 后再判。见表 28–30 行。[C03][C04][C34]
DenseTNT | 现行 133 出主表；0.1 m 两臂均用 118。133 现场 Torch 2.8.0+cu128、NumPy 1.26.4、cuDNN 91002，118 N1 为 2.11.0+cu128、2.2.6、91900。均逐动作一行，输入转换 float32，保留双精度输出不证明矩阵运算精度。[C03][C07][C17][C18][C26][C27] | 🔴 主表与噪声表跨环境，禁止把 133 分母接到 118 分子。两表各自内部的既定两臂同源。未证实每个正式进程的精度开关和软件全清单。见表 31–36 行。[C03][C07][C30][C37]

## 先补救及其成本
- **DenseTNT** 推荐在第一次主读之前改为三颗 118 统一出数，133 仅作复现，先由负责人审定。现成 118 主账有六路 60 帧形状校验，存前 30 帧和分数，可生成 CL1257 第 21 行要求的读数输入；换源需重建三份 R9、来源、校验与绑定。若签定前 30 帧足够且已有主账获准沿用，额外训练和候选前向均为 **0 卡时**。若要求保全 60 帧或历史执行身份无法补齐，则 118 原 30 帧不能还原，须另签全量重写；按原 133 单颗 08 从 01:42:57 到 11:54:23 推算三颗约 30.57 卡时，仅作异机排程参照。当前不改 CL1205、不写第二次 BASELINE、不抢 118。详见原裁定第 27 行，CL1202 第 34–41 行，r4 第 491–494 行。[C07][C25][C26][C27][C28][C30][C31][C32][C21]
- **MTR** 在 T1 前先裁定精度和证书范围。优先把同颗 F 和 C 固定在同一套环境。按 139 实测每动作毫秒数乘 3,150,786 再除 3,600,000，最高精度 F 每颗 3.46 卡时，完整 C 26.92 卡时，三颗合计 91.13 卡时。只重算原精度跨机 C 的 2,718,026+1,118,911 个动作，按 30.448894 ms 推算约 32.45 卡时，未解决同机批差。零幅、噪声和顺序账按新主账另计，上述数均不含它们。CL1245 暂停，1,358 窗不并入。核对登记适用范围后另审。[C04][C08][C09][C15][C16][C20][C24][C38]
- **NDPNet** 若保留 V，先按 243 严格设置同机重建三颗与配套零幅，不把严格新输出与默认旧账配对。第 7273 号记录第 6、9、13、16 行仅证明一个窗 899 行两次重复。以原三颗启动日志至退出标志间隔分别乘严格与默认实测耗时比 246.205/94.244 至 270.835/78.531，得 122.07–161.14、145.36–191.89、147.26–194.40 占卡小时代理，合计约 414.68–547.44。含共享时段，不能当独占实测；仅主账，未含 N2、曲线与重新验收。[C02][C04][C12][C13][C14][C34]
- **AutoBot 与 Wayformer** 对照先查原运行记录及已做的同批复现。若正式臂混机成立，在各自原生产环境同批重放受影响的两臂。无动作清单及同路径计时前不给虚构卡时。保留原机且不引入诊断机时，本次安排没有追加前向。[C03][C05][C10][C11][C22][C23]

## 更正与后续签字
CL1275 第 41 行将 08 无序六路集合变化写作 6,938。按 TABLE_CL1244_SOURCES.tsv 第 5–6 行，4,674 + 2,396 = **7,070**。06 为 4,445，07 为 6,408，三颗合计 17,923。首选变化 4,738，有序六路变化 50,965，均不变。原件保留。[C04][C15][C38]

这次交的是环境缺口清单。每个拟入论文数字须在相应读取申请前落实两臂的实际前向与读取身份、软件版本、精度和装批。仍有缺证、环境混杂未处置、或未收到审查方回话时，不递交读取签字。本件不授权任何重跑、变更或读取。[C03][C05][C06]

```claims
C01 | sha | T5\cl1278_cross_environment_review\SOURCES_CL1278_ENV_r2.tsv | bec11e4a4a7baa20ad821441b5bd78d6749eba18058a2826077f76643044482c
C02 | sha | T5\cl1278_cross_environment_review\extract_env78_r2.py | 31666bf1b7200c4b75f50e7732778e43cf38c38a5ba2f024bb79eb546b8a0092
C03 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C04 | sha | T5\cl1278_cross_environment_review\METRICS_CL1278_r2.tsv | 64e2012441e28d595bb3f5e4dc4fec426c3e550e3cb76fd1d94136ef865b7c44
C05 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C06 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278.txt | bea98b445ab72aed35bc62fdfb579c580fe542b5f26394ab9776a60c79046995
C07 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C08 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C09 | sha | T5\cl779_wayformer_amendment_03_packing\AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 6dd9cd9f6bf709eb7411301db7fde4d92d42d2dcf8dc5e0c465da15dfd3cf301
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C12 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7273_10.4.42.243\stdout.txt | dae225f8b57e86905603c62a8ddb22445edc36cd00213bd3aba40f97a7baeef1
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C15 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\TOTALS_CL1077_01.txt | 40494d4aeba881644d2fe87193e0ea13b0e9726df78434a260bb71ecf7935a07
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1272_118_total01 | 24004e490cd4774784dce51443ed99ba60d006a3d4a976cc11a1777229573985
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | cd06588900edd0b2d9904ba9b43f02a839a8256a887b60304e20902971fba897
C20 | sha | T5\cl1234_mtr08_r_diagnostics\REPORT_CL1234_MTR_R_r2.md | d3e43db96f736b009e79ad5e8bef508869e4515abcb96050930865f0a1c115b5
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read04 | 29f0cd630120649dbadc63936234c7ce0aee5376aa5ffea3e40108c503623fec
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C23 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C24 | sha | T5\cl1238_mtr_womd_batch_provenance\REPORT_CL1238_MTR_S_N6_BATCH.md | 3ee2c1a60823cb168a03b349ae65ca6220f011de7727e182427301c3acc43071
C25 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C28 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C29 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C30 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C31 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_DENSE08_LEDGER_FINAL_20261213.md | d80531db763207715ff27e40c1e97b2226409d993a59cfb90064ffdd6fef1dac
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\dense08_final_133_01.txt | 3373a9f7c9ddece32cf83eae130e509a066f395b33fc09ecde3785ebb6cc6ac9
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\REPORT_CL1255A_133.md | 658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C35 | sha | T5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md | 6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51
C36 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1274_118_read03 | 95c36de58a6d5f6bf26da8456d792d9b7dbda96993723acca0b613ac1c4ce1f5
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\REPORT_CL1275.md | b415557d76b2aa608cb150624724a53c9fe7022b7003b774af0540d1cce52267
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
