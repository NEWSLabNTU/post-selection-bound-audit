# 29N 第六项　两格拟合与监督增量验收 [C4100]
Tier 1 - 错接会混用原岗输入、场景目标或外层计量。本次只用人工例，真实作业与原程序保持原状 [C4100][C4038][C5556]。
Action: none
## 第零步 [C4102][C4103][C4104][C4105]
第零步已核派发相邻回执、填时绑定与末行，并逐件核对应普通来源。首格原程序只到投影与目标，另一格合成完成但扫描另案，未发现与本项工程理由相反的原证 [C4100][C4101][C4103][C4105][C5650][C5803]。
## 验收计划 [C4160]
本目录 verify_n.py 只运行首轮。下列每行的脚本与摘要均以本件末尾 C4160 的 T5 路径与全摘要为准。使用 link_n.py、fit_n_final.py、toy_final_n.py。初稿仅留作静核差异，旧门、原次序不变。两格单独进程，每格按折循环造十一窗，前十窗可换，首个替换不移，其他替换远离原点。只在首世界接新增拟合消费，一折后由夹具主动截断。单独两笔人工计量壳测父子，不将站点工作量或旧验收计入 [C4150][C4152][C4156][C4157][C4158][C4159][C4160][C4107]。
- 投影绑定用 verify_n.py。原岗投影与独立视图按原列序、原锚接入，对应数组同一，单改期望列序或锚序均报 view。两个读端分别沿原模块 [C4160][C4110][C4130][C4106]。
- 模拟目标用 verify_n.py。两信号相加并按原舍入生成一个目标交三颗，单改整包目标报 target [C4160][C4115][C4106]。
- 拟合流用 verify_n.py。三颗各五折顺序、训练八窗与测试两窗、第一合法行和空菜单保留。只改外折报 sequence，只改测试掩码报 fold [C4160][C4159][C4106][C4140][C4141][C4148]。
- 消费用 verify_n.py。首颗首折两行各有 W3 和 fine_W 及共同目标引用，单删任一字段报 two-W-fields。原学生五折，预设 Cut 停在首折，前段实计时只认读入、投影抽号、首世界生成与拟合以及总计 [C4160][C3483][C4107][C3237][C3231]。
- 监督用 verify_n.py。预开行政流，人工单调用实退零并有十九段，第二格仅对调用次数加一，预期不完整且退出一。单改入口摘要在派生前拒。不得看见子端打印标记，外层只见行政字段 [C4160][C4513][C4120][C4150][C4159]。
## 前提与扫描 [C4153][C4155]
软件来源清单和预读回见 pins_n.py 及原输出。第一格从人工字节块接，另一格从原投影类型接，不调用其专用造例入口。既有实件、远端、长连接、旧读件与计分均不在本项内。会话扫描、工具首错与前提底单随交接附 [C4100][C4153][C4155][C4130][C4159]。

```claims
C3231 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C3237 | sha | T5\cl1329_keyan11\mechanism_common_r16_synth_1228\student_28c\student28c.py | e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca
C3483 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29j\packet_fields_j.py | 7f0c7291d1697621e5db6f1c19267ea63cd415e1cab0d0cf005021d637b54219
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C4101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRIMARY_29N.txt | e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64
C4102 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\zero_primary_n.py | d5c4e8fbc9a3ccbcea563012c3edd4700ce37cfee458f9c3d174d6cc9a5262f4
C4103 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\records\zero_primary_n.txt | 785e65e17c37a60f4fcf053c3e676eb33fae400534f7433a934f9b7ff612578e
C4104 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\basis_n.py | fe2b5fc4f52e55269a2fd67b629023848b77670732a7fbe8bd5b3973aa996acd
C4105 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\records\basis_n.txt | 662f9efea36ef367e99bb5093faa04fae31b84b47262d8af9c0a5cf5c02dee35
C4106 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_f029_29m\f029.py | 1cbc510b4dafeef45146ddb0c8e95be69d228bb5d86a25155379e7acc17bb7b9
C4107 | sha | T5\cl_mainline_coord_resume_20261226\takeover\p12_f029_29m\r2\job29r2.py | a89ac8a4119869e1bea592762c6433ada5a44c35d1f0972c490b504889e0d5e6
C4110 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\ndp_m.py | 16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3
C4115 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\worlds_i.py | 86b142b20631eb9e070728ebeb2b745f18a0d0ab5f37436f371bbd373e89de2a
C4120 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C4130 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\dense_m.py | 321e4e9f39f56277e6257879ef34fb59b58f156c53a6a0c1cef950ef67cbe422
C4140 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\candidate\reader_r2.py | 520f92d4f31bf653d0872ed0b2630c73815e634de444cbfebb7ae8f64d48ca5e
C4141 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl298_core.py | a197e7db61ed39fbb4892c5fd5087c33bb7f90d49deda76b003ea8ae34772fc6
C4148 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\tree\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\cl298\cl259_core.py | 1a0ee935f1d64fac8b8b9a32554eeb06b34bd80625e79584e111fc5ed59dde68
C4150 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\link_n.py | ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf
C4152 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\fit_n.py | b044b0fcd80ab35245d2a928392c119a5c7f58e4f9ebf831955b612dca362c58
C4153 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\pins_n.py | 748ef8d9c0b2fa443cdf86bcafbff2165f148cced3cdbb72e68ca2db8d22cf5a
C4155 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\records\pins_n.txt | 85fe69b6698b35d724033c074b0cfddb1784bf8590da970d0a35af3d17f721a5
C4156 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\FIT_NOTE_N.md | 3c2b093f8884b8ee5955b51e6c7b190db8bc93ae782ff6121af163fb0b7de663
C4157 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\fit_n_final.py | 966450f9ad7fb272a13ad4eaf6d69b4081f7f83d6148c1c05d6ebe00f6172b30
C4158 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\toy_owner_n.py | 2e747fe6191f40af934ae4bb22c09663717f3c96dcf73f821bfcc3b23cd39972
C4159 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\toy_final_n.py | 3a271021e7bc4b72c9e6e30e18a3f8654874e3501fab4552a4e0b9d94a6c8460
C4160 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\verify_n.py | 5a1371fb50f6be907a447a1841b2c75b57e025c4ead41c3a62e6eefbf8278626
C4513 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C5556 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_NDP_DENSE_ADAPTERS_29M.md | dd9375130665e3c858ac7893c4f5f24e55c783c069008f5be079e30ced99457a
C5650 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\HANDOFF_NDP_P12_29M.md | 99aac36bb0cdda158c9417a7cfb7370dde9159b729ce1037f6b0a26726ca2498
C5803 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\numpy_init_01\HANDOFF_DENSE_P12_29M_INIT.md | 12e82dcce581ed1dabc4575c3a107718de4c62292fbf3e32867c6249cec97403
```
