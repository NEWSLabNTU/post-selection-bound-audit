# 28G　一次打印的原岗准备 [C13][C1022]

Tier 1 - 两份已收汇总须在出域前按本人要求隐去小样本。只验收原样打印和收件，不评价研究结论 [C1009][C1022]。
Action: none
台北 2026-12-28 16:08。科研（11）原 241 保管岗，第 07 版 research-core、research-analysis 与核对纪律 v4。先核本令及相邻回执填时摘要、末行 PASS、本人原话、前令与交付，逐条查相反证据。原来只准行政回执，本次另准一次打印。只做本机准备，另等同号实发令，不提前接站 [C13][C27][C1800][C986][C987][C1009][C1010][C1020][C1021][C1022]。

1. 本机新目录 cl1329_keyan11/four_tables_28g_print。按原生产代码写一份固定请求、接收器、先验计划及纯合成正反例。原岗后续只读原域 item28g01 已存 overall.json 和 additional.json 各一遍，原户正规文件、无链接、稳定、原权限。无其他输入、日志、指纹、身份、重算或写站。首句只取 nvidia-smi 帮助丢弃。脚本严格封闭原产出结构，未知键、损坏、非有限数、重复键及越权均拒且不吐数据 [C759][C795][C855][C888][C1800][C1022]。
2. 先从表三、四原字段列缺项，保留原因，区分未设列、真缺、隐去。按 ten 与 physical 的 by_layer 分别核两端，任一端不到五窗（含零）整行仅留 low_n、high_n，差、均值、带与其余统计均去掉。双端均满五保留。按尺度与层号去重列隐去位置、处数。不得从其他量反推。总体原字节和附表其余原值、计数、标准化汇总及真缺均不动。验收须覆盖边界、单侧、双侧、缺带和失效无泄露 [C759][C795][C855][C1022]。
3. 统筹并行建本机当前账户独享目录 cl_mainline_coord_resume_20261226/takeover/private_print28g_01 与其中原字节 ssh_log.py。接收器用该固定副本独占首号，捕获双流不回显，核真实退出、请求、回读和同号。在该目录新建 delivery，独占保存缺项及隐去说明、overall.json、筛后 additional.json，禁止落普通日志或本机共享区。原岗仅回行政状态与本机位置，研究值、受限指纹和日志不进会话、普通底单或文证。只交本人和主线总表（二），由统筹转交，不另传 [C863][C1022]。
4. 计划和脚本先锁再合成，含本机替身全流程。就绪先报程序、计划和合成输出位置、摘要，允许文证与统筹工程复核并行。工程问题按 E 留原件。任何实发意外即停，不补发。遵守所附 v4 全文 [C13][C1800][C1022]。

首稿替代检查提示另一任务的 SSH 变体，保留首稿和输出。本版补列原口用途，不改验收 [C1024][C951]。
SUPERSEDED-OK ssh_log.py 沿用 28G 原保管岗既定版本及原认证和审计，另一任务变体不适用。本次仅以同字节副本隔离本机目录 [C863][C951][C1022]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C759 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C795 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C855 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C863 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C888 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C951 | sha | T5\cl1329_keyan11\four_tables_28g\receive_g_resume.py | 4b87472ca75ec011312514c447cc05a7270909b10f9f9574d8b8d590a6443d01
C986 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_WOMD_THREE_ORIGINAL_28G_r2.md | fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0
C987 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt | d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c
C1009 | sha | T5\cl1329_keyan11\four_tables_28g\records\HANDOFF_W28G_RESUME01.md | 95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f
C1010 | sha | T5\cl1329_keyan11\four_tables_28g\records\CLAIMS_HANDOFF_W28G_RESUME01.txt | 23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53
C1020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C1021 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt | 6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c
C1022 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_print_28g.json | 87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b
C1024 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\preprint_refuse01.txt | eb2ceea672f79b57ea5c7fdfb7a79e818cd7f818ddd9e23cc191d30ae0bd7db8
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
