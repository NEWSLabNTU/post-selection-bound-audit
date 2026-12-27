# CL1203｜科研（9）交接签收及九张卡排程，2026-12-14 台北时间 [N01]
Tier 1 - Snapshot and receipts only. A stale estimate can delay a handoff. Resource checks at launch take precedence.
Action: none

科研（9） · 2026-12-14 21:22 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]
## 交付与重新核验

已核并接收。C-train CL1194 r3 的 18 项身份与收件记录逐一相符。CL1169/1170 的 NDPNet 三颗各 5858 窗、3299254 行，偏移连续，241 到达记录共六件 29034607205 字节。依据元数据与回执签收，未重读载荷，不代替读者准入 [C04][C05][C12][C13]。

已核并接收。CL1166/1168 在 243 三颗各两遍，每遍 31 窗的 54354 行相对生产参照均有字节差，首选变化为零，同机复跑相同。PC 在远端完成后解析出错，不重挂。按 CL1165 正式留出账本全留在 142 [C01][C11][C12]。

已核。CL1195 和 CL1199 已批，复核原包通过，没有重复签批。按负责人指示已挂服务器 tmux，118 的 dense_subset118 和 ndp_n1zero118 现场执行 PID 分别 696232、696391，243 的切换 PID 2855142。DenseTNT 正幅仍等 N2、V 和 BASELINE。NDPNet 07 选 02，GPU0 一进程、GPU1 两进程。118 对 133 的 07、08 两表交付且每颗首选差异为零后才允许写基准。主结果保留 133，噪声核对和分子分母用 118。报告跨机无噪声参照、超差窗行数、实际影响和两份 H̄、T。效应不超过参照不得解读为敏感。合同及真值另签 [C02][C03][C07][C08][C14][C15][C16][C17][C18][C32][C41][C42]。

已核。CL1191 补量于 21:01:23 结束。06 三种批次逐位相同窗数为登记原样 40/307、依 S0 同批大小 307/307、统一 128 为 142/307。三组首选均不变。仅收工程证据。三颗及补量齐前不裁定末批，不改登记或阈值 [C06][C26][C27][C28][N01]。

## 逐卡快照

| 主机和卡 | 已核在做什么 | 推断结束，次日为 12-15 | 已核后续 |
|---|---|---|---|
| 142 GPU0 | 21:16 未见计算进程，实验室未确认归还 [C20][C30][N01] | 未知 | MTR nuPlan 08 停于轮末 1，禁止占用 [C30][N01] |
| 142 GPU1 | 21:16 Wayformer WOMD 08 第 127 轮，481918/570150 步 [C19] | 近 30 分钟外推 07:39，近 4 小时 08:16，近 1 小时 09:26 [C19] | MTR nuPlan 07 原链 WAIT_CARD。另有 tmux 资源观察器。没有可执行的前向或让卡接力 [C20][C33][C34][C35][C38][C39] |
| 241 GPU0 | 21:03:32 起 MTR 06 零幅 1500–2250，约 13 分钟 400 窗 [C22][C43] | 按现段 750 窗线性外推约 21:29 [C43][N01] | 不接 08 段，AutoBot 留出尚未许可，未挂 [C09][C36] |
| 241 GPU1 | 06 孪生 148468/148468，08 主机核对过，队列等分段，另有外部进程 [C21][C22][C43] | 视 06 收齐及分段公式，无可靠定点 [C06][C25] | mtr08_share 与 mtr08_gpu1_run 均在服务器，未见已下发表 [C21][C43] |
| 118 GPU0 | 21:18 DenseTNT 08 主账本两进程 [C42] | 全部主账本旧估 04:00，未计校验拖慢 [C29] | N2、正幅等待与 NDP 07 后备均已挂 [C16][C17][C42] |
| 118 GPU1 | 21:18 DenseTNT 07 主账本两进程，双卡交错 [C42] | 单卡转段时刻未知，N2 旧估 14–16 时完 [C29] | 同上，未写 BASELINE [C17][C42] |
| 133 GPU0 | 21:16 MTR WOMD 08 三米 3000–3750 [C23] | 旧模型搬三段 03:25，不搬 04:14，非承诺 [C25] | 已有 MTR 队列，NDPNet 08 后续未放行 [C10][C23] |
| 139 GPU0 | 服务器 21:12 MTR WOMD 08 三米 3750–4500 [C24] | 同一双机估算 03:25–04:14 [C25] | 同上 [C10][C24] |
| 243 GPU0 | 服务器 21:12 NDPNet 06 N1，已完 9 片 [C18] | 旧估 16–20 时 [C07] | N2 已挂，等待 N1 [C07][C18] |

## 142 交接

今晚没有已归还的第二张卡。Wayformer WOMD 的 P6 经负责人特许走电脑续传，21:17 仍在等 126 轮后的终态。已向该执行方交付 CL1204，P6 落地核验后才生成 P7 脚本，未准起跑。nuPlan 留出独立处理，不等 P6 转运 [C19][C20][C31][C40][C44][N01]。

推断。按 4817/2915 窗代理，留出三颗串行前向约 12 小时 9 分，未实测当前 GPU1。若明早 07:41 前提全齐且已互斥放行，约 19:50 做完。此时前向先行，07 后续首启，暂停例外作废。若仍缺件，保留 07 原链先跑。只有在 CL1207 完成签署、单次衔接程序另核通过且前向完全就绪后才允许轮末让卡。没有在电脑挂接力，也未把观察器当成发令器 [C01][C12][C20][C33][C34][C35][C38][N01]。

CL1208 收合成准备，施教授的问题按 CL1209 先查结构。新用途及分组待定，无真实读取、无登记变更和服务器删除 [C36][C37][N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1134_xhost\REPORT_CL1166_CL1168_SUBSET243_AND_PC_STOP.md | 2d11cedd7ed3f195ed6b182097709a07fcac7f66795b83b6d386d9ed368c9501
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\INPUTS_TRAIN_CL1194_r3.md | fde20764bbc627d63b91b5f3103d26d6399508d6ae219927220ad1e90f174b6a
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1169_export\DELIVERY_CL1169_CL1170_NDPNET_DERIVED_20261214.md | c1e5a89059c07c86f26923a18c92eb8d27461552defc9b004f4993d9e39da786
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_01_SERVER_WAITERS_ROWS_DONE_GPU0_PLAN_20261214.md | d7d0f26c0303c315b7d4f22892834354aebd945edbe4b085b6af639aeb3330e7
C07 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\APPROVAL_CL1199_NDPNET_07_N1_118_AND_06_N2_243_BY_SHA.md | 76376b921e11dd163f0321f88a66b793a8fbac9c0c29cc2c14aba7fc0dba5a2c
C08 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 5524d2a1b3c0e1e9d2f22e125576059f476717dc18c7c6e251b175bdad31db22
C09 | sha | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows\RULING_CL1200_MTR_WOMD_241_GPU0_NO_S08_ROWS.md | ceff9d0ca72e628f96662855334314660de8820055fb549d2bc36c0b29ba8575
C10 | sha | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139\DISPATCH_CL1201_NDPNET_08_NOISE_ON_133_139.md | c31cd53e7d7ee0a8bac31462bf9178af3cd333d5ebabc2589a40b6589a1b428e
C11 | sha | T5\cl1165_approval_wf_nuplan_subset60_243_and_xarch_ruling\APPROVAL_CL1165_WF_NUPLAN_SUBSET60_243_BY_SHA_AND_XARCH_RULING.md | 3b7d984094ee334ec8a113552349eb8fccfe305ba7b4665ee77f1465043368d2
C12 | sha | T5\cl1203_keyan9_scheduling_and_receipts\audit_01.txt | 765ba916526601475d2a8b38f097f2e35293ef188c631a79e8a14ee21ec05324
C13 | sha | T5\cl1203_keyan9_scheduling_and_receipts\audit_receipts.py | 304e01389ef8557e2d694736887368c65542f26a961757a93c187b3a65769fe8
C14 | sha | T5\cl1203_keyan9_scheduling_and_receipts\check_cl1195.txt | c7d9d7d7b9771557caf0aa107b23c59a479af472a0e3875164b623133cde4411
C15 | sha | T5\cl1203_keyan9_scheduling_and_receipts\check_cl1199_r2.txt | 2b192cba2047964bd1d5de69f92fcf7da60d323cd4601059129fff4b447be5e6
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_verify118_01.txt | b3e81ecec80c736940801bf08432960b682e395bfb474d0ffe754cc484c449d9
C17 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_round118_04.txt | 6265d1b79d4285bdeb20ef95aa72df3d074f8398f19480aa781f093700c75126
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8982_10.4.42.243\stdout.txt | 236e0906c256c9f3dd952bb17999a4d5ab3852cf80d1223c11ea02a0b916f39f
C19 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2877_10.2.15.142\stdout.txt | c4cbf43e4dbfd3a6bf765be6501b88a90ac5237c3b270394241e6398a6c56205
C20 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2878_10.2.15.142\stdout.txt | 2c1e47b215864674f2e34ea0c91f8f98ba2c805b0972dcce3e4fe1a056fe5405
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8980_10.4.42.241\stdout.txt | 4d6b99d3d5314599ca5fc04d7402b8c5119e87115cdd5f4c5850dff4d39db83f
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8981_10.4.42.241\stdout.txt | 016265aa9f965685162f5c41b29307efd3785c6269d5942aa77bb75f4e1fe79d
C23 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_133_03.txt | b4c10b82d537778f34a6f675fd6aa910ea3c16ba2b9a0ffa3b25fb04b20dcb60
C24 | sha | T5\cl1203_keyan9_scheduling_and_receipts\cards139_03.txt | 57466c752004cf9b72dacf2402204d83bf9824c2d92b675665142af68be53868
C25 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | 3dd8c1ae9e555db4bcb1342737dfb904af58b770db4384d6dd89ceebdbfb0f40
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\REPORT_CL1191_02_PAD_20261214_r2.md | c16bc256ee2f1592dbe78734e46c1a2267ba7072000abf3545868e7f2b775bd0
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\PAD_SUMMARY_8969.txt | 84eba789083b6321435bfac8095d49ed34dfc95f7623aa43f1fdcae55af60f4b
C28 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8969_10.4.42.241\stdout.txt | 855306ade02af1dfb92775a8a0b4230f1024e87f9932409f358d490d88664a3a
C29 | sha | T5\cl1193_approval_118_dense_zero_n2_by_sha\APPROVAL_CL1193_118_DENSE_ZERO_N2_BY_SHA.md | a977af5aeef7e9e3aac47e79f145178ed27b6c03ccebfe59234750d131ecfcac
C30 | sha | T5\cl1129_gate_mtr08_delivery04_and_wf_womd_pace\GATE_CL1129_MTR08_DELIVERY_04_AND_WF_WOMD_PACE.md | d517902963c47ef04169151e16e908fbbd09749eecf3b2466ce4298f358c5b96
C31 | sha | T5\cl1204_wf_womd_s08_p6_p7_supplement\SUPPLEMENT_CL1204_WF_WOMD_S08_AFTER_P6_r3.md | 6ee2f8cbedefbd99b5f84b8d5cb30d6179574a1328069813d1bc4b716354bcb5
C32 | sha | T5\cl1205_dense_noise_118_conditional_ruling\RULING_CL1205_DENSE118_OWNER_CONDITIONS.md | 6b143d7d9eb0cbc82a2cfb2dca6ebde1e98fa0da1937a070ce7b7e603d72fe4d
C33 | sha | T5\cl1206_wf_nuplan_7b_142_dispatch\GATE_SIGN_CL1206_WF_7B_ROLES_AND_DEV_r4.md | 79bc96316ecf67a379aa8125491426a80279e0bf253da220ea5202adaa421d40
C34 | sha | T5\cl1207_mtr07_resume_equivalence_142\RECORD_CL1207A_CONDITIONS_AND_COVERAGE_r2.md | 3dff271479333cde7ddd0f016371fa7ee7c28617dcf5cab98f10228f8dacb107
C35 | sha | T5\cl1207_mtr07_resume_equivalence_142\DISPATCH_CL1207B_MTR07_OFFLINE_HANDOFF_r2.md | dcb9725c01c6a30d5217020d7127791922b7368189b5de99a9f51e7fa462c77e
C36 | sha | T5\cl1208_multiobj_heldout_prelaunch\GATE_SIGN_CL1208_HELDOUT_MULTI_DRAFT.md | 1c09eee93da29f6ffdb4065e6be8971d9cdb009e8f2f0ba3fb7b2910ba7d4f27
C37 | sha | T5\cl1209_autobot_complexity_inventory\INVENTORY_CL1209_AUTOBOT_COMPLEXITY_r2.md | 70f3b9b27bf81648b4ad49cc8d1e262e42b9431006372c84f83bbd38dfc23836
C38 | sha | T5\cl1203_keyan9_scheduling_and_receipts\gpu1_wait.sh | c5e8de0a7eadb3658728bcc506af3ada81770f7bbb1dbb82f26e321486c6f3e4
C39 | sha | T5\cl471_wayformer_training\remote\ssh142_log\2863_10.2.15.142\stdout.txt | 101a3c573128f079035d7015f48a67f7adf9bffd6293f3144b76bbd2d6d3a75b
C40 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\scripts\wait_p6_s08.py | fb785a007561dfe01b2d5557589f0a26cc0b433104e01e38e36bf8395b3eb3ee
C41 | sha | T5\cl1205_dense_noise_118_conditional_ruling\DRAFT_CL1205_DENSE_T3_ADDENDUM_FOR_REVIEW_r2.md | 9789ea4c87f70a56dd08a99d704cf7d62c9d4588314474b5cfe5b36144e12c75
C42 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\CL1203_118_05.txt | 5bcdd114c3598ae4f12273544d144e181cd9bf7b66621314768c4ffbc626f1dc
C43 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8983_10.4.42.241\stdout.txt | e7216fc1fb0454ce1f2c2899934a904810b664cc91cf6c01fa8f146fd76683b1
C44 | sha | T5\cl1203_keyan9_scheduling_and_receipts\p6_2117.txt | 286f95da2f75df4ea3a842a4e7560c5b059981d54b017440f6b6809e8f9ea429
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
