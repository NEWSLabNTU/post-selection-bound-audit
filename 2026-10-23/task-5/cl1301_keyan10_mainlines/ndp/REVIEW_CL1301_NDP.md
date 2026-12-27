# CL1301 · NDPNet WOMD · 无噪声主读独立验收 [C300]
Tier 3 - A mistaken interpretation could affect an irreversible read. Hold execution and preserve the evidence.
Action: none

科研（10） · 2026-12-15 21:37 台北 · 研究协调审查稿 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis [C491][C492]

## 判断

保留 243 三颗原账，维持原 V 和噪声暂停。W4 检验在 C-eval 之上用 S0 信息做方向修正的实际收益，W2 检验在各自调参和查询代价下 S 相对 N6 的额外收益。合同 N02 第 70、101、106、119 行及 N05 第 11、13 行允许主读与主联合不等待噪声。可独立提出科学问题，实际可读条件仍缺。没有真实 W 值、可用性结论或噪声解释。[C300][C902][C905][C900]

逐项核对见 CHECKLIST.tsv，列已有、仍缺、旧记录可补性、最低补救、类别与行号。PRODUCERS.tsv 第 5–7 行来自 N08 第 2–4 行，三颗原始退出格式不同，按行原值核，未把读取端摘录当上游原回读。[C1603][C1819][C1605][C1820][C908][C910]

## 原始反例的范围

N29 第 25–43 行为 06 两窗 653 个同键动作。身份、键、值检查失败列表为空，前 30 帧最大单坐标差约 0.009536 mm，首选编号变化为 0。非零即可否定已观测逐位相等。N06 第 60–65 行的 bitwise_equal 用 60 帧与分数差算术为零及首选相同，不可把计数换成前半逐字节失败率。没有全量失败率或从这两窗算出的动作均值和窗最大均值。N03 第 211、280 行要求 V 逐位一致，R 的容差不通用。未过就不作 T3、T4 或噪声解释。[C929][C906][C903][C932][C902]

若补证显示原账身份、动作次序、原赢家或应到记录错绑，则按 N03 第 226–233 行与 N02 第 73 行追溯受影响主量，暂停第 9、10 项判读。当前反例没有提供该证据。不得删行、把缺失记作弃权或由一次反例决定三颗全量重建。[C903][C902][C907][C300]

## 主读验收顺序

1. 先核三颗生产、回读和转运链，以及历史环境。N18–N20、N21 第 2–16 行及 N31 第 2–4 行可证项目 venv、设备选择和每动作一图。原脚本未显式设置三项开关，原进程实际值、矩阵精度及加载版本未知。N22 第 98、110、122 行才是 CL1279 复放的 Torch 2.8.0+cu128、highest 和三个 False。八窗单行 S0 复放不能代表全菜单。逐数环境表沿用 N34，须把预测机、241 读取机和 118 训练校正分列。[C908][C911][C918][C919][C920][C921][C922][C923][C925][C931][C934]
2. N09 第 18–22 行、N10 第 9–15 行和 J04 第 18–81、161–171 行是筛前输入证据。每颗 5,858 窗，3,299,254 行，3,247 窗可替换。按 N12 第 2 行四类核数，保留 K31 物理槽序、折、原生首大和重复模态。主 F0-29 留赢家几何，敏感 F0-36 按 S0 内六分数除以和，独立拟合，不引入概率解释。[C909][C910][C1804][C902][C912][C905]
3. W4、W2、三颗最终场景、可用门及共用重抽只能依最终入口证明。检查折内排除、残差、轴和步长、严格出手、S 的真实 R 与数值顺序、回落、按场景联合及 W1 的配对恒等式。主联合须等三颗完成，用过门种子场景内均值共用重抽。过门两颗须明示两颗，少于两颗无合并状态及 Δ。合同 E9、原输入第二轮和 S5 均在主读范围，不能另读。[C902][C905][C909][C1802][C1803]
4. W3 和训练分层依赖 118 训练材料。签收只证身份，旧 CL436 第 50 行会索表。J02 第 137、189–205、329 行和 J03 第 272–284 行显示实际表适配、无表状态和独立分层消费尚需验证。跨机单环境补救仅在 243 历史构建可证时才考虑同构建训练校正，参照 D32 第 45 行历史核心 63.7 分钟，约 1.06 卡时，未含搭建、验收或等待。若缺项仅按合同范围留缺，不能填假表。[C832][C834][C1801][C1802][C1803][C902][C925][C928]
5. N09 第 26、32–38、47 行仅到候选。最终运行时、逐颗唯一授权、隔离、原始退出与故障处置未验。K6 依 N02 第 76 行锁最终模型、读者、适配器和配置，事前确定可识别的植入、独立复算、打断与逐故障证据，全量无标签输入及合成结果贯通双策略、内外拟合、门、逐颗及联合。正对照与合同 E9 安慰剂分列。未执行，不能沿用小样或另一模型的结果。[C909][C902][C905][C1802]

## 下一步与签署

仅查 243 旧进程可归属的版本和精度记录，并把能继承的原账摘要映射到最终候选。预估 1–2 人时，0 新增卡时。若确无记录，先按受影响种子列缺口与需重做的最小依赖交负责人裁定，不因 V 自动重做。最终 K6 尚无可信耗时。后续只有改变主源、重建、正式接口演练与实际访问等新增行为另审，本轮不送签 T1、T3、T4。[C300][C925][C927][C909][C902]

## 原件定位

行号从 1 起。短码与文末 SHA-256 声明的对应关系如下，T5 为本机项目根。

Q00 [C300] · H91 [C491] · H92 [C492] · N02 [C902] · N05 [C905] · N00 [C900] · W03 [C1603] · J19 [C1819] · W05 [C1605] · J20 [C1820] · N08 [C908] · N10 [C910] · N29 [C929] · N06 [C906] · N03 [C903] · N32 [C932] · N07 [C907] · N11 [C911] · N18 [C918] · N19 [C919] · N20 [C920] · N21 [C921] · N22 [C922] · N23 [C923] · N25 [C925] · N31 [C931] · N34 [C934] · N09 [C909] · J04 [C1804] · N12 [C912] · J02 [C1802] · J03 [C1803] · D32 [C832] · D34 [C834] · J01 [C1801] · N28 [C928] · N27 [C927]

```claims
C300 | sha | T5\cl1301_keyan10_mainlines\REQUEST_CL1301.txt | ddcee5e6fa31ce272cf1f11dbf7e664cf734bdef491db4987d5f93eaf6b1b840
C491 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C492 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C902 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C905 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C900 | sha | T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md | 2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012
C1603 | sha | T5\cl1301_keyan10_mainlines\ndp\CHECKLIST.tsv | 7f4a3c189dd5465b54024d8459004c5e01d4947829409f6c26982ff07d0c1e35
C1819 | sha | T5\cl1301_keyan10_mainlines\dense\PRODUCERS.tsv | 4a2277547caf9cc763f13e6933b2258bb3d3703007b9cdcb5aa399f01af594ae
C1605 | sha | T5\cl1301_keyan10_mainlines\dense\estimate.py | b19cd3bfe0d4826cd1ca23aa3dc660d1094a680fff60fec47acab49795e807ab
C1820 | sha | T5\cl1301_keyan10_mainlines\records\reader_review_r3.txt | 9b6ca917de606455b350c502579b5532815fbfc1165dfdffa288e8af1ec2063d
C908 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C910 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C929 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C906 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C903 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C932 | sha | T5\cl1298_ndp_v_scope\OBS_CL1298_NDP.tsv | 89fb8ac395f67295e123f24918afe1b69332e81b85b6c202a7cc0459ec9b4a17
C907 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C911 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C918 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C919 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C920 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP08_243_FORMAL_CL1017.sh | 1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f
C921 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9412_10.4.42.243\stdout.txt | 599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817
C922 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\stdout.txt | ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7
C923 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C925 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C931 | sha | T5\cl1298_ndp_v_scope\ENV_CL1298_NDP.tsv | 9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06
C934 | sha | T5\cl1298_ndp_v_scope\METRICS_CL1298_NDP.tsv | 8ebc4dcd3049b8452642b2fb5059de1bd677487baae9254aa66cb2d24f514829
C909 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C1804 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C912 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed
C1802 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C1803 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C832 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C834 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C1801 | sha | T5\cl436_womd_reader_implementation\code\womdr\arms.py | debec0c5b78329ae569f6bf9874ebfeaed797477d2350ee2f177515a4aa8a7f0
C928 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C927 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
```
