# 后两格教师程序修订与开发判定生产凭证 [C5800][C5927]
Tier 1 - 仅原岗本机软件接入，原单其余事项照常 [C13][C27][C4038][C5806]。
Action: none
台北 2026-12-29 13:17。各接本岗，沿第 07 版两技能及核对纪律 v4 第零步。承接原 29N、joint_n，仅在本人同一工作范围新目录，核先验单、源程序、正反例、原错及差异。先核已做，旧测试不复跑，非本岗不取。不可接站、取业务件、读标签、签实票、推送或改原件 [C13][C27][C1800][C4038][C5800][C5806][C5927]。
1. NDPNet 和 DenseTNT 两岗各自接入科研（11）的 link_n.py 与 r3/fit_n_r3.py 的 teacher，后者 e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a。旧 fit_n_final 未给 Grid 注入 math，原物和首错保留，仅在新版本修绑定。各自独进程、原格读法与外给视图，最小专项核实实际使用版本、W3 与细分字段，区分教师手例与原域计量。接前单未发请求，分别给原账本与独立无标签成员的最小缺件、计量和运行时预算。不相互等待，不等在途两格；未明成员不得打开 [C5806][C5922][C5923][C5924][C5927][C5960][C5961][C5964][C5965][C5966]。
2. 118 原岗依原单接开发 08 的本机生产回执适配设计。原出具程序先要求两项均 pass，后端则将 RANK 与 B10 分开判。仅用原行政结构和本机代码，核原版能否按已签两句保留 over_line 和原查因，独立验证生产绑定与判定入口。若原出具端确缺，另给可审的最小差异与合成正反例，沿用原判及权限，不伪造通过，不换判据、改签、实发或补开材料。08 的评分专有件不得挡上述工作。06 已核三件仅按原工程结论，余件独立核。07 仍核本颗绑定 [C5520][C5525][C5831][C5832][C5878][C5911][C5927][C5967][C5968]。
3. 科研（11）只接两格共用程序的剩余适配。核新教师和监督入口在两格真实调用的接口约定、计量与可运行部署路径，原身份核实各归原岗。已交可复用者只给版本与短说明，优先免重复，不替原保管人开件。主线优先 [C5806][C5922][C5927][C5960][C5961][C5964]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C5520 | sha | T5\cl_mainline_mtr_nuplan_heldout_20261225\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md | 730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1
C5525 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_MTR_08_SIGN_29M.txt | 2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3
C5800 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C5806 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRIMARY_29N.md | c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37
C5831 | sha | T5\cl_mainline_coord_resume_20261226\takeover\bind131_29n.py | f7fae0513abaf5342b520edb5ba27fda9cc3bd44641203ed412b59e9872f928c
C5832 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\bind131_29n.txt | 6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c
C5878 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_BIND_AND_PREP_29N.md | 74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287
C5911 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\GAPS_08.tsv | bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99
C5922 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\link_n.py | ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf
C5923 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\PLAN_N.md | a970146ed82042988ef45e6b5b29d268b8ac76e1b8000cd21500c41029399990
C5924 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\CLAIMS_PLAN_N.txt | 627045bdca24e6c648ae6b07f230e8ecb4284ac9a385bfc9e2e1a646b2aea226
C5927 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AND_DEV08_EXECUTORS_29N.md | 37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6
C5960 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r3\fit_n_r3.py | e7494f82a46ad9b74e974c3d9485aee62cf7fae867b0a8a9fad2f85d9e4e9f3a
C5961 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r3\records\verify_n_r3.txt | 2f9bb517990e8056c7372428a7c851333a7ab9d8aeb417f5420581ac13530110
C5964 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r3\records\grid.diff | dd8d73a090df3d47d31f21e02d03d2c6643068da08c874c37772f1c2d9e45dba
C5965 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\r2\records\verify_n_r2.txt | 8da5d99366e9dc1fe6cfbb9bc76a5c52c4fe5470a286e0fc0662fb7d098ae3ad
C5966 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\records\verify_n.txt | 9cc4737979e4ba29987dfb82e6e7e2a47edd023b3d5799e9641cfada8a3e2072
C5967 | sha | T5\cl1332_mtr_nuplan_118\exec\score_gates\make_receipts_mtr.py | b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309
C5968 | sha | T5\cl1332_mtr_nuplan_118\exec\scoring_prelaunch\r3\bundle_s06\candidate_01\preconditions.py | f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60
```
