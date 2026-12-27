# CL1247 | 241 GPU1 已启动 Wayformer WOMD 08，全动作段已接上 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 10:38 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

## 已核 · 2026-12-15 台北时间 [C01][C38]

- 【已核】早前 GPU1 的 MTR 分段在 12 月 14 日 23:28:04 退出 0，队列表已空。此后 Wayformer 的转运等待不包含自动发出 P7。训练产物于 10:10:55 落到 241，实包经独立复算、逐机核验和单独放行后才能发送。[C23][C24][C34][C35][C36][C41][C42][C43]
- 【已核】解释器与拟合返回记录的历史身份已补齐。现场有 68 个文件，新增 26 个，另独占创建 1 个目录，权限 0700。最初缺失状态仍在原列，最后状态看 current、stage_expected、stage_match。[C04][C05][C12][C29][C30][C31][C32][C33]
- 【已核】我对照先前核准清单，复核索引 46 项及部署初始、6 次发送各自前后共 13 张表，每张均核对 95 行的目标与实测值，未发现不符。CPU 预检及其后五步的 SSH 返回码均为 0。预检另核了内部返回码 0、第 150 轮权重摘要、8 窗有限且重复相同。启动回执无权替代后续各段的结束回执。[C01][C02][C03][C06][C07][C08][C09][C10][C11][C15][C19][C20]
- 【已核】参考段 10:30:55 启动，10:33:53 退出 0。计 178 秒，5,858 窗，含整个参考段开销约 32.91 窗每秒。峰值预留 23,093,837,824 字节，折 22,024 MiB，加上下文 652 和余量 256，再向上取到 16 的倍数，得 22,944 MiB，与交接事件一致。[C13][C14][C38][C39][C40]
- 【已核】全动作段 10:34:34 自动启动。10:36:38 已做 76,811 / 3,150,786 个动作，报告速度每秒 639.3 个。零幅和十个正幅的后续程序、显存不足时按原条件接续的程序均已挂在服务器。仅后续链可按既有规则再起。主段失败、核对失败或状态不明均须停报。[C10][C11][C13][C23][C25][C27][C38]
- 【估计】按上述速度，余下计算约 4,808 秒，约 11:57 完成全动作前向。写出与末尾核对另计。同卡其他用户的负载、磁盘竞争与后续门槛均可推迟实际结束。整链结束须看后续实测。[C21][C22][C38][N01]

## 科学边界与其余卡位 [N01]

【已核】本次从 142 到 241 搬运的是训练检查点及配套文件。P7 的参考和全动作均由同一台 241 的同一张 GPU1 计算，后续亦锁定在此。文件摘要证明搬运一致，CPU 两遍只证明预检范围内的重复性。没有据此宣称两台机器前向数值相同，禁止拼接其他机器的输出。跨主机复用另需数值核对，发现非零差异停报。[C06][C13][C23][C25][C27][C36][C37][C38][C41][C42][N01]

【已核】GPU0 原补位队列正常结束，10:21:12 的现场查询无我方 GPU0 进程。AutoBot 多对象留出仍无正式启动令。未找到已放行、无需新增访问且能随时完整让回的插入项。本件不启动其他作业。[C34][C35][N01]

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\DELIVERY_CL1247_FIRST.md | 6c36d91d18871e826478b1de13a5123d0a8346cf10c78854a20aa78cdb2a68c5
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\CLAIMS_DELIVERY_CL1247_FIRST.txt | fd7088e69d09308f203658342e98f10923e363aee3594fd11d51c3598d43c404
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\INDEX.txt | a6477b63e5dbe313b13380a3121b9bf5c5be8276e5b0db1bc1f4660f73327fca
C04 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\initial.tsv | 0040ab3423e02a8693b03685a022cf31932c06809fb55b17cc104eda6ad0678f
C05 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\parent.txt | e7f510d0d72c9df16db3b001c7ded78883a61f74582d752b326a01387ce50cae
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send0.txt | 2da98e8cdc8c71b859c66d003698129c0f59ef92bcca00bd4343668d8538970a
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send1.txt | 73a1fb43be1b7fdaa6c92d1419e71c1bf3e3b8b68d427da7bfac6b29c7b4872e
C08 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send2.txt | ec26408800734f457cd25c4d52ec38c75b3977bd1055e7582252f6bb011ebd37
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send3.txt | 70490d972bf6d136792d4f12878ced8ffe332c2ccbd979bbf43a608f9cf471b4
C10 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send4.txt | ee530805b612916155f95cba9cb3ce25ef961fd621900693afef2b94ae623fda
C11 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\send5.txt | 9eed85d40965ead1517836f884970d4a3162233e05e74b03c415f76328431f96
C12 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\after5.tsv | 095f387bfaf4a2f00a602f72b2b9dfb1b57ba0fa67cf75544fb4c27df326c795
C13 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\after5.txt | 1619deba1c808ffa9d32d3a85f359f39b3f03daeff7709d67f15305f097891be
C14 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\status01.txt | c3293b2c48a2ee3f4b5855671702cd8bbcda25f58d248447a6c22ade3241e837
C15 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\stage.py | 625dc0f97d4a8c770455b01769226a7d88cd37e3173f474c7ed0fd167c0bc1ae
C16 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\observe.sh | 09a6fc74936f0aa46a98308d3ebcede34628a311d980f4c1daf3d5b73db78af2
C17 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\parent.sh | 2bf01b114f463fdfc93e54e7640dcf4595f499c376f4735f3b96a01aa977a1e0
C18 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\status.sh | 39ba090d31ada854f9f027575a797cbcfd517d1bbf54b49d018762dd7f46e50d
C19 | sha | T5\cl1247_wayformer08_p7_gate\verify_placement_241.py | a7d41b885cdd0f15dea00fba5b8bb8582bd02b99ab0bf8b0bd09fd077d34e33e
C20 | sha | T5\cl1247_wayformer08_p7_gate\verify_placement_241.txt | 96edc6410725ee79075bf5ff851382f1d4535bdfddb43b3aef7d5992daa1396f
C21 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1058_SECOND_RETURN_S07_MAIN_20261213.md | 4ccf606fc03113b095a9bb4c1d548352696aa31a57aaf09a5314305715c7b104
C22 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_S07_LATER_CHAIN_COMPLETE_20261214.md | afd8294d5bd70f1f886bf1b2e1fd3cf5650de4f2d6be9db940260ae3215e4a36
C23 | sha | T5\cl1247_wayformer08_p7_gate\RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.md | eaaebcf6a19a69cded29eab90a5c97b821ec179d7dfdb14d7fae17a00c466833
C24 | sha | T5\cl1247_wayformer08_p7_gate\CLAIMS_RELEASE_CL1247_WF_WOMD_08_241_GPU1_r2.txt | a191f2ec9b8d646db46d52c2ae03f300a87dcf6a9bbcada990c60634575857c8
C25 | sha | T5\cl1247_wayformer08_prelaunch\WALK_CL1247_WFWOMD_S08_20261215_r3.md | cf30bfa62fc89cb506457bd73c26196bc32a69d32c43ae627a6557caf2757d3d
C26 | sha | T5\cl1247_wayformer08_prelaunch\CLAIMS_WALK_CL1247_WFWOMD_S08_20261215_r3.txt | 10f500264a41023f650e2ce925ad6a62453f6110f84c1d7dba275ada45a61a1c
C27 | sha | T5\cl1247_wayformer08_prelaunch\EVIDENCE_CL1247_WFWOMD_S08_20261215_r2.md | 3e065d3da26d79fdadcf16ce1e63e440b399767ac7f0893cb6693419a91ebcd6
C28 | sha | T5\cl1247_wayformer08_prelaunch\CLAIMS_EVIDENCE_CL1247_WFWOMD_S08_20261215_r2.txt | 687535511e1c3dc58808dea01becc76008a0c8613db74298881589e36b13afae
C29 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\DELIVERY_CL1247_PINS_r3.md | 3c9c077adcaf642af8923359860583c3764024a2ec6aa7e95fbe3a840127654a
C30 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\CLAIMS_DELIVERY_CL1247_PINS_r3.txt | 026501c785bac9f1b8b2c9e7d728ad114c02729a632c23fe3e6f4054721bfad6
C31 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\live_pinned.tsv | d8220427c1842f988a988baf65b1ac2a6b8732832d4a965ca6e27cfeab6aa008
C32 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\complete_pins.txt | 1e4df2b2d1071356198b1faf415f15e030d38e52234d67bef86f149985ad775c
C33 | sha | T5\cl1220_multiobj_readiness_and_deployment\DEPLOYMENT_RULE_CL1220.md | 0f2d1fdb01712ae412806b4e0efedcbd6278d978906e45a44a9f857f8fe0f426
C34 | sha | T5\cl1233_241_queue_closeout\REPORT_CL1233_GPU241_CLOSEOUT_r2.md | fc6a1634276bc69c0fc4c78f4b8bc00e45e6ba7feacb9f41176e521792351e31
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9322_10.4.42.241\stdout.txt | 21af6818a0e77da0ec9cb00b30fd436c03c5428f01203c7ba18dabacd1d1525b
C36 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C37 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\OWNER_RULING_20261212_P6_P7_SIGNATURE.md | 617f94b02a560f3004894c21122d91051a1549d46b787cd257818a817d9b3979
C38 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\speed01.txt | 5e6ac08522e4e5cdca6cdb938fff1348ab182d11517f747b0e4694dced5457a9
C39 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\cl1247\send\read_speed.sh | e3d3621b07dd5e1f584486594d9dc7fa3080b874a23006eb9fd51b53d9729c45
C40 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\handover\handover.py | 3431505206ec72a0a2a28b94f8cc382b61aa485b3333e8d0223158ef59766ba2
C41 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\MANIFEST.json | 8d2a5e3b8810ec4928b9b4b875f90de07b4b5bf529e72f0709abc1c0072dadfc
C42 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\p6_s08\LANDING_RECEIPT.json | e8a20dafe37aa596d58aee6d23c2a7fd768c5053c190b5cfcbd3a03c597035e4
C43 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\wait_p6_s08\events.log | 5f781ae5a324425028cc3509110cf229d7b67afcf8a3b9d7181d586345236e24
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
