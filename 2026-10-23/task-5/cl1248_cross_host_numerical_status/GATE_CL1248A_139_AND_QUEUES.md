# CL1248 | 139 数值结案与五条主线排程 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 11:52 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 决定与边界

**已核，139 独立诊断正常收尾，未达到零差异。** 133、139 均不替代 243。NDPNet 08 保留 243 GPU0 的原账本，正幅继续暂停。已批的 243 零幅 N2 切换范围只有 06。按原检查逐动作核对，缺项或登记字段不符就停在科学判读前。不能把 06 的许可和将来的结论移到 08 [C03][C04][C28][C44][C45][C46][C47][C53][C54][C56][N01]。

## 139 依赖与收尾

- 已核。电脑使用 D 盘中转。133 到电脑的运行库压缩后 2,186,549,141 字节，电脑到 139 的三件合计 5,018,349,461 字节，均未计传输封装。目标核对 27,274 项，抽取的 12 处模块解析符合记录。电脑与主机时钟不同，未用归档修改时间判一致。执行方留有电脑中转件处置清单和回执 [C01][C02][C08][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C19][C20][C24][C29][C44][C68][C69]。
- 已核。139 主机钟 10:47:10 启动，10:48:36 两窗结束，11:18:45 第一遍结束，11:43:22 第二遍结束，总退出 0。用终态回执逐件核对三份原汇总的字节和摘要，再逐列对回表中六组，不重跑。首选序号比较整数值，坐标和模型分数按对应双精度字节，最大差为六模态单坐标绝对差 [C10][C21][C22][C23][C25][C30][C31][C36][C37][C44][C45][C46][C47][C48][C49][C50][C51][C52]。

| 系统与比较 | 前 30 帧最大差 mm | 60 帧最大差 mm | 分数相等窗 | 依据 |
|---|---:|---:|---:|---|
| 133 第一遍对 243 | 0.019073 | 0.093303 | 358 | [C05][C07][C35][C52] |
| 133 第二遍对 243 | 0.022887 | 0.177029 | 348 | [C05][C07][C35][C52] |
| 133 第二遍对第一遍 | 0.027184 | 0.270332 | 338 | [C05][C07][C35][C52] |
| 139 第一遍对 243 | 0.015266 | 0.091556 | 347 | [C46][C49][C52] |
| 139 第二遍对 243 | 0.022889 | 0.088905 | 337 | [C46][C50][C52] |
| 139 第二遍对第一遍 | 0.019072 | 0.177659 | 350 | [C46][C50][C52] |

每组 5,858 窗，六模态全坐标完全相同的窗均为 0，首选变化均为 0，超过 1 毫米均为 0。139 两窗的 N1 有 589 行，N2 核了 653 个键，但数值对照只覆盖其中两条 S0，未核全部删除和替换行对 243 的正式预测 [C05][C06][C07][C22][C44][C46][C48][C51][C52]。

**推断边界。** 同机两遍也有差，不能把跨机差全归给机器。118 和 243 历史同卡的前 30 帧记录也有非零最大差。保持科学暂停。不能用首选不变、原检查正常退出或单独 S0 小测证明全动作逐位一致 [C26][C27][C32][C33][C34][C52][C53][C54][N01]。

## 12 月 15 日队列，时间均为各自主机钟 [C56][C58][C59][C63][C65]

- 243 在 11:40:42，06 零幅 N1 完成 31/48，N2 完成 0，切换会话仍在。118 在 11:50:55，DenseTNT 零幅 N2 完成 26/36，未写 BASELINE，正幅等待三条件，NDPNet 07 等 N2 结束。08 超差增长已停报，不解除等待条件 [C03][C53][C54][C55][C56][C64][C65]。
- 133 在 11:44:01 本账户无 GPU 进程，139 在 11:46:43 也无。241 在 11:50:57 仅 GPU1 见本账户计算进程。GPU0 仍有他人进程，AutoBot 留出未获正式批准。两个离线补件不占服务器卡 [C57][C58][C59][C62][C63][C73][C74][C75][C76][N01]。
- Wayformer WOMD 08 在 241 GPU1 全动作 5,858 窗、3,150,786 动作，10:34:34 开始，11:39:03 正常结束，退出 0。下游所见摘要与产出相同，11:39:42 自动进入零幅检查，间隔 39 秒。按 07 相同阶段 10:49:05 估计，含间隔约 22:29 完成，非承诺 [C38][C39][C40][C41][C42][C43][C60][C61][C63][N01]。
- MTR WOMD 的 1,358 窗保留暂停，附录仍为草案。06、08 的证书含跨机来源，不能因改用单行就认定已满足零差异。主比较不进论文或台账结论 [C66][C67][N01]。
- 负责人决定 142 上 MTR nuPlan 07 单跑、08 暂缓。原话 C70 中的 MTR-WOMO 按上下文对应 MTR WOMD。先推进 AutoBot、Wayformer、MTR WOMD、NDPNet、DenseTNT，未签新访问或训练 [C70][C71][C72][C73][C74][C75][C76][N01]。

```claims
C01 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.md | eb1e98ebe7ceba1788c8e301b002e882e83642221a2f658b043d62177d8a735e
C02 | sha | T5\cl1246_recovery_queue\CLAIMS_SUPPLEMENT_CL1246A_NDPNET_139_D_RELAY_r3.txt | 3528744597e6d20839bd44b2ee7f0f4aa71e7e3e5f5c4e19eb0d24f7365ad63f
C03 | sha | T5\cl1248_cross_host_numerical_status\GATE_CL1248_CROSS_HOST_NUMERICS.md | 27254c9cf2b9c34df64220fc4664d81c570b154b8a789a2ec61d8c22392c0818
C04 | sha | T5\cl1248_cross_host_numerical_status\CLAIMS_GATE_CL1248_CROSS_HOST_NUMERICS.txt | 0bdc9416c21f622e7a2d6ac2263c33e79fa51498d96260ee3165e1dda6ee0cfd
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_133_139_r2.md | f296a321cf6a0f6b4b3743f8fb416260146bc83772ff2ec4f4b82e7043456b93
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CLAIMS_REPORT_CL1201_NUMERICAL_133_139_r2.txt | e614b5acbd06eec3468ab2e633fedac7da1ec8bff4ce557a382da298b7c6f9bb
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\MEASUREMENTS_133.tsv | 3651bc0fd5d4cb68a82e56c65db9ea802faada087b5efb52d486145732f8659b
C08 | sha | T5\cl1248_cross_host_numerical_status\verify_139_sources.py | 9743db39e3ecf07acb8040384c24d9dd9e5096e83ffd4c37db5c070d5c6af3cb
C09 | sha | T5\cl1248_cross_host_numerical_status\VERIFIED_SITE_139.txt | 8e2e3c430cbaa173771d39c6fa1c874a6c0382fa6857851f6842f125a435b0fd
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\start139.txt | 86d570e0931129c6b038d23214e64da432ef0f8e3855683bbfc8de4cd878f650
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\CL1220_139_active.tsv | 05c845b3ae4bf9a21880aff6cfd7c7e11b07ea35021e03c8a699ac4029bbaf9d
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\verify139.txt | f94af5d0987fe087671b69b451f29b5b28e15b692ac94a0f86fa16ad9fc6608b
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\pre139.txt | f6d63ac248cd0ebb1349374db037564791a1003546073b9e64fe7dcb07903f09
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\sums139 | 3729cae929cb285c5d8ce8729a1b45f70426d5e5802e63bb8930714292f6cce6
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\origin139.tsv | 1ef6c2b3e19f5e5ca4d75497923737122377879ca9416ebb57971678180427d0
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\common139.txt | 914a959487b5572faedfbcc83bab9e55de3ec408e89087683b4b438ff324fc01
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\env133.sha256 | 7f9b47f1ed939e4fb87ce4984ef509c859f1991dce11d66fe504cc7ed0137a61
C18 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\native.tar.txt | 301cb4a7b18734261179bc7e946261cab2e3bb2c6c9120ede3c6afe20c2f6001
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\runtime.tar.gz.txt | 1e335e05eff4c20ae87fb1e67513c31c6be84de5984003178350cf1f5ab12c3f
C20 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\logs\bundle139.tar.txt | 0c1718ed8c566ac8aee08003f99a83246c1cd09642ad9d5330dbd5e8d2a47dcb
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\src\numerical139.sh | 8a69feb64681542390d2d711251e63c2b6a5934abf03b62c2e7e5c269c812f6c
C22 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\src\read139.py | 96c70c38b4d775f547781a5237a7e3417bbc30e1786e72d54aae39de62076d62
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\aggregate139.py | d32395e7c902c558fc9c688ed214f0ef9f57f846add381a2ea2b1f09e3642424
C24 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\sums133 | 08580bc56ee1c0d0771c32097f3692f64f8079078fe06e1c1ed504ac2d975e4c
C25 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch5.txt | 7b3da0411b4d6db7a514443170917eb44eff6e3702f49deac09979ef91792e45
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\outputs\SPLIT_118_01.txt | 5fba3f84cfc5ae5a68eade88ceb84634ce64774189743928587ce5b3eed59e1e
C27 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\per_window.py | 13b620782255ddc77c6f167bac1a9511eff515ed5ef76a1173564de768bfae95
C28 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C29 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C30 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | 3a402a51c1fd1009a6100b96bfdb2a9c87ebdcd13052bb4980da250265cacb37
C31 | sha | T5\cl1246_recovery_queue\SUPPLEMENT_CL1246_CL1201_FORMAL_S0_r3.md | c87f062c0d726d17254c48ce7263e17e0d15db1b025df3b948938651d32cf872
C32 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\outputs\TABLES_243_01.txt | 4760b0710e22c323082309edce3f982721dd90a1f6ec3e58d9900def66fc6b33
C33 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C34 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C35 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1201_exact133_15104048 | b0bf33cb1af2a6ff0ad6f61297456cc16c5a6265875d747f883ac1e89f221975
C36 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\exact_s0.py | fbac5dadddf06c6766f148bd46c0a81f52b5d06534c798b2b2429072f243e537
C37 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 39850bd5e8406f2dddc1e731b91d02373fd875594ba2f03533701e9b4b51d9c0
C38 | sha | T5\cl1247_wayformer08_p7_gate\GATE_CL1247_WF08_241_DEPLOYMENT.md | 339fd06cae2808b5df70db39b30a1c34187efea5c1cd75583e57b4b1b9a023ed
C39 | sha | T5\cl1247_wayformer08_p7_gate\CLAIMS_GATE_CL1247_WF08_241_DEPLOYMENT.txt | f3d42ca421616105e80e77c4fb8b600d9194a4e858eac3e860613aec82a53a80
C40 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\DELIVERY_CL1247_SPEED.md | 7d60b586f211952233eb137d04145cd08c5f053b6c7d607483dcfb130a93868b
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\CLAIMS_DELIVERY_CL1247_SPEED.txt | 06b07f855e30ec9dc60b846ab63013e0d15c09594a43e23ad561a85101993e69
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed02.txt | 2b02e6d169de5158a5be343df39f599abac0a2558cb2badd03d2008ae366110f
C43 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\rates.txt | b458b6fe6f6ce35de8057ed313ebabea8c55cc3b2f636173268696d859a216f3
C44 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\REPORT_CL1201_NUMERICAL_139.md | a94763c2a6740ff136600cfe424cc9fa30e8219f348aafa2b428ed50de7250a6
C45 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\CLAIMS_REPORT_CL1201_NUMERICAL_139.txt | d839f62ebf98b11ca5a2029ee196472139231358f8f473ecdf020113ff26db69
C46 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\MEASUREMENTS_139.tsv | f856235d37653458f92065e4f891c81a3ba350fea743a062be72821ed0f48934
C47 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\watch39.txt | dd00fa1fe2637b55bb8b6c7159d247b99d18227d9bc9c532a14df79c12a3ea29
C48 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\two.json | 9ffd136fb5e5c3163c371a9f1713a57ea7e348170e479407b775c690aa398458
C49 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\p1.json | b0918d66047028a5630ac6161f996335a49d3567e5f0328a0163cb78d754af53
C50 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\p2.json | 34c847684ed6545537f4e565afd1ce659a90d017b24054a60cc5244cccdec86d
C51 | sha | T5\cl1248_cross_host_numerical_status\audit_139_measurements.py | 2d3f4eee02c1e436b0093dbfc64521a4ea75772204dc2fe0ce130bf35f746d3c
C52 | sha | T5\cl1248_cross_host_numerical_status\RECHECK_139.txt | 31a306ec51eca0bd6bd1873f13163ecc62f72258230b0de770a0a73c7f66154e
C53 | sha | T5\cl1249_ndpnet08_host_placement\RECORD_CL1249A_OWNER_AND_243_ZERO.md | abb461c9d1e767ca77fcd8d6675992f46931243249bbb5a89d204a101ee3ec2c
C54 | sha | T5\cl1249_ndpnet08_host_placement\ADVICE_CL1249_NDPNET_WOMD08_HOST_r2.md | 36130c7eca1ba1ae8879c17bd2a3f5c1819cf858260a34c0ec76404d6b11ecfc
C55 | sha | T5\cl1249_ndpnet08_host_placement\queue243.sh | 3284a68e505cc96eb4ad2857c7745ea72bb6af7be6946c908eb66508da5d2804
C56 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9357_10.4.42.243\stdout.txt | 5a858880da7410c0af3f047dacbe0cb38e986cf269da002ac24d0d4502316264
C57 | sha | T5\cl1248_cross_host_numerical_status\queues_133_139.sh | c5b759bba533dc625df20f7c6327fda14b55a11ba175154617233da99f891b62
C58 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1248a_133_last | 90cd6a1f56ec0ad2db9a3a4e5ef7cb3932eb384c315d6c620766c7eb3c18093a
C59 | sha | T5\cl1248_cross_host_numerical_status\queue139_last.txt | 3f5ef9d27686e14c81a3f5b689596ac026a28bde78a7278b165016a0a0031ecc
C60 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\transition03.txt | 558234d6372c6387053a2464db5b2b5acd964b1caceaacef4ca739537d82a91f
C61 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\transition_eta.txt | 4006ee5d265b20a96080a7ac17f19b5eb5a4c56f9238bc9fddb70d3d6b3a6c8b
C62 | sha | T5\cl1248_cross_host_numerical_status\status241_public_r2.sh | 84157e3332799bab0cad6001c8a886cb665a7a5d431b703fe786bcb67110b4ca
C63 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9358_10.4.42.241\stdout.txt | 9b75549101b1ba7acade2c043120aceb6ff9e6af3c24b513bfec6a7401b723b6
C64 | sha | T5\cl1203_keyan9_scheduling_and_receipts\round118.sh | 8dc2f96cede2e94aa09049c459b14ab603fbf811992bb3312c64b35799455d01
C65 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1248a_118_status | ad20e1969a7ce7e5c1b19747052842f0dde47424235f810be2af90afdb2ce90a
C66 | sha | T5\cl1245_mtr_womd_primary_path_draft\DRAFT_CL1245_MTR_WOMD_ANNEX_W.md | 980b1d09e3782e26d61441f4df525b024a1a299831aa7ebcc43c9dadfded1f0e
C67 | sha | T5\cl1244_mtr_womd_formal_single_compare\REPORT_CL1244_MTR_WOMD_FORMAL_SINGLE_r2.md | ecff35989fe612ba9484e51a18e9cde09e2faa17a9d10915c12de48feddf08d5
C68 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\relay_inventory.tsv | cf86f918e0c95abdb1e552d84317353f2e85c560055b59418d58f1f2222d1c41
C69 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1201_ready\stage139\records\cleanup139.txt | 4610d55b8a73c7b90eec0700eec0d8de46f8524e93f0e0e554fd633704daae2f
C70 | sha | T5\cl1250_mtr142_mig_io_readiness\OWNER_CL1250_PAUSE08.txt | 5b2c6b4221028981badf66006c953153514036bea029d572ccad2e9a6b389b8d
C71 | sha | T5\cl1250_mtr142_mig_io_readiness\GATE_CL1250_MIG_IO_AND_FINISH_r3.md | a93254c699595b9950c90fd1593f45343aa3c6a032b891c878dd196cd1940ac4
C72 | sha | T5\cl1250_mtr142_mig_io_readiness\CLAIMS_GATE_CL1250_MIG_IO_AND_FINISH_r3.txt | 496b3e9518c679f3a0ca06f6a041a158bc2547bfe82825e7c935ae2cefefbb0a
C73 | sha | T5\cl1251_wf_b_binding_reconciliation\DISPATCH_CL1251_WF_B_OFFLINE_BINDINGS_r2.md | a0ef328a6aef1813d22abc8450bd3080fd739779df7cc4d8461f61dfe9fd355d
C74 | sha | T5\cl1251_wf_b_binding_reconciliation\CLAIMS_DISPATCH_CL1251_WF_B_OFFLINE_BINDINGS_r2.txt | 061cbc78590e304778d7b7af0be88df8f3cf33f23649aae3ce0275fa0ed4b99c
C75 | sha | T5\cl1252_autobot_heldout_q6_preparation\DISPATCH_CL1252_HO_MULTI_Q6_OFFLINE.md | b084cd7311833029a311f781d1c4ab39252fa0826296baeaee1d1757e2725449
C76 | sha | T5\cl1252_autobot_heldout_q6_preparation\CLAIMS_DISPATCH_CL1252_HO_MULTI_Q6_OFFLINE.txt | abd789b291d2f8a0f1e75f49fb36d7571d8f4f0767ff681b97554316b046e5eb
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
