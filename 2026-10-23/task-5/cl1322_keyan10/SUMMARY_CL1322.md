# CL1322 · 07 实际接续、08 落盘与冷件收货 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 00:06 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

**本轮没有新增正式论文读数。** DenseTNT 07 已实际接续。00:00:39 核到原双卡两路均进入工作程序，实载构建与同颗 B2 a02 相符。只核到启动，不能推断已补窗数、验收或收益。下列时间均为台北时间。[C005][C006][C007][C008][C009]
## 进度与接手 [C002][C010]
|组合|实收与依据|下一步与条件|
|---|---|---|
|DenseTNT WOMD · 118|旧 06 三项退出 0。旧 07 失败封存。新 07 在 12/17 23:59:35 启动，未见早退、STOP、YIELD、外层退出或整颗完成。[C011][C012][C005]|按中断前 1,690,245 动作和 10,872 秒折算，余下 1,521,051 动作约至 12/18 02:43，另计独立回读。已用 02:44 的一次核收替换旧 08:09 交接。未齐等实退，异常即停，禁止按旧计划发 B3。[C013][C006][C014][C015][C016][C008]|
|DenseTNT 08 与后续 · 118、241|08 还未发。07 的两个真实工作退出、独立全读、完整来源和外层均须通过。[C005][C017][C018]|118 当场复核两盘与双卡，按乙只选一个入口。08 约 5.90 小时加核验。丙需三颗实收、来源差异复核及双端现场，交给 241 的仍仅前 30 帧，收齐才 B4。[C009][C008][C013][C019][C020]|
|MTR WOMD · 241、139|241 第 9676 号，12/17 23:39，06 C 连续 4,328 窗、2,359,263 动作，GPU0 有两个进程。139 沿 23:07 原据，07 F 两退出 0，C 为 1,501 窗、862,814 动作。[C021][C022][C023][C010]|按 241 恢复后累计及末 200 窗分别约 12/19 07:11、01:20 完算，另按两小时估回读和验收。139 仍须终收 A、科学复核和共性排除才放 08。[C006][C014][C010][C023]|
|Wayformer WOMD · 241|WF9、人工正控、六件交接及首读准备沿前报。O 未收，不能给正式读数。[C010][C021]|原端核 06 验收、实放和可用时段。仅余 O 和签署时 O 优先。三颗齐即合送冻结、时间戳和受限首读，分别生效。[C010][C002]|
|AutoBot 留出 · 241|HP07 已按两项裁定改为同一描述符读完先验摘要再使用。未开 H 或权重。[C010][C021]|原端能连续接卡时核三颗 H，再做全菜单无标签配对。若 O 另有实质阻塞，HP07 优先。两项均清才轮 MTR 训练预测。[C010][C002]|
|AutoBot WOMD、NDPNet WOMD、两条 nuPlan|本轮无新终表。AutoBot 旧结果不外推，NDPNet 保持原 V，Wayformer 三令暂停，MTR 07 自然完训、08 不恢复。[C010][C002]|原端沿原条件，未给新出数时间。无新增评分、Q6、K6 运行、私表交接或切源。[C002][C010][C008][C009]|

## 中断与本次实际发令 [C016][C011][C024][C008]
旧号首个失败在 07.1，第 2933 窗，编号从零起。23:33:15.780878 的退出与 STOP 对齐。读过历史，建文件前的容量或 inode 联合检查未过，未前向。第一盘事后余 28,229,296,128 字节，低于保留线，栈不能独自判定具体分支。07.0 约一秒后在预测后检查退出，3151 仅落 1,327 行，原残件隔离，整窗 1,334 行重做，最多重复 1,328 次前向。两个历史重读均列入已准范围。[C011][C024][C025][C026][C009][C008]
原前缀 1,580 和 1,469 窗只按日志与身份有条件保留，补 1,349 和 1,460 窗。原两路缺末次证明仍如实保留。独立全读须按序覆盖 5,858 窗、3,299,254 行，逐一核对来源及内容摘要。若有差异，不补旧窗。[C024][C027][C028][C029][C030][C009]
独审覆盖 17 件部署、本地入口和回执。已核实预检、部署、一次规划、票据、外层命令、一次发令及双路回执。DT-B1-CL1322-07-a01 的两路实际构建匹配，首次实载标记计数 0 符合计数顺序。原 06、原失败批和已提交窗均未重发。[C017][C031][C032][C033][C034][C035][C007][C012][C005][C006][C014][C036]
规划时第二盘 30,887,596,032 字节，补窗占 8,896,417,792。扣 15 GB 保留、2 GB 额外量和 0.512 GB 辅助后余 4,479,178,240 字节。第一盘只读。第二盘 23:49 还余 40,639,336,448 字节，后续竞争有风险，未归因。[C037][C035][C018][C006]
按规划快照，若此后无其他写入，08 不能照搬旧分盘。第二盘独放门槛 36,808,333,824 字节。原双盘算法重算可把全部整窗放第一盘，扣除各项后约余 33.261 与 3.967 GB。只作推算，预记和开索引前重核。若落不下才用第二盘分批及私人 Lab Drive 方案，每批两路合计至多 3 GB，完整封包另留 3.1 GB。未启用远端分批，须核另一入口。[C038][C039][C040][C018][C041][C009]
## 冷件对账与范围 [C001][C042][C043]
Dense 参考三件、四组演练 1,463 件、MTR 测速三件和先前五套演练 69 件，共 1,538 个文件。已向私人 Lab Drive 读回核对并逐件释放对应中间件，保留恢复映射，未实际回迁。路径和摘要在 landing.txt 末尾。首轮 MTR 检查退出 1，另核未签发后才首次迁存。训练缓存及失败或用途不清的演练件保留。[C044][C045][C046][C047][C048][C049][C050][C051][C052][C013][C053][C054][C055]
本轮第一盘释放原分配 1,167,413,248 字节。含此前已在第二盘的五套演练，按原件合计 7,445,491,712 字节。第二盘分次释放区间变动合计 7,445,495,808 字节，两数不能相加。全机余量波动不作迁移功劳。早期核算将圆整量等同于实占，实际相差 3,145,728 字节，修订后未抵扣残件。[C013][C053][C015][C056][C024][C046][C047][C050][C051]
## 来源和后续 [C009][C042]
终收脚本已独审。02:44 原端核 terminal07.sh，必须有 07 LINKED CLOSE。PENDING 即使退出 0 仍未收货。[C057][C058][C006]
本地来源草稿通过局部静态复核。按 06 原收、07 旧前缀与新后缀、08 新收分开，旧外层退出 1 与两次新外层成功条件分别入账。尚须真实收货、两端授予和接收器联动复核，原目录与单一成功标记的旧入口不能直接用。60 帧留 118 保管域。[C059][C019][C060][C020][C061][C062][C058][C009][C006]
## 现在需要负责人决定的事项 [C008][C002]
目前没有。按甲乙丙继续。其余正式读取仍到原定节点另送。[C008][C009][C002][C063]


```claims
C001 | sha | T5\cl1322_keyan10\OWNER_CL1322.txt | cd9951e4eeaf36916890d410d660411272f1e61f43a55ddd65e9731912045566
C002 | sha | T5\cl_mainline_next_after1320_20261217\NEXT_KEYAN10_AFTER_CL1320.md | 28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ack07 | d081e3c475f53269493209d97c6cb83b1bc52b64b342442084f5301aa27ab253
C006 | sha | T5\cl1322_keyan10\work\start22.txt | bb5a38c4528ed786c0c5d042c11f36c815334664462bd2cbd581a0e616f7be52
C007 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\records\comparison.txt | 6c586efda0b7d70f62bc45aaa25109ba009145bffa81ae4c7e99c2c5a0b37118
C008 | sha | T5\cl1322_keyan10\OWNER_EXECUTE.txt | 59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf
C009 | sha | T5\cl1322_keyan10\REQUEST_CL1322_r3.md | 62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb
C010 | sha | T5\cl1321_keyan10\SUMMARY_CL1321_r2.md | 917dcf405f93924d9a480b1370c2211642fbef3fd807907fbf7f6c20cfca5a11
C011 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_terminal01 | e57ed9be102358169cb26442527e25d64992ee6f640544ff54577f345e430cee
C012 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_issue07 | 2efa29c9457b10f1db271b77fba5d4d145384141aa87e64e7d39bebf6f20f958
C013 | sha | T5\cl1322_keyan10\work\landing.txt | c0daf6ee23cc2a96bac052b27c8121d95780541b76ca6450faaa1ab8dc65e9f9
C014 | sha | T5\cl1322_keyan10\work\start22.py | 1f9cf041b17a0035d893a37dc1ac77832802cbe7061f7a07a2b32c676439e877
C015 | sha | T5\cl1322_keyan10\work\audit_r2.txt | 657d3ef9a9ef4266a4bf2b0ee8cfc217ba9e596891f4aa4f0c442436fa1477a6
C016 | sha | T5\cl1322_keyan10\OWNER_BREAK07.txt | fcf16a25fe924ee1960b4fcee0bd0cf400ac5003379d36f53496f15351de9527
C017 | sha | T5\cl1322_keyan10\ISSUE_LOCAL_CL1322.md | fe625f9992ae4da555b2156a1ba4adfe433805e38a2e2bbf501a6bd32c6fd619
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\admit22.py | 1700ab1a041673144f0abeac60f85ef0dcf5eb30e4f89443405d68c9cd3ee7f9
C019 | sha | T5\cl1322_keyan10\b3\lineage22.py | 3645af481a0d77ac7ae2373052ec032aa43e4bb923d23ecb5f0cb5d35138d1b6
C020 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\origin.py | 2873e3a08ccb307328e2b990359eb58d81da197db349fa3c692d9153d8d01cdc
C021 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9676_10.4.42.241\stdout.txt | 941f279324ebd9ac704489324a1f8343307452150c60524d848d9e27ef9b4ab5
C022 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9676_10.4.42.241\meta.json | cd79fe92351117c6f5c477add4ec161bf1876e1eba7b99d51829cbb8a2b31b64
C023 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1321_mt\records\interval.txt | 0cf9963922c177e4f925670cd762bc2ad1b537f3daf5266fb57069d5e0a4170a
C024 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_break01 | 09b39975a96b20933b4135a204809f4e02cfd836933297a9c50fe8ccd3a1e593
C025 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\b12.py | 77782cd9c89bc153ab6e7001336997184daa9f86c966315fb1a6b7dc45992411
C026 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\control.py | b916b20cc4ea3081c828b5d3d6d58d5fd2d83413ba14d12e82bb50af49368a3e
C027 | sha | T5\cl1322_keyan10\plan07.py | c632f934654941521dd3d8ba9ffeac75cffaeb92bf567501da73d164a97fcd59
C028 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\link22.py | af60a941d3f2da83652c811d29b9ba07965a11ee5b8611d0f036af837cd3b2ef
C029 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\control.py | 829d593b7de8319330eb990e4cd75b268aa3935b549bb94b020154736e701676
C030 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\cl1306_keyan10\dense\stream.py | ea898ddd681e12ab7f17ae34e3322c0f19ba70773e5949105784277f80963635
C031 | sha | T5\cl1322_keyan10\CLAIMS_ISSUE_LOCAL_CL1322.txt | f6fef3eb5cc8cf7c8d6e6171e205ee84e99660ddb9fa3d038ef7bebe7ac74a76
C032 | sha | T5\cl1322_keyan10\work\independent22.txt | 149ee6ed09ac055693d0dd181f573bc8337b85312f1767956d1aaa13424b7891
C033 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_pre07 | df7cfbfadb10fe069b91bb97ffc66f60d5f4d940808eb1b56bacbe6fde42e9e4
C034 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_stage07 | f822302d9786694ea3a5689ccffdf4d608c242c3c1c64d86c9da6ea8286dd400
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_plan07 | 9aa65daa700b49027dd9bd20a67ca3d8a5e8caff0ccd8313a8826d2bdfbfa31d
C036 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\cl1306_keyan10\dense\b12.py | eb516e4b12b84715528458b16e5376fc1753d21ffd20464798aa8bea36da199e
C037 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ready01 | 3b360ebf3534fcdef4c37223c5c3f737cca6d902d4a4eb092150634abec2ae9d
C038 | sha | T5\cl1322_keyan10\work\split22.txt | 25e13bf9b6d028053f82e602b9b0048fcee43b16d515c391c52d653dff598ff3
C039 | sha | T5\cl1322_keyan10\work\split22.py | 6a396fc4983ab40563178bff73b7f8495837ca6175f52bafad0da64e5d0e4d0c
C040 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C041 | sha | T5\cl1322_keyan10\batch08.py | bb0f8a4b3dad3d50c8d619a8b210d0e81002ca4c5cc88fd9185d4e17f91abd52
C042 | sha | T5\cl1322_keyan10\OWNER_STORAGE.txt | 109424d4b9003cf0637ac5d93a75e096d0cd4ea39c9c750974a77e5850a48dd3
C043 | sha | T5\cl1322_keyan10\OWNER_PARALLEL.txt | 830198c7a37c40eaaaf9f75bac9382a1ac9cfd3d2fa4ce4d5d2eb5d80da3919b
C044 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ref01 | 981aa3ff5c9bd34ef75ad1d4cd4dceed68a32fe45277354465598086cc3f8e22
C045 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_reh01 | 9ffd695d82a9fb288d92920f64b4379ebedc4a635cc49d7c8ca7a05e7f830203
C046 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_nas01 | 4159d4b2ff8b1729ac88d25a89734062f3ca50587ab7f4aeba1ed9710db48c17
C047 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_move\remote.txt | 1c3fce09d540b1b09737b60b76038bf57af2a38cd2a41f5d2f58fbbeba5d8da1
C048 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_smoke\remote.txt | c2cbbb280059ec18308e8eb9db97ef6471eb99b89427e163891859c45750981b
C049 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_admin\remote.txt | 12cddfa148a133a12b106aad56d1b93523f2d2adc39648301351d0aecca4633b
C050 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_first\remote.txt | 689449f49d7772367aef1d820de3a81ee9a1dbad9b3b7f94104a5c9b2163d39a
C051 | sha | T5\cl829_mtr_formal_training_entry\exec\records\cl1322_nas_write\remote.txt | 81cd4a3216d41e0a84280024bcc7b5c56344dba0c3fa485e92564a966e5d3550
C052 | sha | T5\cl1322_keyan10\work\nuFinal22.txt | 725489793b60144fcd4d5e62b6e1473d6610e470749258a08b2f44a5411e29ec
C053 | sha | T5\cl1322_keyan10\work\landing.py | 70a932f0f57c8928b450dd601fa0de50d680654bc82848510eeae823680d2bb6
C054 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_meta01 | 9c99442938195c7bc3b2db0c2b7a41ab9f3055736e08a1b4d37d741d269011e5
C055 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_size01 | 24a15b5248e09562dbbe9caf21c43356f5b356bfc7f3a663ad788799e54c43e3
C056 | sha | T5\cl1322_keyan10\work\audit_r2.py | 40e34f8d3d824663390ada11a4da23c0a07fdd935ebdfb5cd90be0cb7fa448b3
C057 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\terminal07.sh | 3c6fdd84f10e125c02397a3c15e264365127612196df78ed1a8fe353c51b682e
C058 | sha | T5\cl1322_keyan10\work\rvclose22.txt | 23ba75ad0ef7ed8f9459b57c32b3131a4ef475f3ab9859966b0a7e69af72a69c
C059 | sha | T5\cl1322_keyan10\b3\source22.py | e0944f8da161a435ba829a5c27b12bb6c605f95c7256d4dc89657a2b3d908f1f
C060 | sha | T5\cl1322_keyan10\b3\anchors22.py | 803fab301b4e02f028c3b3ab79df5a954ce003ce6e63bcee8114a2cc25b9fde6
C061 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\reader.py | 1f1e2656d0301ca09e3ce1629116d279bb8afb73bd9d21b2b266b187fb815a4c
C062 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1318_dense\AB\bridge\transfer.py | b795514636adff81a49ae1cb478c046c1e1bda73a4bd842a3b13155de799a88f
C063 | sha | T5\cl1293_wf241_exit_archive\REQUEST_CL1293.txt | f368a3e921ab37c60d2272cc2eaefac01d184f4c9e613e917a4e5a8f827a7897
```
