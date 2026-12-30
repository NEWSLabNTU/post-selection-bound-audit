# NDPNet 原域独核接入增量验收 30A [C5314][C5340]
Tier 1 - 错误绑定会影响原岗受理，发现差异保留原证并停报 [C7012][C5314]。
Action: none

## 第零步 [C5314][C5340]
两令及相邻回执各自已在本机核摘要、尾行与填时绑定，未见与本岗职责相反的原据 [C5314][C5315][C5317][C5340][C5341][C5343]。
本机只核程序、行政来源和新增接口，原保管人独自对实件，前台另取身份 [C5314][C5340]。

## 验收计划 [C5353]
每行用本目录同一检查文件，摘要在验收前固定，仅写本目录 records，审定原版与增量另存，禁止占号 [C5353][C5349][C5352][C7012]。
|性质及依据|脚本和 SHA-256|应过|只改一项应拒|
|---|---|---|---|
|当批资源与时点 [C5340][C8418][C8419][C5265]|verify30.py a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0 [C5353]|仅换公件、时点和两处帧号，原资源公件与登记一致 [C5349][C5340]|只改 CPU 为 22 [C5353][C5340]|
|原签收与独立锁 [C7980][C7981][C7926][C7925]|verify30.py a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0 [C5353]|原署两项软件的 1078 与 74 字节及核符声明均保留，固定程序表五槽 [C7980][C1575]|只去掉首件核符声明 [C5353][C5349]|
|同源定位 [C5314][C5319]|verify30.py a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0 [C5353]|以已核安装表和原程序还原唯一同源位置，限程序内部 [C5352][C5319]|只置空预期引用锁 [C5353][C5352]|
|独立来源和边界 [C5314][C7310][C8322][C8143][C7948]|verify30.py a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0 [C5353]|固定软件经原构建函数接入，独核仅出七字段，保管侧与前台核对各自保留 [C5352][C8143][C7948]|只去掉 trust [C5353][C8322]|
|原类型传递 [C8143][C8322]|verify30.py a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0 [C5353]|原公件的行元组和分配单位沿原编码往返 [C5352][C8419][C8412]|只把行元组改成列表 [C5353][C8143]|

## 前提与扫描 [C7012]
只用本次原令、已准行政件和普通源码，所列的原封装仅作格式比对，现场新版本另由原岗绑定 [C5314][C5340][C8322][C8143]。
原授权内独核段只能由原受托边界内的真实角色使用，当前验收不构造有效票据，不取受限附件，脚本、原输出、扫描及逐行前提随交接 [C5314][C5353][C7012]。

```claims
C1575 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\kit_o.py | d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b
C5265 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\review7.py | fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649
C5314 | sha | T5\cl_mainline_coord_resume_20261226\takeover\NDP_REVIEW_AND_WITNESS_30A.md | 1c65704de559654f7e69106a2f6e2964c2a520ba0b543e247181cbf311e3c399
C5315 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_NDP_REVIEW_AND_WITNESS_30A.txt | 68975f3ad32abcea238ec35000b6b9fde6d34f4b8da058bfec7f18d6481f4b69
C5317 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\zero30.txt | 6fc1ca30b11e6c06ddb99b6060c7c580ab279d10aa2ea6426425b0fd9381ae22
C5319 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\proof30.txt | a6a5ae805a9366becd5ebf754a97853817a3351121d4b26716e16d92cbf1d5c3
C5340 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ND_BOOK_30A.md | 8cc50d0d82285f56b1b0104d8333835a892b6caebcffc78aa60ba42e7d3328ba
C5341 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ND_BOOK_30A.txt | ec76e44bb500e034165bb99db4a852947382152f337c5811d1890c7de36ded61
C5343 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\records\book30.txt | 13628c466afcf865ae2a990e5eb6c2bd1e07fed99d91cd43af9511137450c786
C5349 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\review30.py | be1c24bb080b08091671cc1b0fcb2d8798d85e5811bd08496dd4b6a9ae212f9d
C5352 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\independent30.py | d60c74978f5770355355ec7993531bc76225c0da9b0d4606d83e29901d01cfab
C5353 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\29k\29n\next_n\step_o\repair_o\joint_o\ready2\landing_o\step_p\step_p\step_q\step_q2\step_q3\step_q4\step_q5\step_q6\step_q7\resume\verify30.py | a6e4592fd7cf82dc02df132af2f90f77873462a4bf36456b561047b8d76878e0
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7310 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\owner_q2.py | ea9f60f072babc3b45e5dd961d42da99254e52adae4dcf90bed950833fab83b3
C7925 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n2\load_n2.py | fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7
C7926 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\SOFTWARE.tsv | 8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790
C7948 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\foreground6_r3.py | bb5956f4d2e34c4aa948c7202cf991353a5afea8b7db98eff164d8f4c0f45c4e
C7980 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\HANDOFF_ND_29Q7.md | 52f887df9265c4e354f7a992dcb9114a9b34af2db5a2c03de2dec0150796d4b8
C7981 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\CLAIMS_HANDOFF_ND_29Q7.txt | d653d8e1d7b47a8114774d4091ead09e3f72ba6605f6d57a0cecfa7a10fca9cf
C8143 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\join8.py | d493fe9e1800f52447e87c3aa0746af1215ae84fb8b667f7e6682ca6949b7042
C8322 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\step_q6\step_q7\step_q8\pack8.py | a47bf2910699da8976d1deb3ec34bb13909f9f3388dc9db0500ecece049163a8
C8412 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_book_30a.py | ccb10f5ca53fec7345b070935053a89600dcab5fdcaa7b345bd4789e5b65eb0e
C8418 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_resource_30a_r2.py | 2916eaf19ac2a93eb7f3e5f56347b8c1e8ad4b209ab06ffa518f3e6908e1e17b
C8419 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\nd_resource_30a.json | aa9cf31659ca3c19bc8b266d31353fde74d0a6979e4bb455d3002b79491d5ca7
```
