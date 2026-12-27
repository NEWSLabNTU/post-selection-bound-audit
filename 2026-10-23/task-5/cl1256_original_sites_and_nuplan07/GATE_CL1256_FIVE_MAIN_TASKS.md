# CL1256 | 论文五块主线与 133、139 原机交付 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 12:27 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**排程决定。** 先补论文缺的读数。已查科研（8）12 月 13 日 21:16 的原回复、CL1113 的负责人原话和假设与推理台账 21:15、22:04 两条。五块按 CL1113，取代 CL1082 第 3、5 节。主张前半靠事后空间及供体对照，后半靠决策时一次修正和换对象的增量。每项按本线登记读数、分母和主次关系办理。噪声不挡首次主读。此前先盯卡的利用率，漏了读取线已停在收件这一步，本次纠正 [C01][C02][C03][C04][C05][C06][C07][C17][C18][C19][C20][N01]。

## 主线推进

| 论文还缺什么 | 已核和本次安排 | 133、139 可做的部分 |
|---|---|---|
| AutoBot 留出多对象主比较 | 开发、WOMD 先后条件已满足。CL1260 让 CL253 接好主入口与计次，保留原 k=2、3、5 和主带。分组是探索，披露方式未定，先保主结果。正式访问须另签 [C15][C16][C21][C22][C23][N01] | 原入口在 241，不能移到另两台另读一遍 [C03][C23][N01] |
| Wayformer nuPlan 留出 | CL1258 已在 241 完成 49 件放置。先补 B 的签发、运行依赖与终审，再按签序走开发盲终拟合和 7b，留出前向仍在 142。Wayformer WOMD 保持原 241 链 [C11][C12][C21][C24][C26][C27][C28][C29][C89][C90] | 241 的 B 用 CPU。两台没有满足留出分担的证据或授权。243 的差异不能外推为这两台已实测失败 [C27][C28][C29][N01] |
| MTR WOMD | CL1259 补齐 O、O_CERT 原回执和同机证据，先区分缺证与缺算。正式与证书的摆放差异仍需科学裁定。原单行优先附录未生效，主比较暂不进论文或台账结论，08 的 1,358 窗仍不并入 [C06][C13][C14][C24][C35][C42][C43][C44] | 若原顺序对照确有缺段，优先按已核的原主机、原分段核准补齐。07、08 正式批源为 139，06、08 的部分证书出自 133。缺回执不判定缺算，不重复前向 [C13][C14][C42][C43][N01] |
| DenseTNT WOMD | 用 133 三颗正式预测在 241 已验收的前三十帧派生件。CL1257 沿用 A-1 到 A-5，接实际入口和原定正对照准备。118 的参照争议属于噪声。无需等 BASELINE 或再算主账本 [C05][C07][C17][C18][C20][C46][C59][C60] | 133 本轮原机复现已结束。139 没有另做主账本的需求 [C18][C46][C47][N01] |
| NDPNet WOMD | 243 的派生件已到 241。CL1257 和补件让原读取线对三颗完成缺少的到站核对及共用入口接线，两个索引按原摘要先核。首次主读不等噪声。保留 243 原账本，既批 N2 仅 06，08 正幅暂缓 [C07][C08][C09][C10][C17][C19][C20][C24][C25] | 两台对 243 均已有非零差，同机重复也有差。不能把首选不变当成坐标相同。无需再以第二份预测替换已到达的原件 [C24][C25][N01] |

两模型首次读取的准备由原读取会话在电脑与 241 CPU 处理。只接无标签输入和原正对照准备。科学参数、各模型的正式放行与读取另办。不为填满空卡增加实验，不改别人的进程 [C01][C07][C08][C09][C10][C17][N01]。

## 133 和 139 的核验结论

**133 已核。** 12:07:45 快照 32,088 MiB 空闲。对照已有记录未见这批 08 动作的同机复现。从原 11,416 行清单按事先规则选 34 窗 47 个不同动作。先查坐标差最大的删除行和首选轨迹帧均差最大的替换行。26,321 项起跑身份相符，12:13:31 退出 0。删除 1、替换 18、原生 28 均与 133 原账本前 30 帧六路坐标和原分数逐位相同，首选编号相同。不能据此宣称 118 与 133 相同，也没有证明其余行 [C32][C33][C46][C47][C48][C49][C50][C51][C52][C53][C54][C55][C56][C57][C58][C68][C69]。

**139 已核。** 电脑 12:07:45 收到的快照中空闲 32,109 MiB，主机钟慢约 216 秒。现有两侧预测的同机部分完整性核对通过，坐标要求未过。单位为动作，量为前 30 帧 64 路同编号的最大绝对单坐标差。下表不能解读为获胜轨迹的平均移动或收益 [C31][C34][C35][C36][C37][C39][C42][C43][C45][C68][C70]。

| 139 同机范围 | 动作数 | 超过 1 毫米 | 最大差（米） | 首选变化 | 概率间隔不相容 |
|---|---:|---:|---:|---:|---:|
| 07 全部 5,858 窗 | 3,150,786 | 3,150,785 | 1.697901 | 1,472 | 0 [C35][C39] |
| 08 前 3,645 窗 | 2,031,875 | 2,031,874 | 2.467791 | 1,148 | 0 [C35][C39] |

四个指定实例原样重放与观察一致性共 20 项通过。交换目标与原批内另一行、保留全部同伴，四例的目标输出均不变。改为单行时，三例最早在 agent.out_mlps.0、一例在 agent.pre_mlps.0 观察到差。仅定位到观察点，未分开批长与同伴作用，未定位具体算子。未由极端例推总体。两台本轮诊断均已释放用卡 [C35][C36][C37][C38][C39][C40][C41][C46][C51][N01]。

## 07 不迁机

**已核。** CL824/829 修订第 10、17、20 行指定 142 GPU1 整卡 A100，开训后保留设备类别。配置指定 GPU、单设备、微批 64、累积 4、40 轮。迁机不在三种续跑原因内，CL1207 的一次暂停只为 Wayformer 留出前向。状态恢复核对不能证明变卡后的训练轨迹一致。双机分摊会改变每设备批次和梯度归并，不能用原入口续 [C30][C71][C72][C73][C74][C75][C76][C77][C81][N01]。

**已核与推断。** 两台为 x86_64 的 RTX 5090，142 为 aarch64。历史 06 整卡占用记录为 23,689 MiB，显存有希望，未在两台试训。07 和 08 的 20 个训练根同序，历史输入约 306.53 GB。133 的 p5plus 可用 88.38 GB，放不下整份副本。139 的 wd 可用 1.816 TB，容量足够，但两台指定目录未就绪，现有加载器还限定原根和实际解析路径。没有两台训练更快的实测依据 [C68][C69][C70][C72][C78][C79][C80][C82][C83][C84][C85][C86][N01]。

142 台北 12:13 仍在第 1 轮，已读到批号 9974。按 06 整程均速或 07 本轮均速和历史轮间间隔，单跑约 12 月 20 日 12:36 或 21 日 12:03 完成。两项是情景推算。保留 07 单跑和 08 暂缓，不为此占用五块主线的准备时间 [C30][C82][C83][C84][C85][C87][C88][N01]。

## 241 交接

已核 12:23:49 至 12:23:53 的第 9361 号记录。逐条比对 CL1251 拟用来源摘要、落点、写后和最终回读，49 项一致，重建 43 项顺序清单的摘要一致。首次传输脚本在本机被拒，未连服务器。更换传输编码后原工具核准，服务器仅执行一次放置。没有执行所放文件、预约、签发或研究输入操作 [C11][C12][C21][C27][C61][C62][C63][C64][C65][C66][C67][C89][C90]。


```claims
C01 | sha | T5\cl1257_womd_first_read_inputs\OWNER_CL1257_READER.txt | e4a51f63a6fcadf013575dc17fdcd64ca08dc4ea2cfefcdc83004c29d050334a
C02 | sha | T5\cl1113_mainline_five_blocks_backward_plan\USER_INSTRUCTION_20261213_2109_FIVE_BLOCKS_FIRST.md | 56cebd4ebe34a7b566142ae891bb0aa056ff390ca412ef64ca755497392c43fc
C03 | sha | T5\cl1113_mainline_five_blocks_backward_plan\PLAN_CL1113_FIVE_BLOCKS_BACKWARD_TABLE_CARDS_SIGNOFFS.md | 242b24b62134fdcf67c4e654ba564b753644b4fb40739b4b9b48f62774950984
C04 | sha | T5\cl1082_mainline_priority_and_card_schedule\MAINLINE_PRIORITY_AND_CARD_SCHEDULE_20261213.md | 35d7e357d0a7239689e0838ee5ecfb80b34691f780f26e99bd196fe51e07ea0e
C05 | sha | T5\cl1017_ndp08_243_and_118_reuse\USER_INSTRUCTION_20261211_1927_NOISE_PRIORITY.md | 3c191ecec23015117863cb4b0025518af932492e164668ba0cad8f3aaee7e000
C06 | sha | T5\cl1122_gate_mtr_m0_noise_ledgers_and_cl1117_correction\GATE_CL1122_MTR_M0_NOISE_LEDGERS_AND_CL1117_CORRECTION.md | b1fe68337446d301a5e1752b9710678447f0a445d0c746e600daff8b764edb1b
C07 | sha | T5\cl1257_womd_first_read_inputs\DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.md | bdf1120f0a1ae37e36361fc1df1c5c77eeb59080d11b597201e9bbedf2a0050e
C08 | sha | T5\cl1257_womd_first_read_inputs\CLAIMS_DISPATCH_CL1257_DENSE_NDPNET_FIRST_READ_PREP_r2.txt | 0c1b2c3c44700f188bf24f8a45f8706cd78cccd900f9c297b702faec65c36bcd
C09 | sha | T5\cl1257_womd_first_read_inputs\SUPPLEMENT_CL1257A_TWO_INDICES_r2.md | 33d60b69cb0a7d9dea076d1156d35b37b87752ed8bcfcc4976bd7931db2bdfea
C10 | sha | T5\cl1257_womd_first_read_inputs\CLAIMS_SUPPLEMENT_CL1257A_TWO_INDICES_r2.txt | c9c9ce6817ea1ec0bb939a0d07de901933be58a9c549df2a109826074816f49d
C11 | sha | T5\cl1258_wf_b_241_place49\DISPATCH_CL1258_WF_B_241_PLACE49_r2.md | f52cfae49f605485b2ce964873363716e577fc75905efa51120e54ca090144d4
C12 | sha | T5\cl1258_wf_b_241_place49\CLAIMS_DISPATCH_CL1258_WF_B_241_PLACE49_r2.txt | f3bafdf0b4cc5f8feed7a0aea0cdc74b90123755835e1546841aab6ee0dd88ca
C13 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\DISPATCH_CL1259_MTR_ORDER_RECEIPTS_r2.md | 0cabf6a2c67228220296272e9872814bdf8dfacc20d69f396a31805d711213f2
C14 | sha | T5\cl1259_mtr_womd_first_read_order_handoff\CLAIMS_DISPATCH_CL1259_MTR_ORDER_RECEIPTS_r2.txt | b39447a1cbf1c5650c71eec804c9b00626d0433175b21e22e8ba121b196fad77
C15 | sha | T5\cl1260_autobot_multi_primary_entry\DISPATCH_CL1260_AUTOBOT_MAIN_ENTRY.md | 74bf8932027250f82b429883412fc1fa0278d439a05d1cb22f5315d0e0d8adb0
C16 | sha | T5\cl1260_autobot_multi_primary_entry\CLAIMS_DISPATCH_CL1260_AUTOBOT_MAIN_ENTRY.txt | c1cabe86272ad6d0eb21cda3e78d41d08bc52d4100ea138870dd785455e09dd3
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3_frozen\R1_READER_SPEC_R3_FROZEN.md | 90ad43223f3cf6929a3a87b98578a967018438bb89a9c2fcecddb95f0001b166
C18 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1157_arrival\REPORT_CL1157_r2.md | 6695066d91b873a535f7210133ee09c7b0877014ffa626a10e61ba041337902d
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C20 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C21 | sha | T5\cl1252_autobot_heldout_q6_preparation\GATE_CL1251_1252_BINDINGS_AND_COUNTS.md | 3dfc46b2d2ca6fdcc6226fa80ba52def091e1a3195377e5a437f73642efa9ad3
C22 | sha | T5\cl1253_autobot_disclosure_second_opinion\REVIEW_CL1253_DISCLOSURE.md | fc30c4056d9fdfd3a900b2e052885d7a968928dfc25367f1481baee9ca1836ec
C23 | sha | T5\cl1220_multiobj_readiness_and_deployment\GATE_CL1220_READINESS.md | 6bf175153d7e7f836b141e018b8182b31928ad4964c9466538d0609701835a21
C24 | sha | T5\cl1248_cross_host_numerical_status\GATE_CL1248A_139_AND_QUEUES.md | 88d06df6bdb447eb1b4c2f93abbcb28b5d4fb71c83bc5ca33faf507f5ad10d63
C25 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C26 | sha | T5\cl1247_wayformer08_p7_gate\GATE_CL1247_WF08_241_DEPLOYMENT.md | 339fd06cae2808b5df70db39b30a1c34187efea5c1cd75583e57b4b1b9a023ed
C27 | sha | T5\cl1226_wf_unknown_exit_and_B\SIGN_CL1226_B_241_FIRST.md | 56c6692315eb04ae45bcf5e2d9b66b5df2b3d02b8b8c31b2c997c226d105e237
C28 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C30 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_PAUSE08.txt | 5b2c6b4221028981badf66006c953153514036bea029d572ccad2e9a6b389b8d
C31 | sha | T5\cl1254_139_mainline_candidates\DISPATCH_CL1254A_MTR139_r2.md | de1a26eb7e89392894066751992f2487eca9732804880d5dff1294f9ef91ed43
C32 | sha | T5\cl1255_dense08_133_reproduction\SUPPLEMENT_CL1255A_OWNER_r2.md | e086cdad8b0933d5dc3c43ac38d1b9e51bdd746d6737768439fd5ece9f08484a
C33 | sha | T5\cl1255_dense08_133_reproduction\OWNER_CL1255.txt | 555f903721807f468ff2194b8a9dcfcbe8d4fa0627ab9b600f2c0034389164e6
C34 | sha | T5\cl1254_139_mainline_candidates\OWNER_CL1254.txt | 4ca6506e22ee7c6cc997dcaef163799ce1f4e354e74fa6678daef06295ef6697
C35 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPORT_CL1254A.md | e05d8a493eddaadec129ffd3bbe8f147c9e2f2fd6f59d54637059b89acac6edc
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\CLAIMS_REPORT_CL1254A.txt | b0f8f5facbdcff6777d19734c6c23182574487f01fd402074fd7649d5b2c42fa
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\MANIFEST.sha256 | 46b08be771f3c38b0486959f27122d7e715ea5812ff23d5152a40c045f563d19
C38 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\replay.py | aa79fadef1931b96a447c5d0f9557ed90893a0d1c1c15999c2dbe68ad0b15e06
C39 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\TABLE_CL1254A.tsv | b6ad123284a9560a1fa705f61365a0adc0aa889dd9c5f53f343abddb225fb063
C40 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\REPLAY_CL1254A.tsv | a50ba57f34a9bbc5fd5bdfa0a3c93a6e18cdbe185d46c5e965f07c15174e0331
C41 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1254_mtr139\finalgpu_139.out | 6ec0872c2ead37128a0a10c705594f44d4a8f07044a581a3fe757efbc064e163
C42 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C43 | sha | T5\cl1244_mtr_womd_formal_single_compare\TABLE_CL1244_SOURCES.tsv | 552120e70d9629c131827bb1e42f990168e50ab96273df9e0ff7c2e5717df5f4
C44 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C45 | sha | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\REPORT_CL1255A_133.md | 658f44425fd516e995a621e5a59e1ef44deef6d0acab60b1443481e535ec82a6
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\CLAIMS_REPORT_CL1255A_133.txt | 4a7a067af0f21ff2d0421533fc4bda4dafa282d6416027235082156ea7964dbf
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\active.tsv | 624e27540f8f205af56685f3df8fea1dd0e479cfdad0a2ed7921bb9cedb45bed
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\replay.py | 0a295ec70647337f1c2d36e62ce62722c39f2f6510ecc5d18fb148dbc11192ce
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\select55.py | 84c9b6bba35eb5215625b7e8c3c5a4e38f1bd0da7461817428857388e414c7d2
C51 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_status01 | 1815c108cb1fe5f5f1f49086cc39a84796424192e43a7279af6695fe08640e9c
C52 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_start01 | 9ae0b78d380a2a3614882767063b45fcc7098f4af989b68463ed636cc3aceffc
C53 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\PLAN_CL1255A_133_r2.md | f1b0ee3d3f3a40030c2e6344a3b6ee4322a3f5a8c591f8eb5acbf7853a9b2943
C54 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\CLAIMS_PLAN_CL1255A_133_r2.txt | fa625500efd2975b938a13c9e338176b621615f8676811ca18b1b0a893013e21
C55 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1255_ready\site.tsv | c53822039539de62dd24eaf3aa6fc816af5f546c5d20d7e623fcfd812314a716
C56 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1255_pre01 | 284d64b2b1f1ebd97a614d49e6ddabdcb779885070f96d46ee4d8f4c92c3457e
C57 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\DELIVERY_CL1205_DENSE08_118_VS_133.md | e632753f41b40af8062893c4bda93b8628430bf0dbd00e293791e43301c88757
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_after06\outputs\TABLES_08.txt | 1f84d713bf6cd81a2301b0bf4e27b4dc754b23df06e23c7b25d540153e7a4b65
C59 | sha | T5\cl1202_proposal_dense_noise_baseline_118\GATE_CL1202_DENSE06_118_VS_133_AND_NOISE_BASELINE.md | b8a264ec63f331eb5fd539caecc6f646fd3e81df6f0d7aec8882fff19dd05788
C60 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C61 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\PLACEMENT_49.tsv | 40d3d1664b50f55730a704552a9a0de5c16fde17eabe2c3f6cfd1630e57216fb
C62 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\RECEIPT.json | b3d5867a7e1d4f94de1393150af808b7684f495fdaceecda38c237b229c52e01
C63 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\route_hex.txt | cb6c5a94284dad9d7406d41fa4171b1e71ae2c9f3d97508f8a415c867b56a64f
C64 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\placement_49.tsv | c6bb2505dd406066e6e1266a5e18ae25b251e39467e887f3bafd10a2e7c79d09
C65 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1251_review\manifest_43.tsv | 078a4af6609ffb8b1563b156db08f9ee1aca7e2d5f3b2c8092fe1b1616e724c5
C66 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1229b_offline\production.manifest.sha256 | 1cd6216bf2c49869356bc9cf9d58959bb90515139afc64943c1aeb37445a2fe8
C67 | sha | T5\cl1258_wf_b_241_place49\OWNER_CL1258.txt | 94d4b3a39a25aba1bb136bad57dbf1ff20f39f62ae7e1131c2f5990d34e0203b
C68 | sha | T5\cl1256_original_sites_and_nuplan07\site_readonly.sh | 73175d4a29f8e2a5b6b2b4c304d9d583c3d0d8dd52f748462b6581d2fbbc8858
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1248a_133_site56 | f35b241e7ba0424eeeb7ff053cb48869dd3cfc15890e80353e841060278cf6ec
C70 | sha | T5\cl1248_cross_host_numerical_status\queue139_site56.txt | 8fed6287edccdecaf43a3cd0bcf7b82631e3c5896362bb39afcbc2502d0e42f1
C71 | sha | T5\cl858_handoff_wayformer_review_4\schedule_20261206\AMEND_CL824_CL829_NUPLAN_08_MIG.md | f675e90ee2c2e11dab22f530102eb7e4b748b82b107bd1bd24b53da50b63c866
C72 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261007_CANDIDATE.json | 395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4
C73 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\registration_s07.json | fe64079c438703d312bc3c04faa39096af7c893f1c927524e514ea3636cd254d
C74 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\train_entry.py | 1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0
C75 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C76 | sha | T5\cl1217_mtr07_owner_screen\SIGN_CL1217_CL1207_ADDENDUM_r3.md | b1deae7090b1aeb629c1e43680e6740145cb676a81973a04d3c243165bdd2e97
C77 | sha | T5\cl1212_mtr07_exact_restore\GATE_CL1212_AND_SIGN_CL1207_MTR07_r5.md | f70c9e8473f499f272a2601899f779d262b61efff5a940cad484e736a1f24160
C78 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\records\read_cache08_1630.txt | b654a1a393d2abadfa23c5a251b6aaece9d5fe4fa1756bb72faaddb25fee213f
C79 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan07_on_118_query_20261212\records\fit_and_transfer_01.txt | 903d1a2436d1cf591a503dad4ab22f731e0a40ed5ca3a4e0159346060188afc0
C80 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_ordered_data.py | 1030aa74f788115ad897733349e283f27bb0b393592597b3b0d9c1fa1d0c0396
C81 | sha | T5\cl1223_mtr07_entry_and_delivery\REVIEW_CL1223_MTR07_ENTRY_r2.md | dc9c23c6a0b68feccdd56986e6e9b0c076e5afa9bad707f26b5b80c15ab4f88d
C82 | sha | T5\cl1256_original_sites_and_nuplan07\timing07_metadata.sh | 60112cdcc8bb2ea216d45f8f7e799b6aed1cab75badac0ef1d20861962218034
C83 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3036_10.2.15.142\stdout.txt | 770a7cc49703d09775f06374d9dba1171a7ea356065ae9960ff46a41dec01eef
C84 | sha | T5\cl1256_original_sites_and_nuplan07\eta07.py | 8231e79bbc761538c0666fb80a09d9b7c5aa3b3d0e770425de3cf5c57c42d267
C85 | sha | T5\cl1256_original_sites_and_nuplan07\eta07.txt | ac4b33c8b580e58acc55367c1cc0a08690c874e848a11baf7b666c93eef7c88d
C86 | sha | T5\cl829_mtr_formal_training_entry\exec\nuplan_mig08_acceptance_20261206\configs\r2\MTR_NUPLAN_S20261008_CANDIDATE.json | 775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc
C87 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3033_10.2.15.142\stdout.txt | eedea5f0c72e91503260d78a3ef5fbbfddf2f810ead6e8f1d4ea4164591ffdb9
C88 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C89 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\REPORT_CL1258_PLACE49.md | 5b844e10d0b91756e2711fdb4c5cd32e00264b8028f51f8c676aad4d2a8a83b3
C90 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1258_place\CLAIMS_REPORT_CL1258_PLACE49.txt | 3e8d4b757c6d847925677aab007260554c5ce55e4ff806fb5ec6156a621518e7
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
