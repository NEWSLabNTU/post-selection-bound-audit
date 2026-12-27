# 科研（10）交科研（11）｜第三模型与留出实证
Tier 3 - 错接会重复动用一次性权限。凭原账核对，冲突保留原号。
Action: none

**截至 2026-12-18 20:20 台北。** 负责人转交后，科研（11）先只读核 T5、相邻回执和原通道，回复接手时间及首个动作。回复前科研（10）协调，此后只由（11）日常协调，（10）停例查和新增派发。各原号仍由下表唯一原端签发，具名职责、独审和锁不转。**下一自动动作**为 241 的 K6 完整首组后自行判预算，MTR 两机继续生产。**首个人工触发**取 K6 实退复测与 MTR06 终收中先到者，先核两者原状态，别按预计时刻发令。[C01][C02][C03][C04]

T5＝`D:\Codex\2026-10-23\task-5`。先读 [负责人 r2 指令](../cl_mainline_next_after1328_20261218/NEXT_KEYAN10_TO_11_AFTER_CL1328_r2.md) 第三至五节。方括号对应文末本机路径和 SHA-256。CL635，v6。[C01][C05][C06]

## Wayformer WOMD 结清及主表登记 [C07][C08]

241 CPU `WF-MAIN-CL1313-a01` 五路完整，12/18 20:07:23 关闭，外层 0。#9772 与终收共列的登记、受理、占号、绑定四摘要相符。20:08:41 原接口已核关闭、CPU.recipient27 和用途。科研（10）据此确认交还，首读时段结束，主机余量仍看现场。保留 downstream_release=False，O 原号 WF-O-CL1307-a01 的 C2 退出码永久未知。没有待补发、补读或补签。[C03][C09][C10][C11][C12][C13]

[八项原带、执行数、原生误差及分解](../cl_mainline_next_after1328_20261218/WAYFORMER_WOMD_FIRST_READ.md) 第 8–57 行为有效登记。三颗各 5,858 窗全过门，合并 W2 **+1.445 mm**，95% 场景配对带 [0.829, 2.086]，上端低于 Δ_W＝2.702 mm，判丙。净多改善 +2.924、净少损失 −1.479，R＝−2.146 mm。仅限固定检查点，未证明各指标普遍改善或架构差异。[C07][C08][C10][C14]

## 原号接续｜DenseTNT 和 MTR 谁先具备正式条件就先交谁 [C01]

| 原号与执行端 | 最近原证 | 自动动作、人工条件及权限 |
|---|---|---|
| DenseTNT-CL1324-E9-a02 · 241 CPU 原端 | 20:08:16 进程 531296 在算，无决定或退出。I＝615.420 秒，经过时间不能代 G。[C03][C15][C16] | 只查原终态，取 G、决定、峰值、退出和交还。原 48 小时不改，full107 自续，stop 仅计时，故障保全。正控验收后合送 T1 和私表。[C17][C18][C19][C01] |
| MTR WOMD 06 · 241 GPU0 原端，cl1284_mtr06_gpu0 和 cl1286_mtr06_gpu0 | 19:51 已提交 5,466/5,858 窗，20:08 卡仍有两进程。[C20][C03] | 原 C 续算，估 12/19 01:52–02:38 完算。终态核 F/C 回读、真实退出、全窗及原 32 窗，验收后查实际空卡。F 正式、C 敏感性，训练校正及主读另按许可。[C04][C21][C22][C23][C24] |
| MTR WOMD MT139-CL1311-07-a01 → MT139-CL1311-08-a01 · 139 GPU0 原端 | 本机 19:46 已交 2,980 窗，未退出。[C25] | MT139_CL1324_custody 独占终收和 08 发令。07 真退后等科学验收、共性排除、最新 06 事实及资源放行，再由服务器接 08。两项桌面权已退役。[C26][C27][C28][C29] |
| AutoBot nuPlan 留出 HP07-a01 · 241 GPU0 原保管端执行，科研（10）在 241 独立受理对账，CL253 供核 | 额度适配已装，未开 H。O 已交，K6、MTR06 未交清。[C30][C03][C31][C32] | K6 全退即复测。06 验收、实空卡、净 RAM ≥107,045,211,160 B、显存 ≥19,327,352,833 B、净盘 ≥2 GiB、隔离与连续时段齐全即优先接。原端逐件核验，三颗 H 全过才接权重和 O/U。登记至关闭排除新 K6，Q6 另批。[C01][C33][C34][C35][C36][C37] |
| MTR nuPlan cl829-mtr-nuplan-s20261007-a0001 · 142 GPU1 原端 | 12/17 20:58 见第 21 轮 batch 10092，之后终态未核。[C38] | 07 自然完训，08 不恢复。[C01][C39] |
| Wayformer nuPlan 7b · 241 开发盲终拟合原端、142 原端 | 三令暂缓。241 唯一桌面日志仍由科研（10）保管。[C40][C39] | 不移交具名保管、不启三令，待另行放行。[C01][C40] |
| NDPNet WOMD · 243 原端 | N1 三颗，N2 仅 06，原 V 差异保留。[C41][C39] | 不占新卡，噪声暂停。单备无噪声主读，未获读权。133 不换数值环境。[C01][C41] |

**定时与入口。** 本机核过 Codex 自动化目录、任务列表和 Windows 计划任务，未见本项目仍会唤醒的定时项。旧 nuPlan 下载项已暂停。无新增看守。DT 的 cl1326_close241.sh、MTR 的 status241.sh、HP 的 admin26.sh 仅查行政状态。HP 的 disk26.prepare 和 hp25.on_slot 需真实终态、独立受理及排程事件，尚无已生效租约。仅原角色办具名步骤。241 桌面不得接管。[C19][C22][C35][C36][C37][C31][C28]

**下一号边界。** 仅 a02 因预算停且交清后，按真 G 补算缺项。已有合成小计 47.10–49.16 小时。下次精简 E9 的 64 小时仅批预算方向，保留 K1、独算和 107 组判据。可行且不挤 HP07 时合送新号、全扫、三私表各一次、内存与自动停续。不重办 B5 或切源，不另试跑。详见 r2 第三节和 CL1328 第 33–60 行。[C01][C42][C17]

```claims
C01 | sha | T5\cl_mainline_next_after1328_20261218\NEXT_KEYAN10_TO_11_AFTER_CL1328_r2.md | d9ef77ee584ee3a0c49c183542d5f4ab1eae1f1aa698f8f179fc4794ea0c6881
C02 | sha | T5\cl_mainline_next_after1328_20261218\CLAIMS_NEXT_KEYAN10_TO_11_AFTER_CL1328_r2.txt | 5e9105cf33d4919d1a4d8063e73570bfaed15ea346702c7c44582ed5efb69b55
C03 | sha | T5\cl_mainline_next_after1328_20261218\CLOSE241.txt | e691d472af469beb7e97d1032d869298a5a228003f1dff3cebe5a1facfbc590f
C04 | sha | T5\cl_mainline_review_1328_20261218\REVIEW_CL1328_r3.md | 7c049d39a812e689902e9a31a0e239c87c6e22dfb77d6448005ac7d9555e35a5
C05 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C06 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C07 | sha | T5\cl_mainline_next_after1328_20261218\WAYFORMER_WOMD_FIRST_READ.md | 5f42b7040c21f25bc80d2d760c801eabd0b330f185c0b79b3f25084a6d3d8761
C08 | sha | T5\cl_mainline_next_after1328_20261218\CLAIMS_WAYFORMER_WOMD_FIRST_READ.txt | 3be7c427e7065d0e8e79df867b6abd8e17280343e0a08c4cf34259a6cf2b271d
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9772_10.4.42.241\stdout.txt | ba67b668e3242a43bb13163fcd6734eb73351a5f154d6fcf7abf71e9cb37b8b9
C10 | sha | T5\cl_mainline_next_after1328_20261218\WF_SUMMARY_ONLY.txt | 75deda6498d5c7d62c7941f14b6a9633f0481aed856e5adc1e4e5b51bab86964
C11 | sha | T5\cl1328_keyan10\wf\terminal28.sh | a299d1699dd4884eadbfdda8143c7b53c93c1791014fef31c0cec85260a43783
C12 | sha | T5\cl1328_keyan10\OWNER_WF28.txt | 464b85bdaa708985fbd841a416c53c26c117ded71d389a3165c0c9b8288a66c6
C13 | sha | T5\cl1328_keyan10\REQUEST_WF_CL1328_r2.md | cefdc5b876a7d0e1daca7089464af500e3bf4a945f0ee63fcf120bfa12c2edad
C14 | sha | T5\cl1308_keyan10\wf\MODULE_WOMD_v0_6_CL1308.txt | b1b5bb208f0feebc1deaf5f7c111f4674e847975bbb191195b93c988abd968ca
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9775_10.4.42.241\stdout.txt | 504a28b6a7ce0bd81c8beacc936fbb2105f57d0a64e627426f13f7f43b4c5975
C16 | sha | T5\cl1324_keyan10\dense\grant_a02.json | bcab549e2c1bd982922a8c476040ed7cdcccee91bf0f02262203b42cdd84c69c
C17 | sha | T5\cl1324_keyan10\OWNER_E9_A02.txt | d2a33da4605c3139f1130398c370cc40760c72404ddf1ce5fd49fc88d609f30d
C18 | sha | T5\cl1324_keyan10\dense\numeric_a02_r2\budget21_r2.py | 454af4eb3849f0c97e69e46c05374e49416fccf9ce9989982b2a6c5ab2573873
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1324_dense\cl1326_close241.sh | ef9ede12d0472de8c0370f528bf84bc30e26ffb6ddd07f94d5a6eab496268ffb
C20 | sha | T5\cl_mainline_review_1328_20261218\LATEST241.txt | 7b0de8bf744cfcd092823ed0dbc98638c653dcf6ca184fc937a0e40123ef6912
C21 | sha | T5\cl1286_mtr06_highest_certificate\OWNER_CL1286.txt | 86f400b2000381f4942bba0cc64ca802dd9f9292e7b84448a3ebac15391e1998
C22 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1316_mt\status241.sh | 5a6f4025ce2d81c0b279048d619dc2f5775ea818722f414fea3ad8f815bbd279
C23 | sha | T5\cl1326_keyan10\hp\supply25.py | d5893c678e3f2217601e8dc20bdd5c5a8c2b393de38ad1a3aad3cf59c548e07a
C24 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1327_mt\OVERLAY.tsv | 23c72c5b700a86541079bcc6f6e62f8924063827f61db0122e1a8ad0e2092a6a
C25 | sha | T5\cl_mainline_review_1328_20261218\SITE139.txt | ed1578ff6aba6643868c0163ec9d849a0cb669d3bec7bc2238f7024a5e07461a
C26 | sha | T5\cl1311_keyan10\REQUEST_139_CL1311.md | 31c0788d1387922c8c1eeffe913dc2672ee18dff4ea6f5da4f2c8d328fdd8994
C27 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\handoff139\handoff.out | af6102a9e9d6378d9aa5360963f1c92b68325d5f7de5b59ac283de60e597d648
C28 | sha | T5\cl1324_keyan10\PC_OFF_139.txt | 7639f749fd33b5b675a95daf12c958a4ece309bc41e30ce3c94120b26d171735
C29 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1324_mt\custody139\auto139\entry.py | 6e558c3d33071808c1757611bcf034e962f4b017a119787168da922b1143aac8
C30 | sha | T5\cl1328_keyan10\work\hpclose.txt | a8a6e9a31e4c72a7a80d445c42532a38f3a1314af7338e3b43aa6e4de617bfc3
C31 | sha | T5\cl1324_keyan10\PC_OFF_241.txt | cb79ea61a8992450516029dbb4a0a6e56de596f2575812879d4b742a41e53d49
C32 | sha | T5\cl1324_keyan10\OWNER_HP24.txt | aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d
C33 | sha | T5\cl1307_keyan10\REQUEST_HP_CL1307.md | 12b2aa7368106f428f6deb1367eaeacb29d41784d2c0818cdc0e1a95d51f8672
C34 | sha | T5\cl1321_keyan10\OWNER_HP_BYTES_CL1321.txt | 2441bfab72f3310e7d4eb49bbd8389ba9a1da5480fcc4012ddb945bde0c09d1c
C35 | sha | T5\cl1326_hp_origin\admin26.sh | 6884920a30277a6b78cec69e8d9e99721bf5f73cf4503610648383bcfe837cd8
C36 | sha | T5\cl1326_keyan10\hp\disk26.py | 9713d3dd26d2b7c9a24e115d38045a7b78b2a9058f9fae1236108cc34955c01a
C37 | sha | T5\cl1326_keyan10\hp\hp25.py | c6d9608f2ce0522d409227636b0bcdc7f8af1411940af1650ec31005f7a15a69
C38 | sha | T5\cl_mainline_review_1318_20261217\OBS_CL1318.txt | c008ba2dd4dfb8409ded9caa8eaf31b048b2bddc10aef6bba128132529baf2a3
C39 | sha | T5\cl1327_keyan10\SUMMARY_CL1327_r2.md | 9d272db464c2ee03694f488ef746bcf7aca96d98acf0e5b4508aeb46110e6472
C40 | sha | T5\cl1303_keyan10_mainlines\service\REPORT_SITE_r2.md | 4be98c22e6906eb501e8fd412b30a12b64b4bf9c9183285b8b80aac4a71def6c
C41 | sha | T5\cl1298_ndp_v_scope\DECISION_CL1298_NDP.md | 2bf0634de1a56b0e9b34207205038cd1fc5752441f86bdf2479c35b72bab5012
C42 | sha | T5\cl1328_keyan10\SUMMARY_CL1328_r2.md | 7e6dcb725b5c65bccd6939ac3ee5f1585a5c73164bed599b5a06023110f8aec1
```
