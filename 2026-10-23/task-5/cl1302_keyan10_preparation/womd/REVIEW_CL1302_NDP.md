# CL1302 · NDPNet WOMD · 既有生产证据结案、无噪声读取器和 K6 [C01]
Tier 3 - An incorrect decision could compromise the one permitted read. Hold execution and retain evidence.
Action: none

科研（10） · 2026-12-15 22:26 台北 · T5 / cl635_skills_release_active · v6 · research-core、research-analysis · 仅供审阅 [C02][C03]

## 论文判读的阻塞

三颗原账保留，零幅 V 不降，噪声暂停。原 06 两窗 653 动作的反例只否定逐位条件。身份、动作次序、原赢家若另有错才追溯主读。无噪声报告不依赖噪声通过，主账生产环境和真实准入仍须闭合。[C01][C04][C05][C06][C07][C08][C09]

本轮 39 份 NDPNet 既有材料及程序。ENDS 第 5–7 行将三颗生产回执、适配器、权重、库、日志摘要与 N08、N21 第 2–16 行逐一核对。原日志分别为 14、5,871、5,870 行，三次原有日志检索均无版本记录和运行键。另查启动凭据、进度、读回、入口和已放行的历史汇总，未补到同次构建和实际精度。N31 的每动作一图与指定卡可继承，N22 复放的开关不得回填。结束现有来源补查，不轮询、不再用今日环境推断当年状态。[C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20]

## 最小补救按用途分列

下表为原速率卡时估计。逐项见 NEED，分母为各自原日志出生至退出的墙时乘动作占比。每列独立，含前列的项目不叠加。严格情景用 #7273 同一 899 行时间比，只是压力情景，含原并跑及等待偏差，不能作为可保证上限。[C13][C21][C22][C23][C10][C24]

| 颗 | S0、F0、CV 门模型侧和 W4 | 再含实际 R 的 W2、W1 | 正式完整主账 | 完整主账压力情景 |
|---|---|---|---|---|
| 06 | 0.083 | 42.52 | 46.73 | 122.07–161.14 |
| 07 | 0.099 | 50.63 | 55.64 | 145.36–191.89 |
| 08 | 0.100 | 51.30 | 56.37 | 147.26–194.40 |

前列为 5,858 个 S0，每个含全部六路、分数及原首大，两视图共享。中列共 3,002,318 行，含 2,996,460 个 R。若 S0 更新而候选仍旧，不能支持同环境对比。CV 本身、名单和折不新增模型前向。W3 评估侧同 S0，训练侧及 E10 另需同颗训练来源，三颗历史合 63.7 分钟，每颗 0.354 卡时仅等分代理。无表按依赖留缺。[C06][C25][C24]

完整主账还含 D 和 O 各 148,468 行。R3 第 62、101、106、119 行、R1 第 9–14 行不允许拆开正式主读。当前三颗都缺环境。若日后必须改成可证明的新环境，维持合同的最低完整覆盖为三颗各一套，约 158.74 卡时旧速率，压力情景合 414.68–547.44 卡时，再加派生和验证。局部数仅界定论文依赖，不能用作拆读或替代账。现不申请重做。[C06][C07][C26][C24][C01]

## 最终入口草稿的实际差异

CL1268 三份更正摘录和 W15 的每颗签收摘要独立重算相符，W22 逐颗列证。用途是接收端 A1–A5 和 S0/F0。旧 CL1257 主程序第 94 行丢弃 J04 第 124 行的摘要返回，不能据此声称真实入口已比对特征。本轮在 reader.diff 和两份独立副本核身份、上下文 N/L、物理次序、折、三颗各自的完整行数和两视图摘要。扫描时在同一已核块重用真实 prepare_scene，逐字节对照两套路径后比对核签的 S0_F0_sha。与提前摘录的匹配不代表新路径已执行。[C27][C28][C29][C30][C31][C32][C33][C34][C35][C36][C37][C38][C39][C40][C41]

无表与错绑定分开。读前已有受信裁定的缺表或无效表才传 None，W3 及依赖留缺。声明可用却不匹配即停，不能临时改报无表。E10 训练分层仍待真实接口。草稿仅为原树相对路径覆盖件，不能从平铺目录直接投产。按实际导入重绑，须补独立运行时、受限输出和恢复、最终审批与证据。审阅配置 review_only 及五项空字段继续拒绝。立项的 K6 程序称 E9，不能和合同第 63 行真值残差安慰剂混用。[C40][C41][C42][C32][C33][C34][C06][C43]

## K6 的判据准备

CL1273 第 29–34 行已批准读前固定毫米剂量和恢复要求，前一轮的 5/10/5 mm 已撤回。本轮不重问。CL1276 第 13–21 行指出旧 r3 把三抽下限 M 当门。独立草稿只将 M 记描述。B 是 19 次零档绝对水平最大值，按已签要求比较 U>B、I>0、V>max(0,V_ref)，逐格固定向上封闭与三抽恢复。此处 V 是换目标后的收益差，和噪声逐位 V 分开。不得把经验最大值说成经校准错误率。[C44][C45][C46][C47][C48][C49]

剂量候选仍为 100/3、100、200、300 mm。P1 横向，P2 横向符号定纵向搜索，原动机未记录，用相同二维替换向量缩放。另列实际非零率、非零条件均值和方向。空组合留零。锚低于稳定档则列该剂量未证，不用更高档 M 要求低锚。独立复算逐键逐门相等，旧百万分之一毫米仅为连续量容差提议。D 在 T1 后才可得，L*/D 大于一按原裁定注明分辨不足。[C44][C45][C46][C50]

建议打断按同剂量同背景配对增量另报残余，保留三锚各 19 次和独立验收。未实际改变或打断后仍恢复不能认证。归零的数值界仍待解决，不能拿零档水平或 M 自动替代。若用 9 次替代 57 次，省 48 个组时，只回答固定三抽，不能估同等尾部。完整和缩短预算分别最多 107t 与 59t，t 是三颗、两视图、嵌套、联合及独立复算的一组。原先同意的计时范围不扩、不重签，本轮未启动。三颗旧输入扫描合 86.108 CPU 秒，不能推出 t。[C44][C45][C46][C29][C30][C31][C48][C49][C01]

唯一下一步为原执行线静态闭合读取器覆盖件与独立复算输入、K6 的打断归零定义和十项故障证据计划，预计 1–2 人日。保留原账，无 GPU 开工日。等最终来源可绑定再分模型办理，暂不送签 K6、T1、T3、T4。[C01][C51][C50][C42][C49]

## 来源与摘要

行号从 1 起，T5 是本机项目根。

G00 [C01] · H91 [C02] · H92 [C03] · N29 [C04] · N03 [C05] · N02 [C06] · N05 [C07] · N25 [C08] · L05 [C09] · W01 [C10] · W02 [C11] · W03 [C12] · N08 [C13] · N18 [C14] · N19 [C15] · N20 [C16] · N21 [C17] · N22 [C18] · N31 [C19] · G08 [C20] · N12 [C21] · N16 [C22] · N17 [C23] · W04 [C24] · D32 [C25] · N33 [C26] · N10 [C27] · W15 [C28] · W16 [C29] · W17 [C30] · W18 [C31] · W22 [C32] · J02 [C33] · J03 [C34] · J04 [C35] · W20 [C36] · W21 [C37] · W05 [C38] · W06 [C39] · W07 [C40] · W23 [C41] · W24 [C42] · N09 [C43] · V09 [C44] · V01 [C45] · H24 [C46] · H14 [C47] · W08 [C48] · W09 [C49] · W19 [C50] · H02 [C51]

```claims
C01 | sha | T5\cl1302_keyan10_preparation\OWNER_CL1302.txt | cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e
C02 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C03 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9395_10.4.42.243\stdout.txt | 4f649d7094602d0755ae25539a0f22140b450e8868d97674cca0f73b747a6eb2
C05 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C08 | sha | T5\cl1278_cross_environment_review\OWNER_ENV_SIGNOFF.txt | 4577a89493f14b42d9b48e5ad5a5448516fef22a195cf4181b8b0f0972a41f95
C09 | sha | T5\cl1301_keyan10_mainlines\ndp\REVIEW_CL1301_NDP.md | 6592ba955cf93d8ada6ccae9a4535b6bee61ff849e952cd0a17b6f8e0d9a4f40
C10 | sha | T5\cl1302_keyan10_preparation\womd\history.py | 293d86542e9c0624a08b6c625faf58fd56026a23b709a43dfc670d96fe061693
C11 | sha | T5\cl1302_keyan10_preparation\womd\SEARCH.tsv | 2052796f425d6ea65299002aa4b67167cd3fb92fa874c300b84e3fdd053107c6
C12 | sha | T5\cl1302_keyan10_preparation\womd\ENDS.tsv | 31630ed96ef28d2a55cb3c216320620f6b25692adfa6a276a1bc3d85e9df72af
C13 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1118_inputs\FACTS.tsv | 88cd925ccdd2c589bc7f17886fb1e9f2d3c141fcd29f6f3d66820cc6f5d7b579
C14 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP06_243_FORMAL_BATCH1_PENDING_APPROVAL.sh | 4465f64c18891af30252b77b8979ec91b2fd62c281a9b328f7e6c1b8e49d78a8
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP07_243_FORMAL_NVME_PENDING_APPROVAL.sh | 3e33a2a7a8524823e9d9e0736fb418a1494aec14c996f9246839f14e6eec36a9
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\RUN_NDP08_243_FORMAL_CL1017.sh | 1629b1b06f08ae1b25ae5a8d14016e483842d6c0ca9aa76730dc25f1124f9b3f
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9412_10.4.42.243\stdout.txt | 599e592f48bc5a7de03fef3459de77a705ec3b49f29184e9da9068ffcfc34817
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9414_10.4.42.243\stdout.txt | ac92280c094ea89d60a249d32610c401a38ea5c72dfdb206c9da9b36c797e9d7
C19 | sha | T5\cl1298_ndp_v_scope\ENV_CL1298_NDP.tsv | 9bcbbdef2921576cc9276b5295a35b6f1da3e38cd84e634b420151be37438b06
C20 | sha | T5\cl1301_keyan10_mainlines\dense\PRODUCERS.tsv | 4a2277547caf9cc763f13e6933b2258bb3d3703007b9cdcb5aa399f01af594ae
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\outputs\R3_COUNTS_20261211.txt | c8d02eb76e6d9954c567d3f58ced565428a797449ee9d44de61dba4ea69129ed
C22 | sha | T5\cl1290_ndpnet_rebuild_estimate\hours90_r2.py | 7601d39bad653f708b546f70bfc399791c5b67d2f18384e489b455d57b2f085c
C23 | sha | T5\cl1290_ndpnet_rebuild_estimate\ESTIMATE_CL1290.tsv | 6d519fcf55797962af2701484449eb5595ade4dc7ea4eb59584b7a4238da00ce
C24 | sha | T5\cl1302_keyan10_preparation\womd\NEED.tsv | be74bed1537652ca2863ee08ab63bde9286ea778d4113520705a1b5ae28821d7
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_FINAL_20261214.md | aa03e25d9a3b8f090ea8ad05862e4cac6bf74053d33194aa7abdabc561f379cf
C26 | sha | T5\cl1298_ndp_v_scope\COST_CL1298_NDP.tsv | c1bb42527bec4b2873760e179987d65a534c0da936e76741ba3e4f6bca13f5a8
C27 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\REPORT_CL1268_NDPNET.md | e8a58453e3b048076cd0838de14ad7e5f5adb55c5ee3816e344feb6477ec7eef
C28 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_E9_REVIEW.json | fa9f3a3f27c6dfcd21fd6685244194d33a557f41bd7c95e9be6835c0b0a260a3
C29 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261006_SEED_EXCERPT.txt | 794636d7d91603cbfc31681716fa809e6b89748036bcc7b8e3a259918f21a81b
C30 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261007_SEED_EXCERPT.txt | 23ef78ed53eeaa32abd238c4896796119f4e843c5b495d4990815041760842f0
C31 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\cl1268_fix\NDPNet_20261008_SEED_EXCERPT.txt | b7c1654ba76158403e0725b75deaf942eeaf62cd9249e3258803a3bfa4c15c09
C32 | sha | T5\cl1302_keyan10_preparation\womd\BINDINGS.tsv | d1b3a5441378bfd159d3101bb9775b651977bf9b7dae707a631ece385bf99b94
C33 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\main_candidate_r2.py | d2c54015b28dd03f6670c0a2b09a3f5e4252e1d58626c69e2314b170be37a613
C34 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb78860a501bcd
C35 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\r9_input.py | f1f19dbf0a33db89cd7f1d5eeb80161b122938149b7c5f2b7e4d281552782bb1
C36 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\ledger.py | 5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4
C37 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\primitives.py | dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb
C38 | sha | T5\cl1302_keyan10_preparation\womd\reader.py | 244bb66e0534db6a484efabd278e58873ba04d0bc5b3c4167beba3fa1215440b
C39 | sha | T5\cl1302_keyan10_preparation\womd\reader.diff | 494e758e00cd327260370ca7917c70e4822a98e6bd509c26e3cbdf62e9941917
C40 | sha | T5\cl1302_keyan10_preparation\womd\reader\main_candidate_r2.py | b5ca7ebd4972b6d44b1a669dc60f336e1932dc2deda3dab38fb83149ba35a51d
C41 | sha | T5\cl1302_keyan10_preparation\womd\reader\r9_input.py | 421a4f0aa5c289ec986d30042499175318fc477be4772bec3e84834495271fdb
C42 | sha | T5\cl1302_keyan10_preparation\womd\reader\FLOW.tsv | 6e34d2a578829d8f816d47d0b9572ddda892a70e754b4605a539fa231c254d93
C43 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1257_main\REPORT_CL1257_r3.md | bfb4844247cb9bd211b911ca4d50582870ab3cee55acda50fb725f4b1f76f078
C44 | sha | T5\cl1273_wayformer_full_standin\OWNER_CL1273.txt | 8d2d4ba958a0d17c3561a3d9f2799d8c93d1585743abfea4dcef2c7d299c9dca
C45 | sha | T5\cl1276_k6_physical\SIGN_CL1261_K6_METHODS_SEPARATE_r3.md | 272e1dba3612c8a68a625a6c0f1a6516fd1f450ffae280c082a4815ff0d41081
C46 | sha | T5\cl1276_k6_physical\REVIEW_CL1276_AFTER_OPINION.md | 71028ae31ecfd5dbe7cfd7077ecb0d3f50c78f60c88e8b451a8d9202d8bd2944
C47 | sha | T5\cl1270_coordination_record\RECORD_CL1270_LEDGER_AND_DELIVERY_r2.md | e92a0e2ee9f2eba4c2b083f05161be8fe96573b03aa83ee5e5081a473e19fad2
C48 | sha | T5\cl1302_keyan10_preparation\womd\reader\k6_audit.py | 09c4c23091534ca4bc96b17cf50775e5673595bf022d01f48934c71cd54f5adf
C49 | sha | T5\cl1302_keyan10_preparation\womd\K6.tsv | 99104b2d497bea80f8f920184b4f8614726959ab38ecc3feb36014062989aa3c
C50 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\CONTROL_E9_r2.md | 0869806a0110d307b8070cb5f804c6c9e93e21ee5e247055bb6490f12261c3cf
C51 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
```
