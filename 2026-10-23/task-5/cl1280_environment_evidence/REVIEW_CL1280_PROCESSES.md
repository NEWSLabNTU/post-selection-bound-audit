# CL1280 | 原运行版本与签字缺口 [N01]
Tier 1 - An unsupported assertion invalidates the decision. Retain evidence and withhold further action on failure.
Action: none

科研（9） · 2026-12-15 16:34 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 1　审查边界
本次交给审查方核证，维持未送签。每项读数先沿用 CL1278 的来源、两臂、批放置及缺项，再用本页逐项更新。PROCESS 表按种子和角色区分原运行头、模型身份、诊断重放、程序规定与未知。PROCESS、R_V、FLOORS 三张表中 C 编号均对应本页末尾的文件。METRICS 表内旧编号另见 SOURCES 表。版本缺项不能用同主机其他进程回填 [C01][C48][C49][C50][C51][C73][C74][C75]。

## 2　AutoBot
- WOMD 单对象。241 原记录 #9416 第 2、6、10 行的 F 头及完结信息和第 3、7、11 行的控制台检查给出 highest、128、无接续，三颗运行头和所核控制台未提供可归于原进程的 Torch 版号。F 卡位依次为 0、0、1。另有 R 和 V 进程自己的实际加载记录，均为 Torch 2.11.0+cu128、CUDA 12.8、cuDNN 91900。三颗的 F 仍缺独立版本证据 [C02][C03][C04][C06][C07][C08][C09][C11][C12][C13][C14][C15][C16][C74]。
- 241 两张物理卡型号均为 NVIDIA GeForce RTX 5090，见 #0161 第 1–2 行。R 卡位依次 1、0、0，六模态最大单坐标差依次 0.293970、0.114441、0.129700 mm，首选变化均为零。三颗都越过 0.1 mm 调查线，均在 1 mm 内。07 同卡也有差异 [C05][C11][C12][C13][C57][C60][C75]。
- 不建议另加同卡前向。V 按原分批重放，逐颗 5,858 窗、2,427,836 个动作全部相等。三份 R 的 investigation 段第 235–295 行每颗 3 个调查窗，E1 复原正式批逐位相等，E2 重复确定。原分批跨卡已可复现，另换同卡重跑不能恢复过去 F 的导入记录。此证据不保证任意批形状都相等。与 S0 的 R 检查和同一 F 账上选两臂须分开审查，依据附录 01 第 19–20 行与附录 04 第 211、527–528 行 [C11][C12][C13][C14][C15][C16][C50][C57][C60][C75]。
- WOMD 多对象。PROCESS.txt 第 1 行记录父进程 3423215 及 unitraj_cu128 的 python3.10，EVENTS 第 8、9、31 行连接子进程 3425823 的启动、就绪和退出 0。wmo_child.py 第 97–110、158 行与 wmo_pool.py 第 68–73 行区分子进程发送的信息和持久化字段。三份 FREE 第 8–31 行有三个不同复放 PID 及实际版本，不能归给 3425823。故保留正式子进程版本缺口 [C26][C27][C28][C29][C30][C31][C32][C74][C84][C85][C88]。
- nuPlan 开发。#0119 第 56、148、229 行是三份带 dev 身份的运行记录，Torch 2.11.0+cu128、CUDA 12.8、highest、128。模型身份另核对 w1 第 125–136、143–154、161–172 行。开发与留出分开，当前公开执行证据不足以将该版本写入留出历史进程 [C19][C61][C62][C67][C74]。

## 3　Wayformer
- WOMD。#9416 第 4–5、8–9、12–13 行给出 241 三颗 reference 与 full actions 双方的模型头，均为 RTX 5090、Torch 2.11.0+cu128、float32、highest。reference 另记录 Python 3.10.22 和 NumPy 2.2.6。F 只列原头实有字段。adapter.py 第 71–72 行和 action_ledger.py 第 89–92 行连接模型与来源，noise_wf.py 第 190–194 行实际载入后比模型身份，第 219 行逐字段核 V。没有逐片独立启动头的部分只认到段级，06、07 成功记录不外推至 08 的后续段 [C03][C20][C21][C22][C23][C24][C64][C74]。
- nuPlan。06 原头第 1 行和 07、08 保留的模型字段第 441–461、418–435 行确认开发前向在 142，Torch 2.11.0+cu128，float32、highest、128。留出拟仍在 142，开发用 GPU0 MIG，留出用 GPU1 整卡。驱动及硬件隔离方式不能认定相同。241 只承担开发盲拟合。启动令 r2 第 51–57 行列版本与差异、逐颗单进程动作账、动作跨行跨批的限制和换机时须先做的无标签对照。该段是计划，实际绑定未完成。未启动、未派发任何正式令 [C33][C34][C35][C36][C37][C38][C39][C40][C41][C42][C43][C44][C45][C46][C47][C74]。

## 4　其余模型与补救顺序
- MTR 第 261、263、266–267 行限定 F 为主、C 为登记敏感性读数。保存的逐动作距离按各侧首选取前 30 帧欧氏距离的帧均值。本次只聚合既有距离，按来源分别保留 06 和 08 的同机与跨机部分，07 全部同机。06、07、08 六路集合变化依次为 4,445、6,408、7,070。首选和有序六路另计。报告 CL1275 第 1 节另列 68 窗结论。任何 T1 之前仍需裁定精度与证书范围 [C01][C55][C56][C65][C66][C70][C71][C72][C76][C77][C78][C79][C80][C81][C82][C83]。
- NDPNet 243 证据优先支持 CUDA 版 2.8.0+cu128。另一候选无 CUDA 入口。原日志未记实际版本，默认复放仅为小样本旁证，不能由差异小反推版本。118 混机目录继续不用。DenseTNT 两个站点的软件、硬件同时不同，不能据此归因于单一软件包。建议先审 118 统一预测来源的历史身份与帧保存例外，现行口径保持不动 [C01][C50][C54][C86][C87][C89][C90]。
- 待补版本限查与原 PID、任务和时间可连接的环境快照、导入记录或不可变镜像。缺证处保持未知。不同环境的成对读数先列同源补救与成本，环境清单交付和审查方读完是申请读取的前提。本轮没有用当前版本冒充历史证明 [C01][C48][C50][C71][C87][C90]。

```claims
C01 | sha | T5\cl1278_cross_environment_review\OWNER_CL1278_REVIEW.txt | 5fa96751b8e1fe8e11470b76f252dc986aad0304927d351e35d06057f8fd4648
C02 | sha | T5\cl1280_environment_evidence\headers241.sh | 9378e20c127af079097956554853b550cf4679fc9fdb570453523d4802e056e4
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9416_10.4.42.241\stdout.txt | 7e50556b196548509231d077732982633f3ccd9e0cacf311ac1e8ca17e2d9d8c
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9416_10.4.42.241\meta.json | 1cb7598f29987305fe9733d9f132a029de6ae65c17b453f3b32f82932f17b1c0
C05 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0161_10.4.42.241\stdout.txt | 580e4d087e6e3ae53ac4e1ee9ccba9a5db01324627d1b38b72d19025366b2026
C06 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_PHASE_B.md | 2f6c753a09625a085ff405bc6173f2cc6ed1142136ac9703791b1bf4d9d1f958
C07 | sha | T5\cl250_womd_eval_ledger_forward\REPORT_CL250_SEED3.md | b7226958c4ff6e08f40595b324c80a7ca354df6075c5206e5215149417a40ec8
C08 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_r3.py | c293f2506615cf7721044a24b84f471290d1d5744ebaa98bbfb07644444e0d21
C09 | sha | T5\cl250_womd_eval_ledger_forward\forward_cl250_s3.py | 1ba435b13441ab0a93792f1731942d6863289211609dcecbd564e5f48dc53b07
C10 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
C11 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_R_20261006.json | ef62b5069c2cea759eb5796aa505025d748a67bb627206bbf1a674742fd774e1
C12 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_R_20261007.json | 9128af7907a66a906b1242f37a5c7d9308d2047cfd9b44043ecdbe090d0fb8be
C13 | sha | T5\cl308_womd_noise_controls_presealing\wave2\records\review_r_20261008\GATE_R_20261008.json | cef43b2885fafcfc15f5f7a28316934663c1617a6b8cbc16d25cd0fd073a85dc
C14 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_V_20261006.json | e7e710f0d9b55e9ae8e29eb0fc34165cf599f92c61d5874296ca06d478fe3b11
C15 | sha | T5\cl308_womd_noise_controls_presealing\wave1\fetched\final\gates\GATE_V_20261007.json | 118c61a3bf8a47e0acc25062c6a435e376a95fb15807885ac5ae506975b0f537
C16 | sha | T5\cl308_womd_noise_controls_presealing\wave2\records\review_w2a_close\GATE_V_20261008.json | 5a34bbfd52b3366824dfc6127d79e306dea1482dd139fa92ed88f688ea7321c7
C17 | sha | T5\cl990_keyan3_gate_cl989_womd_readings\GATE_CL990_CL989_WOMD_READINGS.md | 6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51
C18 | sha | T5\cl1183_gate_multiobj_womd_reading_and_heldout_prep\GATE_CL1183_MULTIOBJ_WOMD_RESULT.md | e6ddc557824272f98ebb88274ff140d60c9abb87e3a4f19a46cbbfc022ce1409
C19 | sha | T5\cl999_heldout_protected_build_prep\EVIDENCE_CL999_APPLY_FORMAL_20261208.md | 28502ea5865249ce15158b143cbdfbe4263042baa1679852b62c7f3623c35a0b
C20 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\action_ledger.py | d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\START_CHAIN_RECORDER_241.txt | edd9342d11dbbcc335491b520d87e647d46713632e531e13faae54ed57fe87e8
C23 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\READ_FINAL_S07_241.txt | db480c5d3c6338a0e32078b985b2fab1f92b46d4e641ad9e6ecc6145916ac967
C24 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\transition03.txt | 558234d6372c6387053a2464db5b2b5acd964b1caceaacef4ca739537d82a91f
C25 | sha | T5\cl1241_cross_family_batch_noise\REPORT_CL1241_CROSS_FAMILY_BATCH_NOISE_r2.md | e295ffb5c815e32ff7f5fdc03ef7efdaac3abb868cb6425ed38f9780245f6c20
C26 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\free_v4\FREE_20261006.json | b15826f692cb6cb25676d5b52c590c8ef31915951dd2627c556622ceb55cd405
C27 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\free_v4\FREE_20261007.json | 8bb17b675bed97b474cfd59ca8e49d4e6539da2d93cc2bbb553aff08f34d1492
C28 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\free_v4\FREE_20261008.json | be6c252bf95c173c64275d2113af8b826417dba6577177abb521b60646a05d18
C29 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\BATCH_EFFECT_v4.json | 5415dce9ef01a5f5b5de54bc332339901b54f7cfe751e29043a516940b348a13
C30 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\results\v4\cfg_v4\config_real.json | 071916e9845e64e12cfd5260c0aa7dbb59327be76984c60e44f762fc74873d77
C31 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_child.py | b73498031ef8cee36685913579970fdfc694609c238932162750b5a68fddfeac
C32 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md | c7c0f16068935f793c3b483120fd2e7bf03a7038e442dbb1b265e8d4d1909fbc
C33 | sha | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | 147e91e16a8f9c088a6388e3d7c236513ba743dfbffdc497620aa2707d294d7b
C34 | sha | T5\cl788_wayformer_ledger_stage_b\records\S07_PACKING_INVESTIGATION_20261206_01_EXTRACT.json | bfe2cbb07b8408f98aa153b1232a483d13dcfcc2b87192c01044b7b165b72489
C35 | sha | T5\cl788_wayformer_ledger_stage_b\records\S08_PACKING_INVESTIGATION_20261206_01.json | dfdcc55274978afede858b1a4bbf8d627c05246726ad825db6bf726f141d36cb
C36 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C37 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\REPORT_CL1206C_142.md | efd45f939fda0b44edea719443f7e6a4ba08b071ea4aac946980095d29dc30e1
C38 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\phase.py | 43a2ee41efa82fc7412bb6078a106d0e5505ee0a45cf74ee84bda898bb5a3b78
C39 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\forward142.py | 88386abe3ecb5e14056118c5deb6a1fcd444e88dda23440ba01f6e2193980c7b
C40 | sha | T5\cl788_wayformer_ledger_stage_b\code\model.py | 1cb19a6ab1dd9751afba41fe1bb0b462a1ffe84c9dfca4458b0a1e2967dc2ab7
C41 | sha | T5\cl788_wayformer_ledger_stage_b\code\production_ledger_r6.py | dcfb0157d67b7987fcac7b2269bc6ea279c29220bff9163b76a737eb34e627d9
C42 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\adapter.py | 21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a
C43 | sha | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C44 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2867_10.2.15.142\stdout.txt | 6fcad21c2cf7f8d5f570680bb4edaf5fa2df11242e7d737990e12316ea7c06a2
C45 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\host142r2\models.template.json | 2fac349b4c94859421ce6b0dcf9e85bd8c8faa6402cb68260b3144e246ea5227
C46 | sha | T5\cl1273_wayformer_full_standin\DRAFT_CL1271_THREE_B_LAUNCH_ORDERS_r2_cited.md | 2857560f2037e832ff020848787c2377f4ca52e36ee64df05af3900b003a1297
C47 | sha | T5\cl1273_wayformer_full_standin\REVIEW_CL1273_241_r4.md | 3301fdf6d26dc11b413880f429eb59aa1f4139d3d65bed7d51c7b0f1f637b66d
C48 | sha | T5\cl1278_cross_environment_review\GATE_CL1278_ENVIRONMENT.md | 922df640e674c1495c1906afcea2d6a386b5b3ea741b9618229b1ebb4aadaac0
C49 | sha | T5\cl1278_cross_environment_review\SOURCES_CL1278_ENV_r2.tsv | bec11e4a4a7baa20ad821441b5bd78d6749eba18058a2826077f76643044482c
C50 | sha | T5\cl1278_cross_environment_review\ENV_CL1278_r2.tsv | 867c95cadd2bc6a0aa2bcd18828f80c8f69425bba8e5daa9161cfe2eb87b00d2
C51 | sha | T5\cl1278_cross_environment_review\METRICS_CL1278_r2.tsv | 64e2012441e28d595bb3f5e4dc4fec426c3e550e3cb76fd1d94136ef865b7c44
C52 | sha | T5\cl1278_cross_environment_review\INTERVALS_CL1278.tsv | 5c138a6d9ed67959f271bb093525f0070df0bb64a150c03eef52436f8c71352d
C53 | sha | T5\cl1278_cross_environment_review\REPORT_CL1278_INTERVALS.md | 2d345257db10dd4115ecf14a217ca12d465bbb884742181444ded8c680c11929
C54 | sha | T5\cl1279_ndpnet_version\S0_CL1279.tsv | 75126f8ef6546bf53ac9fc90f877455cf7727ee4a942d166c999095c31a3c0ef
C55 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C56 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C57 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md | e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd
C59 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | b3245ac116aa577e84d02ea3be3a739bf2fee94089d1276a76eea047086c5d79
C60 | sha | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | ddf33b5f0bb532f758c2a2209763fdbeab1b2924c50231371da7398bab274a89
C61 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\w1_241_walk_console.txt | 30aa7d856995bb2028df2b12b5988790f3af149d673b7acb8ad6518ff083bc98
C62 | sha | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\records\w2_241_walk_console.txt | 8935ba554eac7ab3c93b46bcc1ebeafe2eeee9337b6609f01f453f3d179e6524
C63 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\wfledger\ledger.py | 8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a
C64 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7g\noise_wf.py | 65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01
C65 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C66 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C67 | sha | T5\cl250_womd_eval_ledger_forward\phase_b\ssh_log\0119_10.4.42.241\stdout.txt | da739b58a3cea960f98b37024c39d2ce8bffd41fb6d4790087b8592adca9ce9e
C68 | sha | T5\cl250_womd_eval_ledger_forward\run_b_cl250_r3.py | c7fc06d84df95f54f41a1e421b42f17221a2373da39f04d5ff74ba108ed410c9
C69 | sha | T5\cl250_womd_eval_ledger_forward\run_b_cl250_s3.py | 5832d0ae7090b09d82c0439899066b6e3f00ce8077592edaea199ab3e9ad3053
C70 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\executor_prep\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md | 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d
C71 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1275_existing\REPORT_CL1275.md | b415557d76b2aa608cb150624724a53c9fe7022b7003b774af0540d1cce52267
C72 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_ALL.tsv | 9af205d74c308344a8eae805c8fdf3b068aaf63900176596ded6521e75c6da45
C73 | sha | T5\cl1280_environment_evidence\headers80.py | 5e1094906c3555ae36b3065c62ec6734d21c14c4238dcbb1405937ae78491b03
C74 | sha | T5\cl1280_environment_evidence\PROCESS_CL1280.tsv | 08953f1b63557436d360d29f46b5ac6a91a17b732473ec1d26c3dffcf36d9932
C75 | sha | T5\cl1280_environment_evidence\R_V_CL1280.tsv | 139b2da1b3da5a3afd49a1e34d14614422c036d34f68354827cdf8004863fdc0
C76 | sha | T5\cl1280_environment_evidence\means80.py | 962074506d4e0006a957ff9c52437276741523a392e2c15c726aea5d082990ea
C77 | sha | T5\cl1280_environment_evidence\means80_241.out | eca50f58bbfcbe6711c7f90f3a784dcc61dcb37d58eb66fc6b21143924d5a5c7
C78 | sha | T5\cl1280_environment_evidence\means80_241.json | 5d65104a7159e26b9fcd81ec8f396dbb0e34db0da9b4a651d8f23eab9e475b2e
C79 | sha | T5\cl1280_environment_evidence\means80_139.out | 6a310bd5cd9b389140b5380ca087fb9f21fa1f8aab706b7f222b43e79eaec35a
C80 | sha | T5\cl1280_environment_evidence\means80_139.json | f45295522f0dc29fe0b3135700e164157323a0fb6318284e72dc85ffe065e218
C81 | sha | T5\cl1280_environment_evidence\PLAN_CL1280_MTR_MEANS_r2.md | e8e65ed6d5a5e00369323382bfb532b18c981e92b2775af5665ecf8f74da9fb8
C82 | sha | T5\cl1280_environment_evidence\CLAIMS_PLAN_CL1280_MTR_MEANS_r2.txt | fc4c0f525f5fa2c1153c912ddb313c5e39f20d74b60353131f9ef90c94da02ff
C83 | sha | T5\cl1244_mtr_womd_formal_single_compare\pair44.py | 01edd0b72001fb1c3e051dddc1bc67c09bf38e1b9645a93d388df69ec888e7a3
C84 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\code\wmo_pool.py | 7acb4cfe50d032408b405ad1c38e084d762121eea484f5c083563022ebbd3461
C85 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\ev\PROCESS.txt | 5b7c57752c81f01a820442cfa83b3fa566e4442cca8aa08fcb26a6c5e6552460
C86 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\parallel06\REPORT_CL1265_START_243_r2.md | d01af6200cfccbe75306aa4f8f7a3a1fb357fd42cef2b66c1e514c871ba3df16
C87 | sha | T5\cl1280_environment_evidence\DRAFT_CL1280_DENSE_SINGLE_SOURCE.md | e8f25cca140755471e40cfad37deca394a517eb94b5e30b2fb9814d81654dba5
C88 | sha | T5\cl1005_multi_object_autobot_dev\womd_port\cl1135_prelaunch\launch\fetched\run\EVENTS.jsonl | 5a1eb315ea5bb85d8bd017a82ae12738d261f05fa36225538fc99ae3c96acde2
C89 | sha | T5\cl1272_118_status_and_k6\REPORT_CL1272_118_N2_AND_K6.md | 685d5e68eb3642e9fff183c787a6053c7448c9a4642895ec61069271591abca8
C90 | sha | T5\cl1279_ndpnet_version\REPORT_CL1279_NDPNET_VERSION.md | d7bf1884e0455774582138915d1bcb10577cfbd86f9758005ddb1f8d216682b1
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
