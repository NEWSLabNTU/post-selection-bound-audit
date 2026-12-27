# 科研（10）｜CL1312 后跨 VPN 交接与主线补充
Tier 2 - 通道更换可能影响单次交接。原件及计次不变，异常只停受影响环节。
Action: none

致交付 [CL1312 总报](D:/Codex/2026-10-23/task-5/cl1312_keyan10/SUMMARY_CL1312.md) 的科研（10）。以下为负责人转发稿。由我明确转发为执行指令后生效。前令未变部分继续执行。[C01][C02][C03][C20]

## 一、两条线都改走中转，不再等开端口

我确认 118、142 在 NEWSLAB215，133、139、241、243 在 NEWSLAB442。142 和 118 到 241 均按不能直传安排，停止重复直连测试，撤下请实验室开端口的事项。原握手超时保留，未因此消耗正式交接。[C17] 第 3–5 行，[C06][C07] 第 1–4 行，[C08] 第 8–13 行，[C09] 第 1–5 行，[C25][C26][C36]

**本次只调整 Wayformer 甲与 DenseTNT A 的传输方式。** 两条链分别优先用 Lab Drive 项目受限目录中转密文。若同目录不可用或本机更快且能保持相同隔离，可由本机仅转递端到端密文，优先内存转发。例外覆盖原件中要求直接传输和禁止 PC 经手载荷的相应字句。中转位置不得取得明文或解密密钥，不得留作第二份可用数据。原来源、指定接收端、范围、读次和验收不变。[C02] 第 5–29 行，[C04] 第 9–25 行，[C05] 第 5–11 行，[C38] 第 9–10 行

- 先复用已有设施。118 经 Lab Drive 到 241 已有 18 件核对成功的先例。三机的 labdrive_home 挂载来源摘要一致，尚未验证同目录权限。各线用无敏感内容的小样核实本次路径、两端身份、收发与确认，核实际容量。正式预记前选定一路，不碰实件做连通性测试。[C15] 第 15–21 行，[C16] 第 2–7 行，[C17] 第 7–25 行
- 旧入口绑定直连地址、端口和握手。只修改受影响的传输、父端准入和回执核验，更新相应绑定并独审实际入口。新通道须能证明两端为原主体、同一单号、原顺序、完整字节和摘要、收妥确认与真实退出。不得跳过旧检查后直接记成功。满足原条件与本补充即执行，无需再报路径。正式尝试出现中断、回执不明或不符，原号留证，禁止换路重发、重开源件或自动验收。[C03] 第 11–16 行，[C10] 第 13–17 行，[C11] 第 178–194、217–245 行，[C12] 第 195–207 行，[C13][C14][C35]

## 二、正式出数和留出并行推进

**Wayformer WOMD 优先实际收货。** 142 原端只按序读六件一次，241 隔离接收，不等 MTR 06 放卡或 WF-O。同步定版三读、独算、正控与正式第一读申请，首读不等辅助实验出数。甲收货后仍按乙的原条件，在另获准的第一读内逐颗过门再用表，失败颗不开。尽早报第一读最早可执行时间及所缺条件。[C01] 第 35–39 行，[C04] 第 13–25 行，[C24] 第 7–23 行

**DenseTNT WOMD 现在解决空间。** 118 原任务 196/288，06、07 总检退出 0。按当前两盘空间及最低规划，三颗同批差约 4.24 GB。B2 先行、B1 分批可让前两颗开工，仍要保留已成账本，不能把分批算成腾出了空间。现在核可迁的闲置副本，按原许可转冷盘或 Lab Drive，核实后计入，保护在用材料。原任务总检放卡后实核双盘和配额，按实际可行顺序接续，明确 08 落点。[C17] 第 91–126 行，[C21] 第 13–28 行，[C28][C37]

三颗 B1、B2 全部收齐再做 B3，按 06、07、08 逐颗一次。118 保留原生 60 帧，241 仅收指定 30 帧、原对数分数及获准身份凭据，三颗载荷约 29.03 GB，另计索引和临时空间。三次独立回读和对账全过才做 B4 无标签重绑。私表、B5、切源与正式评估另议，保留 CL1205。[C03] 第 13–16 行，[C05] 第 5–14 行，[C24] 第 25–31 行

**MTR WOMD 在 139 已进 C，现在重估 08。** 台北 12/16 22:53，07 F 共 5,858 窗，生产和原回读均退出 0，C 已有 9 窗、1,306 动作，未见 08 目录。241 的 06 已提交 3,114 窗、1,727,558 动作。推断按续跑累计 5.88 动作/秒，约 12/19 18:10 算完，另计回读验收。先按原顺序运行。用 07 C 连续批次的实际动作吞吐、显存和磁盘等待重估，不用首批外推。NVMe 优先，空间不足按已批同机选择器执行。[C17] 第 27–89、119–122 行，[C18] 第 15–24 行，[C01] 第 26–31 行，[C27] 第 9–19 行

请分报 139 收尾、三颗收齐、最早获准可读项目和含 W3 的完整主表各提前多久。原计算的 other 为空。推断按快速情景，06 若 12/18 13:29 收齐，HP07 立即用 30.38 小时也到 12/19 19:52，比 139 顺序预估的 13:56 晚。训练校正仍排其后时，139 提前约 11.69 小时，完整主表提前 0 小时。用实际队列更新，缺实测给情景。确有净收益就报一次同卡调序，未改序不提前起 08。可独立成立的获准项目先走。[C18] 第 30–42、47–55 行，[C19] 第 46–60、76 行，[C20] 第 58–68、95 行，[C17] 第 127 行

**AutoBot 留出同步推进。** 241 放卡前核足内存、配额、隔离、计次与接续条件。HP07 就绪优先，H 与三颗 CPU 及后续前向连排，不为等卡提前开件。空档足够就插入 WF-O，算入装载和回读。若 Wayformer 只差 O 且需要调序，带两线净影响一次提出。HP07 只报无标签敏感性和收益偏移上界。Q6 的登记顺序已用替身验证，未获准做真实追加评估。[C20] 第 58–76 行，[C01] 第 47–49 行，[C22] 第 15–28 行，[C23] 第 1–5 行，[C29][C30]

## 三、下一次交付

先报新增正式效应与可写结论，沿用双基线，分清校准、方向修正和换对象增量。没有新增就直接写明。随后报各线真实收货、剩余依赖、最早可读时间及依据。工程适配自行办理，科学口径和新增访问另议。其他在跑任务沿原安排，交付只给我。主线总表未代发、未改任务、未开件。[C24] 第 23 行，[C02] 第 21–29 行，[C20] 第 88–98 行

### 复核依据

沿用原端已批范围及现行研究规范，T5 为工作目录。文末 C 编号列相对路径与 SHA-256，行号按各原件计。现场事实有变化以新回执更新。下列为协调参考文件，不是正式运行入口。[C31][C32][C33][C34]

```access
CHECK | pc | T5\cl1312_keyan10\SUMMARY_CL1312.md
CHECK | pc | T5\cl1312_keyan10\CLAIMS_SUMMARY_CL1312.txt
READ | pc | T5\cl_mainline_after_cl1312_20261216\OBS_CL1312.txt
```

```claims
C01 | sha | T5\cl1312_keyan10\SUMMARY_CL1312.md | 10bc55b0c0bc2359d951ba19ac0b08382fcdc0dbf6032cce48efd37e86c8d3d6
C02 | sha | T5\cl1312_keyan10\OWNER_WF_DT_CL1312.txt | 5d814a79caf8016eb0d25ddb7909fde2f6a2c4fc99c5cef6c38f3b104d4b014b
C03 | sha | T5\cl1312_keyan10\DECISION_CL1312.md | c2389587323b6bea80bdcbec6e45da70e004cf290940a094e4ede39710e5338a
C04 | sha | T5\cl1312_wf_restricted_handoff\REQUEST_WF_HANDOFF_CL1312.md | fada3b3a1552231d153454181ff7cfb802c73a838c78736ba0b5a56d0ffee7ac
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\DECISIONS.txt | 0a518eee7b43fb6cb351eba25ac4d0b1c415a37825dba0081837bc84bc0d082d
C06 | sha | T5\cl471_wayformer_training\remote\ssh142_log\3240_10.2.15.142\stdout.txt | 36b593e83f8654957e8f1a4c9a09bd755e15c20f1f1b16dd50b3411ba5bf4edb
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9632_10.4.42.241\stdout.txt | 152a68576589325184e2087f0c096ae8064343fb1e45f19139be80a7ccb48a51
C08 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1312_tcp118_r2_01 | 60ea70c6ab54a4c1cb6462d7e91bbbadd11b766aae3a7277badba1bf7fe21749
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9633_10.4.42.241\stderr.txt | 50e448d47213248c3a6569cf8887377ba2a535d1cd259102b72ceb49365f99aa
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\ENTRY_AB.txt | b3c16a629cef22de24de60075e03d48655215bf1992b92bb7a0b2e45d5d43d6a
C11 | sha | T5\cl1312_wf_a_site_r3\pc.py | a8eee57d6227e362d441af92f0aac86e903fc8df557d7185d59b423391e79a2e
C12 | sha | T5\cl1312_wf_a_site_r3\link\run.py | ae92f1cf727f8caa182a846f4cf5b54b8a39c80f1054ba5a62cce4d5b4d4bdc4
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\dense_tls.py | 28a22c9e3e9947670475ddffd51856a1a87eaed7c931100b79970ab4941c0af2
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\pair_admin.py | 6f92f5664acbb6c68a2422b09f4b447f229e2c8ed8b76ea3a6b42cff7ab07468
C15 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C16 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CHECK_CL1194.txt | f646748c12eb61b3d0f9984a83d7e3a6d85e9eea8f9afd290e2a5c6489d2c356
C17 | sha | T5\cl_mainline_after_cl1312_20261216\OBS_CL1312.txt | 9986dba7131b21c7e21db7e5f5b31611afb442e4116a1e803f24611e91a33a46
C18 | sha | T5\cl1312_keyan10\LATEST_CL1312.txt | b0be35f24b91655bdcf08ec7c60aaeb3f42474a3dad9a55446e3fe9cd4620d4e
C19 | sha | T5\cl1312_keyan10\mt\compare.py | d4e258cafecd4eca33ddc0d07438cebb11f20a75b4da295060d3d9e2bc9672a0
C20 | sha | T5\cl_mainline_next_after1311_20261216\NEXT_KEYAN10_AFTER_CL1311_r2.md | 013315c572e558a13cdd28069231c80b2c09af26ba222211aa6c4cd944d4e3f1
C21 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1311_118\PLAN_CL1311_118.txt | 2bbd5c43e9d85c592c55efa10f32864ddd1b4e3706d397c3b81ad53ec2a05b6c
C22 | sha | T5\cl1312_keyan10\q6\ORDER.diff | aa7100648bc10a2a811a293f0a2212612cc6f452faf360df5e030692a770fbdb
C23 | sha | T5\cl1312_keyan10\q6\OFFLINE.txt | 6d55dcf2e38269ac3ef8ac7ed879d445d565dbd7a461caa7ed5169834eef2b61
C24 | sha | T5\cl1312_keyan10\READINESS_CL1312_r3.md | a74e3b9b81802e0f7a5815d769294b8a246f29e4177c05555144b7c9aa5ca346
C25 | sha | T5\cl1312_keyan10\work\wf_direct.txt | 79a63765091e5a9a279ed936ed95a20a68efa90338f94ceccaa4885bab400214
C26 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_AB\REPORT_CL1312_AB.md | ed491b3109ea460b36bba151f79c40fd205d1a5342f5de75df8efd5475b9257e
C27 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C28 | sha | T5\cl1307_keyan10\REQUEST_NEXT_CL1307_r2.md | ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec
C29 | sha | T5\cl1312_hp_origin\HANDOFF_CL1312.md | 5f19743942de33c762ba04c877f9a040cbc56b5957ad81d69005c4d67cc6d7aa
C30 | sha | T5\cl1312_hp_combo\HANDOFF_CL1312_r2.md | 25a4a56907db51b83beae4b2d581154a2a84b7ca517adaa98f14deb2b66f3ce9
C31 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C32 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C33 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C34 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
C35 | sha | T5\cl1312_keyan10\dense\transport.tsv | 91da3eecc33786657a667cbbbdcd22d1eba5792ddc4d5c2de7e91e1f1b06c43f
C36 | sha | T5\cl1312_wf_a_site_r3\SITE.json | a19c19d0c401d63e7a18e4133583079d32f3fb69c243362dbe3c97f59c4644b8
C37 | sha | T5\cl1307_keyan10\OWNER_NEXT_CL1307.txt | b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5
C38 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1312_118\REQUEST_CL1312_118_r2.md | 64a76db4e64728e691f2e531276b641ecedfd84682e4634b2693efd72cbc9ece
```
