# 两份汇总的一次打印准备与验收计划 [C1200][C1201]

Tier 1 - 出域前漏去小样本统计或接错通道会泄漏受限信息。本稿只验本机合成和程序绑定 [C1200][C1202]。
Action: none

## 1　第零步和边界 [C1200][C1201][C1207][C1208]

已核本令、前令、交付、核收及相邻回执的绑定和末行 PASS。本人原话限定收件人、原样打印、缺项先行及小样本例外。前次行政凭据为总体已回读、附表已存，原令不含本次实发。两次权限按时间分开，未见具体矛盾。只在本机用自造件，实际须另令 [C1100][C1101][C1118][C1200][C1201][C1202][C1203][C1204][C1205][C1206][C1207][C1208]。

据原写端，表三十层逐层有两端及其差，物理层逐层只设差。表四原对照按尺度汇总，未设逐层对照。不存在的列仅列未设，原 missing 原因和空点、空带、空描述列真缺。先列原字段缺项，隐去层的真缺只列空字段路径及类别，不列无效抽数或统计值。不补列、不反推。总体按原规范字节，附表只筛逐层，说明在前 [C759][C795][C920][C929][C1200][C1202][C1211][C1212]。

## 2　逐项计划 [C1214][C1800]

共用核对脚本 cl1329_keyan11/four_tables_28g_print/prove_print.py，完整 SHA-256 在 C1214，按下表逐项核。请求和收件器固定为 C1212、C1213，首次运行前报三件及本文摘要。下表数字均属规则或自造样例 [C1212][C1213][C1214]。

|性质与来源 [C1200]|通过用例 [C1214]|单改一项的反例与预期 [C1214]|
|---|---|---|
|一次与范围 [C1200][C929]|替身只依次各读两个原名一次，均稳定|改文件主、链接、权限、根路径或末次时间任一项，非零退出且输出空 [C1212][C1214]|
|封闭原结构 [C759][C795][C920]|两份完备合成结构可通过|任加身份或摘要字段、截断、重复键、非有限数、布尔计数或改隐去处的结构，出域前拒绝 [C1212][C1214]|
|两尺度边界及隐去 [C1202]|核 5 对 5、4 对 5、6 对 4、3 对 2、0 对 5、6 对 0、双零，按尺度和层号去重，未隐去部分逐字核|只把筛后附表换为未筛表，收件须拒绝 [C1212][C1213][C1214]|
|缺项与原状 [C795][C920]|缺带、缺端、空目标等保留原因，表三和表四真缺在先，未设和隐去分开，标准化项不动|只改说明处数或交换第一行与总体，须拒绝 [C1212][C1213][C1214]|
|同号及双流 [C854][C1200]|模拟首号、成功双退、原请求和双流，换行按原口回显处理|编号、主机、退出、时间、请求、尾标、摘要、任一流各单改即拒绝 [C1213][C1214]|
|独占及保密 [C1200]|隔离目录内原包装器接模拟下游，说明、总体和筛后附表独占写回，公开端仅固定状态|仅改访问检查结果即拒且零调用，重用已占位置不再发送，同名写入应拒且旧件不变 [C1213][C1214]|

## 3　前提和扫描 [C1200][C1800]

授权、原交付及原口是第 1 节前提，写端代码与两候选为第 2 节前提。核两端共用校验逻辑。按绑定程序设计仅模拟原口，站端文件、操作系统、SSH 及私目录访问检查用替身，不进入真实私目录或调用 SSH。合成原输出、前提底单及命令扫描另与本机交接合附。原件、原拒绝证据及先前计算均不改 [C854][C1208][C1210][C1211][C1212][C1213][C1214][C1215][C1216]。
SUPERSEDED-OK ssh_log.py 本次只用既有原口字节作隔离替身，不变更原认证或审计 [C854][C1200]。

```claims
C759 | sha | T5\cl1329_keyan11\four_tables_28f\table2.py | 347c3d068e245d8185993f5e30c71031b01ca43843fc17608902d44adf5fef30
C795 | sha | T5\cl1329_keyan11\four_tables_28f\extensions.py | 92938f040f6ca54ade1a4765a2363da469f901ec1723684c28d39e1f039a06fe
C854 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C920 | sha | T5\cl1329_keyan11\four_tables_28g\additions_g.py | 6aabb2055a26cb571442b541190b15464400a4ead67a6e9da3176f61b36ad609
C929 | sha | T5\cl1329_keyan11\four_tables_28g\job_g_wf.py | 7f1d2eb7a4dd5aad70de5739ae3b68f6d1e2d9ef2fcd4dce2b12a07ca7fbc97c
C1100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_WOMD_THREE_ORIGINAL_28G_r2.md | fec0de2f079b415c2fc307a1f44f5ff7cf5676330499eaa21a62ca2504c890c0
C1101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_WOMD_THREE_ORIGINAL_28G_r2.txt | d14a004b466cdcbe9a7e1cb59a093113720730a408457ade4addb910ae68766c
C1118 | sha | T5\cl1329_keyan11\four_tables_28g\records\admin_g_resume.json | 11ae07e7a935cf9c0e28217443d4c31d28e6ee007640db1ba298461d6778b566
C1200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DISPATCH_PRINT_28G_PC_r2.md | adbe99d81710bb97196f7c57f00fc2c86f3df8b47ed69a0d51bb05cb6b78134b
C1201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DISPATCH_PRINT_28G_PC_r2.txt | 8dcea47e1896c99aa66beded085dd68d1b18c719295c98c5863bf7ce41c402ac
C1202 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_print_28g.json | 87c937edb797e35c94eaf926245f31388b5b29581f617ddda01a373734ea4f6b
C1203 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_THREE_28G_COMPLETE_r3.md | f61d355c40e1d18748d990cc66eb88c87149a90d73cdd7435490aff1c733d4ec
C1204 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RECEIPT_WOMD_THREE_28G_COMPLETE_r3.txt | 6ad4f3a2d9483238ec02c9a7fbe2d635dc03257ed90052cf04a4c938189a534c
C1205 | sha | T5\cl1329_keyan11\four_tables_28g\records\HANDOFF_W28G_RESUME01.md | 95d56c0762d32481e2046b78d49c048222da7f3c8d08d35c2789f4be897ba45f
C1206 | sha | T5\cl1329_keyan11\four_tables_28g\records\CLAIMS_HANDOFF_W28G_RESUME01.txt | 23d8f94ec9a85db9d8302d009f630348ad2ac3d121593cc81f7ea1c96102ba53
C1207 | sha | T5\cl1329_keyan11\four_tables_28g\records\print_pc_zero.py | 185b54c71e7fc322569b6df3acd4bcc0f991213342e381b879cab67c9d0fe7a3
C1208 | sha | T5\cl1329_keyan11\four_tables_28g\records\print_pc_zero.txt | 5c36179f69414a92171d7347146b11103fe7e1608b57365b29e532013ce54bc2
C1210 | sha | T5\cl1329_keyan11\four_tables_28g_print\sources.py | 09a9db78bbb1e91c1c7bedc18edea31495ffd3860e0c9301194222ed3ce03516
C1211 | sha | T5\cl1329_keyan11\four_tables_28g_print\records\sources.txt | e66e735c2bd546dee16ca42bdfa769035777d9536aa2353f7723730e5c643f12
C1212 | sha | T5\cl1329_keyan11\four_tables_28g_print\print_pair.sh | 346957f2738e13696f113991ba58f53bd2a8fd967df65986a4085541f71efc40
C1213 | sha | T5\cl1329_keyan11\four_tables_28g_print\receive_pair.py | 9f1bebde8f573d33bff6a5434ded6ab257379f9336254efcab00f1d600da110f
C1214 | sha | T5\cl1329_keyan11\four_tables_28g_print\prove_print.py | 6509a691a949e8dc408c5dafad8982489c5bc26973201eae651f1cf8af547222
C1215 | sha | T5\cl1329_keyan11\four_tables_28g_print\gate_print.py | 43a92fee069ea3c42ea948b0ac62efc36503a666e9f9d967edbf67c43d44a569
C1216 | sha | T5\cl1329_keyan11\four_tables_28g_print\records\print_pages.js | eb42836f5281dae088561d47b43ab4dc12cd7761774764a304bb51fd97403443
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
