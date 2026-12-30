# 主线进度表　12 月 29 日第四版 [C5525][C5672]
Tier 1 - 以原域行政状态、实际验收和本人批准分别记账，合成验收不开放真实访问 [C4038][C5525]。
Action: none
台北 2026-12-29 12:52。**241 已通。** 12:47:06 和 12:47:12 两次观察均为 RUNNING，两个工作进程的 CPU 计时均较 12:33 增加。本轮只核原进程、授权状态和本机交付 [C5700][C5701][C5704][C5705][C5709]。

## 一　主线 [C4038][C5525]
| 项目和责任岗 | 到哪一步 | 当前缺项 | 下一次本人审批 |
|---|---|---|---|
| P12 两个先发格，统筹计时 | AutoBot 已跑 5877 秒，工作进程内存高水位 11.435 GiB。Wayformer 已跑 5493 秒，12.724 GiB。两项都在 241 实跑，无标签输入配模拟目标 [C4038][C5012][C5709] | 这两组都是过程值。等任一格实际退出即先核其用时、整棵进程树采样峰值和阶段完整性 [C5012][C5709] | 通过演练与走查后按格请批读真值，不等四格齐 [C4576] |
| P12 后两格，原写端及保管岗 | NDPNet 已接入共用模拟目标，17 个拒例符合预期。DenseTNT 已补 NumPy 依赖加载，按原守卫走通四种模拟目标和 49 个单错拒绝例。保留原失败 [C5745][C5747][C5755] [C5650][C5651][C5722][C5728][C5729][C5733] | 还需接完主视图、拟合和计量，并核首读绑定的账本摘要和无标签名单。只缺历史签收不挡演练 [C4038][C5556] | 原域造数已批，实际读真值另报 [C4038] |
| P09　Wayformer nuPlan 留出，142 原岗与独立读回岗 | 写端预约、读端交接及撤回拒读本机合成已过 [C5392][C5430][C5646] | 真实权限、同代占用与持有证明尚未接上 [C5392][C5430] | 评分单批 [C4038] |
| P06　MTR nuPlan 开发 06、07，118 原岗与统筹 | 双卷按写量核。两级目录、15 件包内软件及 4 件包外版本已核 [C4622][C5545][C5597] | 包外四件的签发与部署对应，解释器与头文件同源、NumPy 和 h5py 的安装出处，随后核实加载 [C5597] | 各颗判定、评分分开，四笔 [C4038] |
| **MTR nuPlan 开发 08**，118 原岗 | 处置两句已签，原文逐字核回。专用输入已备，48 个反例通过。两份独立请批稿已收。专用适配已过本机两用途验证，新增 52 个单错样例均拒绝，权限仍空 [C5740][C5741][C5744][C5755] [C5520][C5525][C5656][C5657][C5666][C5680][C5687][C5710][C5714] | 先核 08 真实正式账、名单、查因和审核身份。判定不等评分。评分才需同颗判定通过、两账及处置回执 [C5682][C5684] | 先[判定](../../cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md)，后[评分](../../cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_SCORE_29M.md)。均未批准 [C5687] |
| **MTR nuPlan 留出**，缓存、评分接入、拟合三岗 | 三路均交本机候选。无损缓存与直接读在人工小账上 235 份载荷和 16 表逐字相同。两个起跑件均未签发 [C5578][C5587][C5593][C5646] | 开发实账等价性和空间，三颗开发评分、锁定 Δ 和策略冻结。口径页制约留出放行，不挡开发 [C5520][C5522][C5578][C5593] | 开发实账核对按原权限另办。终拟合的开发标签、留出放行及接标签各自另批 [C5522][C5526][C5593] |
| 补充 04 独立岗 | 48、49 已核补验 [C5574][C5595] | 50② 仍有 0.0082 与 0.0913 不符，缺可复现输入 [C5595] | 其余条件先齐时另报是否等该项 [C4550][C5012] |

## 二　六项交付与边界 [C5520][C5525][C5526]
1. 两条线入表并单列。已签只覆盖原文第三节。打乱次序仍记超线，双精度仍记未过，装批以正式账为准，证书账仅作比较，首选不同的 6 个动作照报 [C5520][C5525][C5662][C5666]。
2. [开发 08 交接](../../cl1332_mtr_nuplan_118/dev08_29m/HANDOFF_DEV08_29M.md)列出两份未批稿及接入边界。旧填写器限定 06、07，不移用到 08。原 795 窗仅供对照 [C5680][C5681][C5682][C5683][C5684][C5685][C5687]。
3. 正式账定在 home，证书账定在 evo。按旧快照扣两账及 home 控制量后，各余约 148.24 和 121.21 十进制 GB。尚未搬账。容量核对曾错把全放 home 设为装不下，按该快照仍余 102.49 GB。保留失败，不改判据，不据此放行。实拷前重核实余及未兑现用量 [C4477][C5554][C5672]。
4. [缓存与分卷](mtr_cache_29m/REPORT_CACHE_29M.md)保留全部 64 路和原概率。六账未压缩正文估 466.39 GB，未计开销已比两盘旧余量多 105.37 GB。拟先按一卷一套、另一新增本机卷四套排布，第三卷需核约 320 GiB 可用量。尚无该卷或实账压缩率证明，读标签后不跨网补账 [C5578][C5581]。
5. [第三版接入](mtr_join3_29m/HANDOFF_JOIN3_r2.md)已有供体重选、加权和六路最小 ADE、原动作误差严格界及 N6 起点。严格界不外推至平移后的策略臂。速度来源、证书位移、供体支持和留存名单仍以最终口径为准。[逐位联测](mtr_join3_29m/HANDOFF_BRIDGE_r2.md)仅为开发格式合成数据和模拟目标，未读真实开发账 [C5585][C5587]。
6. [首轮和终拟合](mtr_fit_29m/HANDOFF_MTR_FIT_29M_r2.md)分开，53 项检查符合预期。[首轮](mtr_fit_29m/first.unissued.json)和[终拟合](mtr_fit_29m/final.unissued.json)都没有启动权限，未训练 [C5593][C5646]。

## 三　辅助和复核 [C3800][C1800]
- NDPNet 第 12808 号、AutoBot 第 12814 号、Wayformer 第 12815 号均真退零并在原域保存。NDPNet 没有现成 H，未补流。AutoBot 的 A26 缺原同集证明，保留缺项 [C5750][C5751]。原域保存不能证明每个字段有效。按本人顺序已派科研（11）接 A24 本机入口，尚无本单实算 [C3800][C5514][C5517][C5622][C5642][C5666][C5697][C5718][C5719][C5733]。
- 第零步、验收及前提按原单。主线输入、三份正式交接与两笔未批稿文证核回。08 仅核行政输入及原文。首版容量反例与声明问题见上版记录。补充核对依据为 C5686 的 14 项及 C5708 的 159 项，未触真实标签 [C5521][C5526][C5645][C5646][C5672][C5673][C5686][C5687][C5708][C5709]。
- 最近 241 观察号 12816 和 12817 前提分别为请求 1–110、1–141 行，元记录各 1–10、输出各 1、错误空。辅助 12815 同样，惟请求 1–56 行。前两号支撑第一节，后一号支撑第三节 [C5692][C5693][C5694][C5695][C5700][C5701][C5702][C5703][C5704][C5705][C5706][C5707][C5709]。
- 本会话续前 337 项到 C5730 末次事件共新增 151 项，124 条命令、27 次变动，破坏性词未命中，四次文证首退和退订正稿均保留。扫描不含工具调度、子岗记录及截点之后的底单生成和文证步骤。另补本机脚本预览变量误作字符串、首次调用会话接口超过 100 项上限均在取证前中断，改按实际字段和每页 100 项续取。本版用到的交接另见 C5714、C5733 [C5584][C5714][C5730][C5731][C5732][C5733]。
SUPERSEDED-OK PRIMARY_STATUS_29M_r2.md 此件限定用于初稿失败记录、上版时间状态和容量说明。本版更新运行计时与交付 [C5672][C5673]。
SUPERSEDED-OK CLAIMS_PRIMARY_STATUS_29M_r2.txt 仅证上版本身的文证，非本版的回执 [C5673]。

## 四　本版新增回读 [C5734][C5735][C5755]
- [08 专用适配](../../cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py)的[验收原输出](../../cl1332_mtr_nuplan_118/dev08_adapter_29m/records/accept_adapter.txt)中，判定走两个原校验函数，评分另走装批校验。两个正例都明确禁止实际执行。开发 08 和留出均无新许可 [C5525][C5740][C5742][C5743][C5744][C5755]。
- DenseTNT 原验收程序不变。3.9 缺严格配对，专用环境的第二次失败来自纯计算中首次加载软件。独立加载后，原守卫覆盖段意外访问为零。本机小例仅证接入 [C5712][C5713][C5720][C5722][C5728][C5745][C5746][C5747][C5748][C5749][C5755]。
- 增量核对器 C5754 对 23 件原输入、判定与评分接法、两份辅助行政交班分别核回。沿第三节扫描截点，此后本机仅新读交班和软件、运行增量核对、核主线进程本机状态、文证及台账。辅助原收件见 C5750 至 C5753。上述工作未发送新实验命令 [C5750][C5751][C5752][C5753][C5754][C5755]。
SUPERSEDED-OK PRIMARY_STATUS_29M_r3.md 上一版用于同一时点的进程观测和本机接续记录，本版追加两岗已过的人工案例 [C5734][C5735]。
SUPERSEDED-OK CLAIMS_PRIMARY_STATUS_29M_r3.txt 仅证上版填时摘要与通过 [C5735]。

```claims
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_main_29.json | 6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4477 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_late29i.txt | d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4576 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J_r3.md | 4304ce4fb78103de7761f95b12bdb7ac6ffa235e7bf4ca9e02f3777006562bfd
C4622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_VOLUME_ORDER_29J.md | ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb
C5012 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_ACTIVE_29K_r2.md | 3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af
C5392 | sha | T5\cl_mainline_coord_resume_20261226\p09_reader_29h\edge_29h\29i\29l\HANDOFF_P09_COMBO_29L.md | c48c08096ff3ed718eda03e819721339b275e6d8e300d123419efb86f108000b
C5430 | sha | T5\cl1331_wf_nuplan_142\primary_29a\host_29h\edge_29h\29i\29l\HANDOFF_P09_RESERVATION_29L.md | 899ffc025a766302606962743962384828da930d560fad0eadee8238b48ac1e6
C5514 | sha | T5\cl1329_keyan11\aux_29l_site\records\HANDOFF_ND01.md | 1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d
C5517 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_ND_29L.txt | 3dca6548693a383616660e2799b7b62a6fa5e9d13f217bbff46e2a5ebb628a7c
C5520 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C5521 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\CLAIMS_DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229_2.txt | facc0b1f41a0cec0f92c1759f5fb219c3f7de4744d9aa00e24cdd815cfcfbb69
C5522 | sha | T5\cl1332_mtr_nuplan_118\exec\WALK_MTR_NUPLAN_HELDOUT_20261225_r2.md | 7adefbf80f80fe0c14a836c785dda13177f34f435b7189b5ac3ed7bde4008ac4
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5526 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_MTR_08_HELDOUT_29M.md | 7a64e249438b94d73cc20c528bbcd6f5555f37e0e6e7b4388cb59ce1168d12ff
C5545 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_deployment_29m.txt | 55eee9b0a39c3c67e7824dd39a9a526640354af919464eda954a898c82499634
C5554 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\test_placement_29m_r2.txt | a6a8a04b3ee54eecaaaa31e082aa8d56e0d706de29d9282571da64ea6c79ef11
C5556 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_NDP_DENSE_ADAPTERS_29M.md | dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a
C5574 | sha | T5\cl_supp04_paired_futures_20261229\CLAIMS_HANDOFF_29J_B3_FIXED.txt | 8f4b61eebead2fe8bc03491821be76851ae9c24578cbb9b20259fe4183d9fdc3
C5578 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\REPORT_CACHE_29M.md | dcb0e2fa27ddc5f792d5cccb539bdf0d4f5476b8ee1891c1f5776827be47a0b7
C5581 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_cache_29m\records\layout01.txt | caeba83b4ec078acf7a2e5eb75f3e0684045eacd8152b95583ec85fbc1995688
C5584 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29k_cont.txt | 97a14964fad7e83c56436d9ca022dde33064617f21aff29edc163086bda4f58e
C5585 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_JOIN3_r2.md | c5d526550d352789aebb02a11d8ad0872990096c9e7bd953bfe3020bf3bf7de1
C5587 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_join3_29m\HANDOFF_BRIDGE_r2.md | c78c517e67dcb1a11a592feb24c5b5ba15616dd006d5a4bfc233d7adc9081921
C5593 | sha | T5\cl_mainline_coord_resume_20261226\takeover\mtr_fit_29m\HANDOFF_MTR_FIT_29M_r2.md | 31bc01c0a3d71969f6fd83881c215805537a96c952f2f08257c1bde1612f55a1
C5595 | sha | T5\cl_supp04_paired_futures_20261229\HANDOFF_29J_B3_FIXED_R2.md | bdb40c5cc862cdf30b521a0dc4a480bcfec10191605bb00a3044319a1140f816
C5597 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\29l\control_list_r2\HANDOFF_P06_DEPLOY_29L.md | ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c
C5622 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_AB_AUX_29M_r3.md | 690404ba7e54af3d63ca1e6a7b62c07944dab4c2e4e0fe87f59c344fed741232
C5642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\EXECUTE_WF_AUX_29M.md | 9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e
C5645 | sha | T5\cl_mainline_coord_resume_20261226\takeover\review_29m.py | ae6a8c8d92a465b61586ae11d4fcfc4f00516e4882f443cbaebae5a6c9f8dd91
C5646 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_29m.txt | 4379565c4378831bef2a08c3386a892bfbd33c4b4b57144373a836f399f2480f
C5650 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\HANDOFF_NDP_P12_29M.md | 99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498
C5651 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\CLAIMS_HANDOFF_NDP_P12_29M.txt | ad3eff1faa6b59c363361512c77392790bcbb11d11deed8ad89486b470ad15c9
C5656 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\ORDER_08.in.json | 0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c
C5657 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\PACKING_08.in.json | 6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db
C5662 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\RECORD_DEV08_29M.txt | 97e273f838452bd70040e48b7e811f139f2d6d31b585e24365cc78b756aa63ab
C5666 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\review_dev08_and_AB_29m.txt | 482db70c123eeaccd7a3b7709769ce527875b9572ef6a5fe2c336a8d6908575c
C5672 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r2.md | 752497d43aaee439736065b972dfe665943d631c1df5f21c1b0066ec2aaf41a5
C5673 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_STATUS_29M_r2.txt | a7fccedd01f49cf2a63b34b2289fa7749d2bd6f35791134506c38cef442217e0
C5680 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\HANDOFF_DEV08_29M.md | 41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705
C5681 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_HANDOFF_DEV08_29M.txt | 69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1
C5682 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_F3_29M.md | fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b
C5683 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_F3_29M.txt | 53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd
C5684 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\REQUEST_DEV08_SCORE_29M.md | 75003758357b36e88a0f232158d3c1898324e096b5d567624ce900826d54f9ea
C5685 | sha | T5\cl1332_mtr_nuplan_118\dev08_29m\CLAIMS_REQUEST_DEV08_SCORE_29M.txt | 9c91fdfed85af6feba9ab73cdbe7759a1a3c9a9b8a593aaed410776036f5c148
C5686 | sha | T5\cl_mainline_coord_resume_20261226\takeover\accept_dev08_29m.py | 9d8b89d05e5a1804e3e697113bda0ed4e73378d834156dbf108864e096630dc7
C5687 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\accept_dev08_29m.txt | e9c5884bd3c508dfdc7e0a0aaf9d84dec5eb3bbd1fdc43f74dd9ef5eb81188cb
C5692 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12815_10.4.42.241\meta.json | 994d7410e55db5110c35ab3904dceb993bf18cedea099960a9393738e6743c64
C5693 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12815_10.4.42.241\stdout.txt | c9407a440d5d486aed22d2e41e5c368f842eea4e49ca09ba13bccf631fe8b5dc
C5694 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12815_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5695 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12815_10.4.42.241\request.txt | f67d860c5db58fa585c2e608e9946eafb33d024725987292eb52d8805b6c738c
C5697 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\check_wf_store_29m.txt | 680ed58314c52ebbf3880d8006e53a26812fb2b80c806525506906e512f4af2d
C5700 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12816_10.4.42.241\meta.json | 63de940df52b3e3643a2731befc5b40f12acd9b31e01258fe6325b208b6316bb
C5701 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12816_10.4.42.241\stdout.txt | ef023a51eb0abe7b9a8ccedae9f1e4e61243a0c9d403f6f3d9f6bc73c4520299
C5702 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12816_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5703 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12816_10.4.42.241\request.txt | 3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26
C5704 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12817_10.4.42.241\meta.json | 6a9f307d7e3ec996445c792f822e23aab0fc0c4f73ca523c80b8ea47c4aa4bbb
C5705 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12817_10.4.42.241\stdout.txt | 673fd64aacabe5cf1ccfd6dca6bf93979ae6f89ce284af9c01420ba42d22a042
C5706 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12817_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C5707 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12817_10.4.42.241\request.txt | 102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558
C5708 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_scope_29K_10.py | 50a92310e67983315e7b8d2fe8592ba752d9b2df505ca9ecfd591374a823cb41
C5709 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\P12_scope_29K_10.txt | 64e87a1e2ebb9053c4827ac51cc4f37550a545c8bf3de3f4a2f8974946bae6b2
C5710 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DEV08_ADAPTER_29M.md | ee30113e8bb04fb744c20edeaaf7cdd1cc60b21e1e658de5ea2840e667fea876
C5712 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_dt_runtime_29m\stage.py | c9861edf1dd978c53562f1da85f325b58347a13a0742c7d5bad5fdfb5e1de0f8
C5713 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\runtime_dt29m.txt | efdbdbfc003d04444c3664ed224b6bc0fad7074d5fb8fc0e5d3e9a8fd9346d7d
C5714 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\continued_29m.json | 28e5bf959e92c022227bff9df4eb9face3bdd2001840aaccb3675a15e91ca35a
C5718 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_A24_29M.md | 2215d352981dd56acc08794e5ec4203ce599861f6a221383a6ed15f87d016d27
C5719 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_A24_29M.txt | 48fbedf4fba0b85f6bf272e79822a31501813c034225a775cea36aa6e22ad7d4
C5720 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\verify_m.py | c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3
C5722 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\records\check_m_special.post | 5077d13171a9613434b70a88be7e7ce9c3e9bcad5674d9d99fb950a198434140
C5728 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_DENSE_NUMPY_29M_r2.md | e433a47148f20972ef99f1c9c48c177350f1b51a849255b080b391b76881dda4
C5729 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_DENSE_NUMPY_29M_r2.txt | 9a00fdbacb98562c1cde109cd136ce4e46c0863d15600ec775f5bc27dcb2667e
C5730 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\coord_29m_ops.jsonl | c5ebe167efd2de1f51f86bc34f67e35efb87a02640008466d31e8ead630ab570
C5731 | sha | T5\cl_mainline_coord_resume_20261226\takeover\scan_coord29m.py | ff9d5e6262c4b13ed9a5d1525140302586ec4a6e331e9ac542a4af886b8b985d
C5732 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\scan_coord29m.txt | c8e9c0d4d09f5e53494536da56cfcd2a26a42f4f90d1e73234ad6507cea88add
C5733 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\aux_pc_orders_29m.json | 1f7e499383542455cdb4cb0892e5cfa3da30deb42e411aec48086d3c9ba190bf
C5734 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_STATUS_29M_r3.md | 5bf4e6f0f8a83023d5634e8f095bd71a6fd01dbe62c61f5d6e0e8e2e9ccf561c
C5735 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_STATUS_29M_r3.txt | cbe81de41bdcbc86baa87c06c0234f006dde3ae3fc8f3a9d068627b47815599a
C5740 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\adapter08.py | bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9
C5741 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\accept_adapter.py | 71c4f3c1c668e10132a6f1373cbfdbea6c67dd44e959f19b7cfa3b0ded48b9ba
C5742 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\PLAN_ADAPTER_29M.md | 7b456c74a0468a256aa449320fe073f296e6aa7f1cc8d3986eede7e9ecb3652e
C5743 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\CLAIMS_PLAN_ADAPTER_29M.txt | 53414439b8d3679a51ef53817d2c5f678a5c3b8105de7592e68d0c77c609e42d
C5744 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\records\accept_adapter.txt | ccef82c53a5a02f695245a0aa856135c829bc67b5ad579aa972039a35523f745
C5745 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\init_only.py | bfe6b01c384c704c52b20a0a8e3350cf11649e308b9ba998d55ab3d93227727e
C5746 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\init_only.diff | cfc12459a2777c2a434e927bad9556af00795ef908728211124fbc4cdc062d89
C5747 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\records\accept.post | f4f56f02cc3d7f68235a92e6ce4de41a2aeab26ddffe0834a102b99f3c7c340c
C5748 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\records\accept.pre | 05e27debbdbb8efeb66ef101b15565156a049c43d7505c1e6cd3c8dd56d8ad42
C5749 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\plan.txt | 1dd1df71a782a9c01230caec474e6763f5afd562787df79f2c23a15e7b947bac
C5750 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_AB01_29M.md | 73b64c5bfc107c5ea7b4e69a5152be2b12e1754aa21d749a6552b148e4ff19b8
C5751 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_AB01_29M.txt | c84992ebdca9c3ce34e3809fa8ef857c5e7749089cb1830d1fedd38fda4f1006
C5752 | sha | T5\cl1329_keyan11\aux_29l_site\HANDOFF_WF01_29M.md | 4f291f2b82116e410c31dcb8603f7c6b51c3d7038084a0eca961c329048e3ecd
C5753 | sha | T5\cl1329_keyan11\aux_29l_site\CLAIMS_HANDOFF_WF01_29M.txt | fdf62bf1ae13d2aa4e8d1a22bf479a2323c5d91c23a2e9bdc0e4ca7e63628955
C5754 | sha | T5\cl_mainline_coord_resume_20261226\takeover\readback_dev08_dense_29m.py | e2c858b719759dd48686aa9764b536ce49ba558f6b8c972612ef2506cb268f25
C5755 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\readback_dev08_dense_29m.txt | 64c3e7d024e2ede17de53c2af2316dbbf536f27ccea292ce5f9e1b2a7d1c5418
```
