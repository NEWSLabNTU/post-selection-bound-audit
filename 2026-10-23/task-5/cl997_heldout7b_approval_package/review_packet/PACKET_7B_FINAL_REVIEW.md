# PACKET: nuPlan held-out round 2, 7b approval package, cross-family final review

Each file below is reproduced verbatim with line numbers (format "<n>: <text>"). The header of each file gives its path under T5 (D:\Codex\2026-10-23\task-5), its SHA-256, the line range included and its role. Files named in claims blocks but not reproduced here are not in this packet.

======== FILE T5\cl997_heldout7b_approval_package\STATUS_7B_CREDENTIALS_20261206_v3.md | sha256 878d4b720d2073e93ad1290fe54202d14c35cc1e7375f697c8cbaf23fd671047 | lines 1-59 of 59 | package: status table v3 (13 items) ========
1: # 7b 凭据 13 项现状表（2026-12-06，第 3 版，即 7b 批准包目录）
2: 
3: Tier 3 - 写错的代价是 7b 批准时漏核或错核一项凭据；恢复途径是按本表所列原件重核。本表不放行 7b，也不放行任何留出输入。
4: Action: none
5: 写于 2026-12-06 22:08，会话「留出线7b」。本版替换第 2 版 [C01]（已交，不改）。凭据清单原文在登记第 286 至 300 行 [C02]。状态：齐（原件在，已把关）、部分、批准时（批准时出具）、批准后（登记安排在批准之后产生）。[N01]
6: 
7: ## 0 相对第 2 版改了什么
8: 
9: - 第 3、4、11 项：盲终拟合真实运行三个系统都 SUCCESS [C03]，封存摘要已推送 [C04]，凭据已汇编 [C05]。[N01]
10: - 第 5 项：MTR 两次推送已在新克隆上核 [C05]；GitHub 收到时刻负责人裁定不需要，记提交时刻 [C06]。[N01]
11: - 第 8 项：大小已按 12-06 实测定稿 [C07]。[N01]
12: - 第 13 项：批准记录草稿已写，与本表同目录（`APPROVAL_RECORD_7B_DRAFT.md`），由草稿绑定本表。[N01]
13: 
14: ## 1 现状
15: 
16: | 项 | 内容（登记原文简述） | 状态 | 绑定的原件 |
17: |---|---|---|---|
18: | 1 | 登记冻结版本、摘要与修订日志 | 齐 | v1.0 冻结件 [C09]；v1.1 版本页 [C10]；v1.1 位移份额补充 [C11] |
19: | 2 | D2 的执行及审定记录 | 齐 | 把关记录 [C12]；负责人 12-05 18:12 签字 [C13] |
20: | 3 | 两个入口的版本与摘要、两套 α、封存终拟合物、运行日志与门槛核对 | 齐 | 凭据汇编第 3 项 [C05]；CL984 把关 [C03]；CL995 把关 [C04] |
21: | 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 | 齐 | 凭据汇编第 4 项 [C05] |
22: | 5 | checkpoint 摘要、第三模型与 Wayformer 复现方案的锁定回执、WOMD 第三种子状态 | 齐 | 回执汇编 [C14]；MTR 两次推送的新克隆核对见凭据汇编第 5 项 [C05] |
23: | 6 | 启封前须补办的登记 | 齐 | 没有须补办的登记 [C14] |
24: | 7 | 暴露设计版本与摘要、第一二层完成及 T3 终局回执 | 齐 | 回执汇编 [C14]；CL967 [C15] |
25: | 8 | 账本保留项目及预算 | 齐 | 定稿 [C07] |
26: | 9 | 四项绑定、换机处置、写入器摘要、机器标识、输入清单摘要 | 部分 | 第 4 版 [C16]；输入清单摘要在批准后的受保护构建里产生，随第 11 项记录追加 |
27: | 10 | 日级带薄调用层版本与摘要、分析代码摘要、合成端到端凭据 | 齐 | CL965 第二阶段 [C17]；位移份额模块 [C18][C19] |
28: | 11 | 封存次序的记录 | 批准时出具前段；批准后追加 | 凭据汇编第 11 项 [C05] |
29: | 12 | 7b 批准前未读、未列 confirmation 数据或结果的声明 | 批准时 | 声明草稿在回执汇编里 [C14] |
30: | 13 | 载明批准人、时间及摘要集合的批准记录 | 批准时 | 草稿与本表同目录，草稿绑定本表 [N01] |
31: 
32: 计数：齐 10 项（第 1 至 8、10 项）；部分 1 项（第 9 项）；第 11 项批准时只有前段；批准时出具 2 项（第 12、13 项）。[N01]
33: 
34: ## 2 下一步
35: 
36: GPT 侧跨家族终审本包 → 我处理必须改的项 → 负责人签批准记录与第 12 项声明。[N02]
37: 
38: ```claims
39: C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\STATUS_7B_CREDENTIALS_20261206_v2.md | 48aebfb865619f7a81769bc49612bbcf4476b56ed77744ef222884c3c4bec92d
40: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
41: C03 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
42: C04 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
43: C05 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
44: C06 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2202.txt | 2 | contains "也没必要知道具体的推送时刻"
45: C07 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
46: C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
47: C10 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
48: C11 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
49: C12 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
50: C13 | line | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1812.txt | 7 | contains "负责人：签字"
51: C14 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
52: C15 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
53: C16 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
54: C17 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
55: C18 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
56: C19 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
57: N01 | nocode | status, bound originals and changes since version 2
58: N02 | nocode | my arrangement
59: ```

======== FILE T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT.md | sha256 24e144eeafcda5546c725efd7036e2a5f9a7042e28ec4c1fd4aaa3a9c8de822b | lines 1-58 of 58 | package: approval record draft ========
1: # 7b 批准记录（草稿，待跨家族终审后由负责人签）
2: 
3: Tier 3 - 签错的代价是留出集按错的摘要集合或错的次序启封；恢复途径：签署之前按本件所列原件重核，签署之后不可收回。
4: Action: none
5: 写于 2026-12-06 22:09，会话「留出线7b」。登记第 13 项要求批准记录载明批准人、时间及确切摘要集合 [C01]；独立冻结与文件命名都不构成启封批准 [C02]。本件是草稿，签署前不构成批准。[N01]
6: 
7: ## 1 批准人与时间
8: 
9: 批准人：负责人。时间：签署时由负责人写明（UTC+08:00）。[N01]
10: 
11: ## 2 摘要集合
12: 
13: - 登记 v1.0 冻结件 [C03]；v1.1 版本页 [C04]；v1.1 位移份额补充 [C05]。[N01]
14: - 凭据现状表第 3 版 [C06]，它绑定 13 项凭据的全部原件。[N01]
15: - 其中直接决定读取的几项，另列于此：盲终拟合入口可执行清单 8bc12a07… [C07]；无标签套用入口第一阶段清单 [C08]；三份封存交接物的 SHA-256：22650936…、49459486…、90ef12f6…（写在三张回执里）[C09][C10][C11]；封存摘要的推送提交 e552bae0…，提交时刻 2026-12-06T21:20:48+08:00 [C12]；第 8 项定稿 [C13]；第 3、4、5、11 项汇编 [C14]。[N01]
16: 
17: ## 3 批准的范围
18: 
19: 批准按登记第 11 项的次序启封留出集：受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C15]。每一步另发派发、另行把关；唯一一次连接标签之前，标签前封存包的摘要先推送 [C16]。[N02]
20: 
21: 不在本批准内：改动登记或其冻结定义；第二次连接标签；披露封存的选择表（另须授权）[C17]；任何删除（按第 8 项第 3 节另行裁定）[C13]。[N02]
22: 
23: ## 4 批准时尚缺、随后追加的两处
24: 
25: - 第 9 项的输入清单摘要：在受保护构建里产生，产生后追加 [C06]。[N02]
26: - 第 11 项批准之后的各步：每完成一步追加完成时刻、产物摘要与推送提交号 [C14]。[N02]
27: 
28: ## 5 第 12 项声明（与本记录同时签）
29: 
30: 自留出第二轮登记冻结至本记录签署，本线及本线派发的执行会话没有读取、列出 confirmation 数据或结果，有一处例外：12-05 一次只读目录遍历在 243 的 10-22 试跑缓存下打印了 20 个录制目录名，没有打开其中任何文件；7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字 [C18]。12-06 之后本线的交付（CL977、CL982、CL984、CL995、CL996）只碰开发集与本机记录，没有新的例外 [C19]。[N01]
31: 
32: ## 6 签署
33: 
34: 负责人签字：＿＿＿＿　时间：＿＿＿＿
35: 
36: ```claims
37: C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 300 | contains "明载批准人、时间及确切摘要集合的批准记录"
38: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 302 | contains "独立冻结、文件命名均不构成启封批准"
39: C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
40: C04 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
41: C05 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
42: C06 | sha | T5\cl997_heldout7b_approval_package\STATUS_7B_CREDENTIALS_20261206_v3.md | 878d4b720d2073e93ad1290fe54202d14c35cc1e7375f697c8cbaf23fd671047
43: C07 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
44: C08 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
45: C09 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
46: C10 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
47: C11 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
48: C12 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
49: C13 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
50: C14 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
51: C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
52: C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
53: C17 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "读取后披露封存的选择表须另有授权"
54: C18 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
55: C19 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
56: N01 | nocode | approval record draft: approver, digest set and declaration, each bound by the claims listed
57: N02 | nocode | my proposal for the approval scope and the two later additions, for the owner to sign or change
58: ```

======== FILE T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | sha256 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee | lines 1-76 of 76 | package: items 3, 4, 5, 11 ========
1: # 7b 凭据第 3、4、5、11 项
2: 
3: Tier 3 - 写错的代价是 7b 批准绑错封存物或漏核一项；恢复途径：本件各行按所绑原件重核，封存物与推送提交可随时重取。本件不放行 7b，也不放行任何留出输入。
4: Action: none
5: 写于 2026-12-06 21:49，会话「留出线7b」。凭据清单原文在登记第 286 行起 [C01]。负责人 21:41 要求第 3、4、11 项引用 CL995 的提交整理成凭据，第 5 项用新克隆核 MTR 两次推送 [C02]。数值都从下列原件读出，我没有打开任何封存物。[N01]
6: 
7: ## 第 3 项：入口版本、两套 α、封存终拟合物、运行日志
8: 
9: | 内容 | 绑定的原件 | 结果 |
10: |---|---|---|
11: | 盲终拟合入口 | v5 冻结把关记录，可执行清单 8bc12a07… [C03] | 三张回执的代码清单摘要都等于它 [C04][C05][C06] |
12: | 无标签套用入口 | 第一阶段交付清单 [C07]；第二阶段交付 [C08] | 两阶段已验收，把关记录见第 9、10 项 |
13: | N6 与 S 分存的两套 α | 交接物里各臂单独存 α [C09] | 在封存物里，7b 前不读数值 |
14: | 封存终拟合物 | 三份交接物的 SHA-256：22650936…、49459486…、90ef12f6… [C04][C05][C06] | 回执、放行文件、绑定与签署已于提交 e552bae0… 推送，时刻 21:20:48（UTC+08:00）[C10]；新克隆逐行核过 [C11] |
15: | 运行日志只含 11.6 许可字段 | 11.6 的可读字段清单 [C12]；回执的字段由生成函数固定 [C13] | 回执只有：状态与退出码、代码、绑定、输入与 H5 的摘要、各折的车日、录制、窗口与可替换窗口数、P10 回退次数、非有限标志、m、交接物摘要、时刻。没有 U、增益、动作率、选出的参数或门槛 |
16: | 有定义的臂：数值门槛（含 +∞）与原网格号 | 写出前，worker 对交接物的确切字节逐数核对所选行的 τ（含正负无穷）、原网格号与行号 [C14][C15]；这个核对在落名之前 [C16][C17] | 三系统都 SUCCESS，所以三份交接物都通过了逐数核对；数值本身 7b 前不读，由套用入口在 7b 后载入 |
17: | N6-1se | m 字段逐数核对 [C18]；有定义时核 SE、τ、网格号与行号，未定义时核状态、原因、空 SE／τ／编号 [C19]；未定义不存所选动作率 [C20] | 三系统 m 都是 40 [C04][C05][C06]，N6-1se 有定义；未定义分支在 CL449 用替身钩子走过 [C21]，真实运行没走到 |
18: 
19: ## 第 4 项：已封存的 P_diff 参数及未读其 dev 输出的声明
20: 
21: - 封存：P_diff 的标准化参数、种子、更新数与网络状态写进交接物 [C22]，写出前逐数核对 [C23]，随第 3 项的三份交接物一起封存与推送 [C10]。[N01]
22: - 声明：P_diff 在盲终拟合里只训练，不调用预测、评估或嵌套拟合，不留损失记录 [C24]；回执里没有 P_diff 的任何输出 [C13]；三份交接物没有被任何人打开（执行方自述，服务器上未核）。本线没有读过 P_diff 的任何 dev 输出。[N01]
23: 
24: ## 第 5 项：补齐 MTR 两次推送的远端核对
25: 
26: 上一版回执里，这两次推送的远端状态写的是审查（4）的读数 [C25]。现在用 CL995 推送脚本在提交之后从远端新克隆的仓库核（我在本机用 git log 与 sha256sum 核） [C11]：[N01]
27: 
28: - 在新克隆的历史里，f21c9935 与 ef4f62c8 依次在 e552bae0 之前 [C26]。[N01]
29: - 候选稿与签字 A 的文件夹：5 行清单全部一致；其中签字 A 等于签字记录原件 52a2caa2… [C27]，候选稿是 291d9d0d…，签字 A 第 8 行签的正是这个摘要 [C28]。[N01]
30: - 签字 B 的文件夹：2 行清单全部一致；签字 B 等于本机原件 4736ff5a… [C29]，签字 B 也绑同一候选稿 [C30]。[N01]
31: - GitHub 收到这两次推送和 e552bae0 的时刻：由 CL996 从远端读，结果另记。[N01]
32: 
33: ## 第 11 项：封存次序的记录
34: 
35: 登记要求的次序是：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C31]。规格第 8 条列了接标签之前要封存的全部内容 [C32]。[N01]
36: 
37: - 7b 时能出具的部分：批准之前，盲终拟合的三份交接物已于 06:01:53Z、09:04:08Z、12:06:02Z 封存 [C04][C05][C06]，摘要随外部时间戳推送于提交 e552bae0… [C10]。留出集到批准前没有读、没有列 [C33]。[N01]
38: - 批准之后的各步：每完成一步，记下完成时刻、产物摘要与推送提交号，追加到本项。唯一一次接标签之前，封存包摘要先推送。这一段在 7b 批准时还不存在，所以本项在批准时只含上一条和这个承诺；批准记录（第 13 项）要写明这一点 [C31][C32]。
39: 
40: ```claims
41: C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
42: C02 | ruling | T5\cl996_heldout7b_item08_sizes\OWNER_MESSAGE_2026-12-06_2141.txt | 2 | contains "第 3、4、11 项引用 CL995 的提交 e552bae0… 整理成凭据；第 5 项用新克隆做 MTR 两次推送的远端核对"
43: C03 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
44: C04 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
45: C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
46: C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
47: C07 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
48: C08 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
49: C09 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 70 | contains "A[nm + '.alpha'] = f8(ch['alpha'])"
50: C10 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
51: C11 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
52: C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "可读日志仅含退出状态、代码和输入／输出 SHA-256、各折的车日／录制／窗口数、P10 回退到 P3 的次数、非有限标志及 m"
53: C13 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 81 | contains "fallbacks, nonfinite_flag, n6_1se_m, handoff_sha256, receipt_utc):"
54: C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 200 | contains "numeric tau (incl. +-inf) and original index, number for number"
55: C15 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 205 | contains "if got[nm + '.tau'][0].tobytes() != _fbits(ch['tau']) or int(got[nm + '.grid'][0]) != ch['grid']"
56: C16 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 339 | contains "digest = seal.verify(back, arrays, identity, res, pd)"
57: C17 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 346 | contains "os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin'"
58: C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 234 | contains "if int(got['n6_1se.m'][0]) != one['m']:"
59: C19 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 249 | contains "raise SealError('1se undefined record')"
60: C20 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 130 | contains "no selected rate is stored"
61: C21 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 370 | contains "force_1se_undefined"
62: C22 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 103 | contains "A['pdiff.mean'] = pd['std_mean']"
63: C23 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | 252 | contains "raise SealError('pdiff state')"
64: C24 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | 4 | contains "No call to train / fit_and_score / nested / final_policy / predict and no fit log"
65: C25 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
66: C26 | line | T5\cl995_push_blindfit_seals\verify\.git\refs\heads\main | 1 | contains "e552bae008d7974fd07dac318ab85fe31464300f"
67: C27 | sha | T5\cl995_push_blindfit_seals\verify\push_cl858_2026-12-06_mtr_nuplan_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
68: C28 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "SHA-256 291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
69: C29 | sha | T5\cl995_push_blindfit_seals\verify\push_cl858_2026-12-06_mtr_womd_signature_b\SIGNATURE_B_WOMD.md | 4736ff5a01541999178b98d6b0212f87e9f5d42d524908ffc3bb010093124f26
70: C30 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_B_WOMD.md | 21 | contains "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
71: C31 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
72: C32 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
73: C33 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
74: N01 | nocode | credential compilation; every value and code fact on these lines is bound by the claims listed
75: N02 | nocode | my arrangement for the post-approval part of item 11
76: ```

======== FILE T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | sha256 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5 | lines 1-71 of 71 | package: item 8 final ========
1: # 7b 凭据第 8 项（定稿）：留出集账本保留项目与预算
2: 
3: Tier 1 - 写错的代价是 7b 之后某个登记分析或读后证书要用的东西被删了，或盘不够；恢复途径：按本件所列原件重核；删除另有负责人规则。
4: Action: none
5: 写于 2026-12-06 22:06，会话「留出线7b」。本件替换草稿第 1 版 [C01]（已交，不改），只把草稿里标“7b 时实测”与“推算”的大小换成 12-06 的实测与按实测推出的上界，保留项目、位置、保留期限、读权限与删除规则都不变。登记把账本保留内容与预算留到 7b 定 [C02][C03]。本件不放行任何构建、读取或删除。[N01]
6: 
7: ## 0 推算口径
8: 
9: - 留出窗口至多 4,860 个：243 段录制 [C04]，每段至多 20 个锚点 [C05]。dev 窗口 2,915 个，dev 每系统动作 1,688,922 行 [C06][C07]。按窗口数放大的倍数是 4,860 / 2,915 ≈ 1.6672（Claude Science 计算）。[N02]
10: - dev 实测都是 12-06 21:52–21:56 的 `du -sb`，见 CL996 把关 [C08]。[N01]
11: 
12: ## 1 保留项目与大小
13: 
14: | # | 项目 | 机器与位置 | dev 实测 | 留出上界（推算） | 保留多久 | 谁能读 |
15: |---|---|---|---|---|---|---|
16: | 1 | 留出场景（转换后） | 243 `/mnt/disk1` [C09] | dev 场景目录 11,124,966,117 字节 [C10]；3 段录制的演练输出 224,799,773 字节 [C11] | 至多约 18.6 GB：按每段录制 18.21 GB，按每窗口 18.55 GB，取大者；在占用上限约 50 GB 之内 [C09] | 到 7b 全部结束，不删 [C12] | 受保护构建方 |
17: | 2 | 留出 H5 | 241 `/home`，不进 `/mnt/evo` [C13] | dev H5 23,079,347,573 字节 [C14]；55 个锚点的演练 H5 468,014,321 字节 [C15] | 至多约 41.4 GB：按演练每锚点 41.36 GB，按 dev 每窗口 38.48 GB，取大者 | 到读后证书是否要建定下、论文定稿为止 | 受保护构建方；决策进程无读权限 [C16] |
18: | 3 | 决策时缓存与 F0（无标签） | 241 `/home` | 缓存 2,357,324,640 字节、特征 1,503,751,696 字节 [C17][C18] | 至多约 6.5 GB（6.44 GB） | 同第 2 项 | 决策进程 |
19: | 4 | 三个系统的无标签动作账本 | 241 `/home` | 每系统 12,452,154,388 字节 [C19] | 每系统至多约 20.8 GB，三份至多约 62.3 GB | 同第 2 项 | 决策进程 |
20: | 5 | 盲终拟合封存物与回执 | 241 规范根 [C20] | — | 每系统交接物 236,889 字节（演练长度）[C21]；摘要已推送 [C22] | 永久；删除须负责人裁定 | 7b 后由套用入口读；人员不打开 |
21: | 6 | 标签前封存包（每系统），含规格第 8 条与 v1.1 位移份额清单 [C23][C24] | 241 `/home`，封存目录去读权限，摘要推送 | 无同类文件 | 三系统合计不超过 3 GB：按每动作行 8 个臂各 8 字节算是 0.54 GB，其余各项按窗口计，另留余量 | 永久；删除须负责人裁定 | 封存后不打开；接标签时由分析程序读 |
22: | 7 | 逐动作评分（原生 Top-1 ADE 与模态序号）[C25] | 241 `/home` 私有目录 | 无同类文件 | 每系统至多约 281.6 万行；三系统按每行 16 字节约 0.14 GB | 到读后证书用完、论文定稿为止 | 读后证书计算程序；不拷回本机 |
23: | 8 | 登记读数需要的逐窗、逐车日表 | 241 `/home` 私有目录 | 无同类文件 | 不超过 0.1 GB（4,860 窗 × 3 系统 × 200 列 × 8 字节为 0.023 GB） | 永久；删除须负责人裁定 | 登记分析程序；本机只收登记汇总 |
24: | 9 | 访问与封存记录 | PC 上 T5 与公开仓库 | — | KB 级 | 永久 | 公开或本线 |
25: 
26: 第 7 项只留原生 Top-1 ADE 与模态序号，不留逐帧与末帧误差，理由与风险同草稿 [C01]。[N02]
27: 
28: ## 2 预算（盘）
29: 
30: - 241 `/home`：第 2、3、4、6、7、8 项上界合计约 110.8 GB，可用 2,432,196,042,752 字节 [C26]，占 4.6%。全部放 `/home`，不占 `/mnt/evo`（可用 54,508,478,464 字节 [C27]，留给 AutoBot WOMD）。[N02]
31: - 243 `/mnt/disk1`：第 1 项约 18.6 GB，可用 3,505,644,904,448 字节 [C28]，占 0.53%；不超过占用上限约 50 GB [C09]。[N02]
32: - 时间预算不在本件，由 7b 运行派发按 dev 生产记录推算。[N02]
33: 
34: ## 3 删除
35: 
36: 不变：任何删除之前先确认有没有任务再用、以后会不会用 [C29]；第 5、6、8、9 项删除须负责人另行裁定；第 9 项草稿的批内删除规则 [C30] 不改。[N02]
37: 
38: ```claims
39: C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | 863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7
40: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
41: C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
42: C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "the 243 hash-selected recordings"
43: C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex before_cap.: 1?[68][07], .expected_selected.: 20 | exactly 2
44: C06 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 92 | contains "2,915 / 2,915"
45: C07 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 93 | contains "**1,688,922**"
46: C08 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
47: C09 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "同时占用上限约 50 GB"
48: C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 18 | contains "du -sb bytes 11124966117"
49: C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 21 | contains "out_h0_a; du -sb bytes 224799773"
50: C12 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 6 | contains "243 上转好的场景留到 7b 全部结束，不删：负责人“同意”"
51: C13 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 10 | contains "写到 /home，不进 /mnt/evo"
52: C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "du -sb bytes 23079347573"
53: C15 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321"
54: C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "It must have no read handle or filesystem permission to the source H5"
55: C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 20 | contains "du -sb bytes 2357324640"
56: C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 21 | contains "du -sb bytes 1503751696"
57: C19 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 22 | contains "du -sb bytes 12452154388"
58: C20 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
59: C21 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 125 | contains "8 个成功夹具的交接物长度都是 236,889 字节"
60: C22 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
61: C23 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
62: C24 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
63: C25 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "把逐动作评分列进去"
64: C26 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 45 | contains "2432196042752"
65: C27 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 48 | contains "54508478464"
66: C28 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 31 | contains "3505644904448"
67: C29 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
68: C30 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
69: N01 | nocode | scope and basis of the final item 8
70: N02 | nocode | my bounds and decisions, computed in a Claude Science cell from the measured values bound in the claims
71: ```

======== FILE T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | sha256 863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7 | lines 1-62 of 62 | item 8 draft (replaced by the final; reasons for row 7 kept there) ========
1: # 7b 凭据第 8 项（草稿第 1 版）：留出集账本保留项目与预算
2: 
3: Tier 1 - 写错的代价是 7b 之后某个登记分析或读后证书要用的东西被删了，或盘不够；恢复途径：本件只是草稿，定稿在 7b；删除另有负责人规则。
4: Action: none
5: 写于 2026-12-06 01:06，会话「留出线7b」。登记把账本保留内容与预算留到 7b 定 [C01][C02]。负责人 15:17 第 1 条要求把逐动作评分列进去 [C03]；v1.1 位移份额补充要求把它的标签前封存清单并入 7b 的账本保留内容 [C04]。删除前先确认这些数据有没有任务再用、以后会不会用（负责人 21:14 原话 [C05]）。本件不放行任何构建、读取或删除。[N01]
6: 
7: ## 1 保留项目
8: 
9: “大小”一列：有原件数字的写数字和出处；按 dev 同类文件推算的标“推算”；本机没有数字的写“7b 时实测”，由执行方在 7b 批准后、构建之前读 dev 同类文件的字节数（无标签元数据）填入定稿。[N01]
10: 
11: | # | 项目 | 何时产生 | 机器与位置 | 大小 | 保留多久 | 谁能读 |
12: |---|---|---|---|---|---|---|
13: | 1 | 留出场景（转换后） | 7b 后，243 转换 | 243 `/mnt/disk1`，同时占用上限约 50 GB [C06] | 7b 时实测 | 到 7b 全部结束，不删（负责人 21:52 第 3 条）[C07] | 受保护构建方 |
14: | 2 | 留出 H5 | 7b 后，241 写 | 241 `/home`，不进 `/mnt/evo` [C08] | 推算至多约 41.4 GB：55 个锚点的演练 H5 为 468,014,321 字节 [C09]；243 段录制 [C10]，每段至多取 20 个锚点 [C11]，即至多 4,860 个锚点 | 到读后证书是否要建定下、论文定稿为止 | 受保护构建方；决策进程无读权限 [C12] |
15: | 3 | 决策时缓存与 F0（无标签） | 7b 后 | 241 `/home` | 7b 时实测 | 同第 2 项（读后单行前向账本若要建，须用它）[C03] | 决策进程 |
16: | 4 | 三个系统的无标签动作账本（正式装批） | 7b 后 | 241 `/home` | 推算每系统至多约 20.1 GB、三份至多约 60.1 GB：CL449 报告记 dev 的 ledger 约 12 GB [C13]（原文未写明是否逐系统，按逐系统取上界），乘 4,860 / 2,915 | 同第 2 项 | 决策进程 |
17: | 5 | 盲终拟合封存物与回执 | 盲终拟合真实运行 | 241 规范根 `/home/thsxw/cl131/cl449_blindfit/real_fit/s<系统>` [C14] | 每系统交接物 236,889 字节（演练的封存物长度）[C15] | 永久；删除须负责人裁定 | 7b 后由套用入口读；人员不打开 |
18: | 6 | 标签前封存包（每系统） | 7b 后、唯一一次接标签之前 | 241 `/home`，封存目录去读权限，摘要推送 | 7b 时实测（远小于第 4 项） | 永久；删除须负责人裁定 | 封存后不打开；接标签时由分析程序读 [C05][N02] |
19: | 6a | 其中：规格第 6 节第 8 条所列各项 [C16] | 同上 | 同上 | 同上 | 同上 | 同上 |
20: | 6b | 其中：v1.1 位移份额清单 [C17]：S 所选动作的账本行号（未出手记 −1）、S 与 N6 的出手标志、逐窗 D′ 与 D″、两个分点、两个组的成员、σ′ π′ σ″ π″、第 5 节两个指标的逐窗取值、第 6 节安慰剂的随机种子与假组成员、第 6 节标签前核对结果 [C18] | 同上 | 同上 | 同上 | 同上 | 同上 |
21: | 7 | 逐动作评分（15:17 裁定） | 唯一一次接标签时，与正式账本一起打分 | 241 `/home` 私有目录 | 每个账本动作行一个原生 Top-1 ADE 与 Top-1 模态序号；行数等于第 4 项的动作行数，7b 时实测 | 到读后证书用完、论文定稿为止 | 读后证书计算程序；不拷回本机 [C03][N02] |
22: | 8 | 登记读数需要的逐窗、逐车日表 | 接标签时 | 241 `/home` 私有目录 | 7b 时实测 | 永久；删除须负责人裁定 | 登记分析程序；本机只收登记汇总 |
23: | 9 | 访问与封存记录（放行、回执、推送提交号、访问日志条目） | 各步 | PC 上 T5 与公开仓库 | KB 级 | 永久 | 公开或本线 |
24: 
25: 第 7 项我的决定：只留原生 Top-1 ADE 与模态序号，不留逐帧误差与末帧误差。理由：读后证书只需要每个动作在评分 30 帧上的 Top-1 损失；末帧误差是到单个真实点的距离，几条预测末点加距离可以定出真实末点，WOMD 线已因此撤回逐动作末帧误差（台账 12-05）[C19]。风险：若以后要按其他口径重算证书，须再申请一次标签访问。[N02]
26: 
27: ## 2 预算（盘）
28: 
29: - 241 `/home`：第 2、4 项推算上界合计约 101.5 GB，加第 3、6、7、8 项（7b 时实测）。执行方 12-05 15:38 读数 `/home` 可用 2.3T、`/mnt/evo` 可用 51G [C20]。我的决定：全部放 `/home`，不占 `/mnt/evo`（AutoBot WOMD 正式读取要用 evo 的余量）。[N02]
30: - 243 `/mnt/disk1`：场景按第 9 项草稿的占用上限约 50 GB [C06]。压缩包在已查范围内只有 243 上一份，按只有一份对待，不删 [C21]。[N02]
31: - 时间预算不在本件：前向与打分的耗时由执行方在 7b 时按 dev 生产记录推算，写进 7b 的运行派发。[N02]
32: 
33: ## 3 删除
34: 
35: 任何一项删除之前，按负责人 21:14 原话先确认有没有任务再用、以后会不会用 [C05]；第 5、6、8、9 项删除须负责人另行裁定。7b 前已有的删除规则（只删本批解开的数据库文件）见第 9 项草稿 [C22]，本件不改。[N02]
36: 
37: ```claims
38: C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "confirmation 账本的保留内容、预算及其余安排在 7b 定"
39: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
40: C03 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "把逐动作评分列进去"
41: C04 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
42: C05 | ruling | T5\cl968_heldout7b_cl965_supp01\OWNER_MESSAGE_2026-12-05_2114.txt | 3 | contains "删除之前请先确认这些数据是否有任务再用"
43: C06 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "同时占用上限约 50 GB"
44: C07 | line | T5\cl968_heldout7b_cl965_supp01\COORD_RELAY_2026-12-05_2152.txt | 6 | contains "243 上转好的场景留到 7b 全部结束，不删：负责人“同意”"
45: C08 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 10 | contains "写到 /home，不进 /mnt/evo"
46: C09 | line | T5\cl968_heldout7b_cl965_supp01\exec_h5pre\records\r24_241_console.txt | 165 | contains "BYTES 0.h5: SAME; size 468014321 / 468014321"
47: C10 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "the 243 hash-selected recordings"
48: C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex before_cap.: 1?[68][07], .expected_selected.: 20 | exactly 2
49: C12 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "It must have no read handle or filesystem permission to the source H5"
50: C13 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 137 | contains "12 GB 的 ledger 全在页缓存里"
51: C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 7 | contains "CANONICAL_ROOT = '/home/thsxw/cl131/cl449_blindfit/real_fit/s%d'"
52: C15 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 125 | contains "8 个成功夹具的交接物长度都是 236,889 字节"
53: C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
54: C17 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
55: C18 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "第 6 节安慰剂的随机种子与假组成员"
56: C19 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 4453 | contains "同场景三个不共线的预测末点加距离可定出真实末点"
57: C20 | line | T5\cl965_heldout7b_apply_entry\exec\REPORT_CL965.md | 20 | contains "`/mnt/evo` 可用 51G、`/home` 可用 2.3T"
58: C21 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 41 | contains "按 243 上只有一份对待"
59: C22 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
60: N01 | nocode | 本件的范围、依据与填写规则
61: N02 | nocode | 我的决定与推算，依据在句中所绑原件；推算值不是实测
62: ```

======== FILE T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | sha256 cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467 | lines 1-95 of 95 | package: receipts for items 5, 6, 7, 12 ========
1: # 7b 凭据第 5、6、7、12 项回执汇编（草稿第 1 版）
2: 
3: Tier 1 - 写错的代价是 7b 批准时绑错工件或漏核一项；恢复途径：按各行所绑原件重核。本件不放行 7b，第 12 项的声明要在批准时由负责人签。
4: Action: none
5: 写于 2026-12-06 01:07，会话「留出线7b」，依据负责人 00:42 的指示 [C01] 与登记第 292、293、294、299 行的原文 [C02][C03][C04][C05]。另一条线的状态都绑那条线最新的交付、把关或推送记录；只见于台账的写明是台账所记。[N01]
6: 
7: ## 第 5 项：checkpoint 摘要、第三模型与 Wayformer 次要复现方案的锁定回执、WOMD 第三种子状态
8: 
9: | 内容 | 绑定的原件 | 时间 |
10: |---|---|---|
11: | 三颗 checkpoint 摘要 | 20261006 为 84e51bcd… [C06]，20261007 为 e5faf007… [C07]，20261008 为 2fc343be… [C08]（盲终拟合入口的固定身份表）；规格第 1 节与冻结暴露设计第 208 行写的是同一个 20261006 摘要 [C09][C10] | 冻结于各自设计 |
12: | 第三模型为 MTR | 负责人 11-27 20:29 原话，台账快照所记 [C11] | 11-27 |
13: | Wayformer nuPlan 次要复现计划 v1.0 | 第 57 次推送，HEAD 277c9aaa…，计划自此冻结（台账快照所记，当时已核）[C12] | 提交时间 14:31:31（台账所记） |
14: | Wayformer 修订 01 | 第 60 次推送（台账所记，来源是当时的交接，本线没有打开推送报告）[C13] | 11-25 20:26 |
15: | Wayformer 修订 02 r8、修订 03 r10，MTR 设计页 r10 | 推送提交 ff728a31… [C14]；MTR 设计页 r10_r7 字节 [C15] | 11-30 02:48:07 |
16: | Wayformer 修订 04 r5 | 推送提交 ad45acda…，新克隆 6/6 相符（台账所记，当时已核）[C16] | 11-30 18:49:10 |
17: | MTR 复现登记 v2 签字 A（nuPlan） | 签字记录 [C17][C18] | 12-03 |
18: | MTR 复现登记 v2 推送：候选稿与签字 A | 提交 f21c9935…，00:27:00 提交、00:27:20 远端确认（「Wayformer 装批修订审查（4）」读数，统筹未核远端）[C19] | 12-06 00:27 |
19: | MTR 复现登记 v2 推送：签字 B（WOMD） | 提交 ef4f62c8…（审查（4）读数，远端未核）[C20]；推送时刻见 [C42] | 12-06 00:31:48 |
20: | WOMD 第三种子 | 冻结暴露设计第 245 行：负责人告知 11-20 10:45:36 完训，执行方须核结束记录 [C21] | 11-20 |
21: 
22: 锁定先后：上表各推送都早于任何留出集读取；留出集到 7b 批准前不读 [C22]。AutoBot 的留出集结果在 7b 之后才产生，所以“在揭盲前锁定”这一条，按上表时间满足。MTR 两次推送的远端状态是审查（4）的读数，7b 汇编定稿时由执行方在新克隆上核一次。[N02]
23: 
24: ## 第 6 项：启封前须补办的登记
25: 
26: - 次要的非自车分析：阶段 2 修订要求启封前另行补登记 [C23]；已冻结的非自车登记只在 dev 上做、不触碰 confirmation [C24]。留出读取不含非自车量，所以不需要补办。若负责人要在留出集上也读非自车，须另立登记。[N02]
27: - 单行前向账本：负责人 15:17 第 1 条，7b 之前不建，不为它另立登记补充 [C25]；读后若带端贴近判读线再建，用第 8 项保留的逐动作评分算证书 [C25]。[N02]
28: - 结论：启封前没有须补办的登记。Wayformer 的 WOMD 部分以后单独登记（11-21 00:49 第 3 条）[C26]，不属于 nuPlan 留出集。[N02]
29: 
30: ## 第 7 项：暴露设计、第一二层完成与 T3 终局、第三层跳过
31: 
32: | 内容 | 绑定的原件 |
33: |---|---|
34: | 冻结暴露设计 | bbafc814… [C27] |
35: | 设计修订 01 r5 | 2d9ffe7d… [C28] |
36: | 训练正对照 FAIL 的裁定 r5 | 61b5f3c3… [C29] |
37: | 负责人对修订 r5 与裁定 r5 的确认记录 | e292b86c…，确认范围在第 25 行 [C30][C31] |
38: | 两对终局（第二对即 T3 追加的一对） | 终局汇总 69afbf48… [C32]；复核 d5da8c27… [C33] |
39: | tight/wide 普查与剔窗 | 复核记录 7bde8917…，第 9 行“本项可以计为完成” [C34] |
40: | 暴露线的完成记录 | 12-05 13:41:47 的补记（台账快照所记）[C35] |
41: | 逐项对上（七编号、26 车日、3 个未认证日、已知城市敏感性、第三层跳过） | CL967 核对记录 8f8c0229…，Claude Science 从终局汇总与逐车日表计算 [C36] |
42: | 第三层记跳过 | 冻结设计第 57 行 [C37] |
43: 
44: 第 7 项状态：回执齐。论文怎么写暴露结果，负责人已定不在本线 [C38]，本回执不写读法。[N02]
45: 
46: ## 第 12 项：7b 批准前未读、未列 confirmation 数据或结果的声明（批准时签）
47: 
48: 声明草稿：自留出第二轮登记冻结至 7b 批准，本线及本线派发的执行会话没有读取、列出 confirmation 数据或结果，有一处例外如下。2026-12-05，「留出H5前提」的一次只读目录遍历在 243 的 10-22 试跑缓存 `data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制目录名，没有打开其中任何文件，名字的归属没有查 [C39][C40]。原始输出原样保留，任何会话不再打开该文件第 317 至 361 行 [C41]。7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字 [C40]。[N02]
49: 
50: ```claims
51: C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\OWNER_INSTRUCTION_2026-12-06_0042_EXCERPT.txt | 66d2ce7efc2154912b12454856b8e9ba8d75b5bf305c898085f96b1870007685
52: C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 292 | contains "在 AutoBot 的 confirmation 结果揭盲前锁定的回执"
53: C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 293 | contains "启封前须补办的登记"
54: C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "第一、二层完成及 T3 终局回执"
55: C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 299 | contains "7b 批准前未读、未列 confirmation 数据或结果的声明"
56: C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 22 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
57: C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 27 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
58: C08 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 32 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
59: C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 11 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
60: C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 208 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
61: C11 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 1698 | contains "AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训"
62: C12 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 425 | contains "Wayformer nuPlan 次要复现计划 v1.0 自此冻结"
63: C13 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 1592 | contains "Wayformer 计划修订 01（R4 并列置换对照、S3/S4）11-25 20:26 推送 60"
64: C14 | line | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 28 | contains "ff728a31b4eb5a93b7e6868827708f7447ee69b7"
65: C15 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
66: C16 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 3540 | contains "提交 ad45acda…（18:49:10）"
67: C17 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
68: C18 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "The owner signs nuPlan §8.6"
69: C19 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5524 | contains "提交 f21c99350255f7a7787eb1fe9e5cd2c6b70f751b，00:27:00 提交、00:27:20 远端确认"
70: C20 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5532 | contains "MTR 登记 v2 签字 B 补推（ef4f62c8…）"
71: C21 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 245 | contains "2026-11-20 10:45:36（UTC+08:00）** 完训；执行方仍须核结束记录"
72: C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
73: C23 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 428 | contains "启封前另行补登记"
74: C24 | line | T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md | 11 | contains "不触碰 confirmation 或 sealed，只在 dev 上做"
75: C25 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "单行前向账本：7b 之前不建，不进关键路径，也不为它另立登记补充"
76: C26 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 24 | contains "WOMD 以后单独登记"
77: C27 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
78: C28 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
79: C29 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
80: C30 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
81: C31 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | 25 | contains "确认范围：S3 纳入"
82: C32 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
83: C33 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
84: C34 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 9 | contains "本项可以计为完成"
85: C35 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 5030 | contains "CL417 tight/wide 结果补记"
86: C36 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
87: C37 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 57 | contains "记定第三层为“跳过：可选层未启用”"
88: C38 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 4 | contains "不出修订，不在你这条线"
89: C39 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 9 | contains "第 2 轮的目录遍历在 `data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制名"
90: C40 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 11 | contains "7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字"
91: C41 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 10 | contains "任何会话都不再打开该文件第 317 至 361 行"
92: C42 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5536 | contains "签字 B 推送 00:31:48"
93: N01 | nocode | 汇编的范围与绑定规则
94: N02 | nocode | 各项的结论与声明草稿；依据在句中所绑原件
95: ```

======== FILE T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | sha256 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87 | lines 1-343 of 343 | governing: held-out round-2 registration v1.0 (11.6 at 219-226; 11.14 at 286-302) ========
1: # nuPlan 留出录制第二轮登记 v1.0（冻结版）
2: 
3: **冻结于 2026-11-20 16:36（UTC+08:00）**，依据用户 16:35 的裁定（`cl413_rulings_1635_freeze_heldout\RULINGS_2026-11-20_1635_heldout_freeze.md`）。正文与草稿 v0.7（`a8addbb9713b172d7b0bf30fbc5879c1f1386a7f67509a05039175424318bf69`）相同，只有一处改动：本标题与本段。固定英文已由用户在同一裁定中逐字确认，确认所据的摘录为 `cl412_gate_heldout_v0_7_cl286_revision03\ENGLISH_FOR_VERBATIM_CONFIRMATION_v0_7.md`（`e232cb0c6e7083533f11c73631215526e25cf8952b378a98c33032f7a6887837`）；正文中“待用户逐字确认”“冻结时逐字确认”与 0.1 的“冻结尚待完成”记录的是起草时的状态。本冻结不构成 7b 批准；7b 批准、暴露设计的版本与 SHA-256 及其余凭据仍按第 9 节办。
4: 
5: ## 0. 状态、定位与版本沿革
6: 
7: **0.1　草稿状态**　本稿为 nuPlan 第二轮留出录制登记 v0.7，写于已看过第一轮 CL231 及 CL243–CL290 全部 dev 结果之后。v0.6 经确认复核，提出两项 MUST 和一项 SHOULD，本版均已落实。待审查方核对差异后，由负责人决定冻结。冻结尚待完成；本稿不构成 7b 批准。 〔定义：DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440〕〔裁定：11-19 21:15 记录第 2 条〕
8: 
9: **0.2　选择与裁定时间**　同一批 dev 天上，N6 是六个一次前向变体 N1–N6 中收益最高者（M1 是 CL290 后加的对照），S(F0) 是三个特征版本中收益最高者。选对照的规则在 CL259 结果前已留档；把 N6 提到主终点则在 CL259、CL290 结果后，于 11 月 18 日 21:52 裁定。11 月 19 日 13:04 要求重问，15:46 经第 26 轮第 3 问重新裁定。两侧选择对差值的净偏差未知。 〔定义：response_fable52/RESPONSE_ROUND26.md:25〕〔裁定：11-18 21:52 记录末段（第 19 行，选对照规则的留档时间）；11-19 13:04 记录第 1 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；cl259_run.py:11；cl259_core.py:29；DESIGN_CL290_v0_1.md:59〕
10: 
11: **0.3　v0.1 的沿革**　未冻结的 v0.1 曾列 R2-A 至 R2-E，在 dev 取嵌套 U 最大的挑战者，相同取前向数较少者。原主量为挑战者相对原生的三系统总收益与 Δ 的比较，原次量为挑战者 − G_direct；即使阳性对照未过也带去读一次。选择器族、挑战者规则及上述主次角色均作废。只读一次、dev 阴性仍带入、三个既有参照与暴露前置条件由现行条款承接。 〔定义：ROUND2_POLICY_FAMILY_REGISTRATION_v0_1_DRAFT.md:48–55；response_fable52/RESPONSE_ROUND26.md:37〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕
12: 
13: **0.4　CL290 的事先去留规则与结果**　原定保留 N6，仅在 E2（T1 − N6）带下端 > 0 时换用 T1；E1〔T2 减 T1 与 N6 中三系统点增量较大者，并列取 N6〕为甲、乙、戊才带 T2。实际 E1 = T2 − T1 与 E2 均为丁。第 21 轮 Codex 主张 E1 领先并带 T1、T2，Fable 主张 N6 领先；用户采纳后者，前者违背 E1 为丙或丁时不带 T2 的预定规则。留出集保留 C-med、N6、S，排除 T1、T2 与偏移库。 〔定义：DESIGN_CL290_v0_1.md:83；REPORT_CL290_PART1.md:44–45〕〔裁定：11-18 21:52 记录第 2、4 条〕
14: 
15: **0.5　事后设计标记**　第 27 轮新增的参照、分层和条件分析，全部标为“看过 dev 收益之后设计的次要描述”。11 月 18 日 21:52 关闭选择与一次前向修正在 nuPlan dev 上的新实验；第 27 轮的 P_diff 例外限于 6.1–6.2。 〔裁定：11-19 21:15 记录第 2 条；11-18 21:52 记录第 1 条〕
16: 
17: ## 1. 总体、数据边界与解封顺序
18: 
19: **1.1　分析总体与切分**　留出单位为录制。总体为至少有一个合格评估窗口的 confirmation 录制。保留冻结 ego 资格函数与其 future_scoring_mask；评分还要求 +0.1 至 +3.0 秒的 30 帧（协议第 21–50 帧）全部有效，并逐键逐位与 H5 掩码相符。先报告候选覆盖，单列部分有效窗的排除数，再计算有效日、动作名额和分层切点。any 与 all 两判据一致只在 2,915 个 dev 锚点上核实。〔复审 #1；CL86 批准记录:29〕切分报告第 33、39–40 行记载，confirmation 有 243 个录制、243 个车日（资格过滤前），每个车日恰有一个录制。确认侧另有 631 个未被哈希选中的录制，不在 confirmation 中。27 个车辆 ID 中 26 个在预测器训练集、14 个在 dev；86 个日期中 44 个在训练集、29 个在 dev；合格日数未知。沿用 v2 的录制选择及同车日分组。车辆 ID 与日期的重叠计数据第 27 轮材料包第 27 行及暴露设计〈事实与分析域〉。 〔定义：PACKET_ROUND27.md:27；EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈事实与分析域〉，版本与 SHA-256 由 7b 绑定；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–238；SPLIT_REGISTRATION_V2_REPORT.md:33,39–40（录制与车日计数）、49–50（切分规则）；ERRATUM_03_heldout_one_recording_per_day.md:12–17〕
20: 
21: **1.2　配对与权重**　J 是最高概率轨迹在 +0.1 至 +3.0 秒各评分时刻的平均欧氏位移误差。A − B 表示 A 比 B 的观测收益，即同窗 J(B) − J(A)，正数表示误差下降，单位 mm。先按系统配对，录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权，再取三个系统的算术平均。留出集每个车日只有一个录制，日内录制等权在此处是平凡的。在全体合格分母上，已登记的弃权或无合法动作在该臂相对有限 C-med 的增量记 0。策略之间的差仍由两臂各自误差计算；必需误差非有限时按 2.1 处置，不能当作弃权或删窗；整日没有合格窗口则记 NA 并报告日数，分母为有效日数。 REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md A0、A13，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。 〔定义：PACKET_ROUND27.md:11–13；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:71；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:78–83；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–237；response_fable52/RESPONSE_ROUND26.md:34；SPLIT_REGISTRATION_V2_REPORT.md:33,39–40；ERRATUM_03_heldout_one_recording_per_day.md:17〕
22: 
23: **1.3　估计对象与适用范围**　论文主句先报 A，即留出集上至少有一个通过 1.1 全帧评分资格的窗口的车日的实现均值。条件对象 B 固定预测器、已拟合策略及车辆、日期、城市构成，在观察到的合格日集合上，考虑各日重复采得场景时的期望收益，再按日等权。日间残差独立性无法验证。论文摘要、表题及局限性均限定于留出录制，不外推到新车辆、日期或城市。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:234–239；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:248〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:234、237–238〕
24: 
25: **1.4　操作性参照 Δ**　Δ = 3.185 mm（论文展示值）。冻结计算取三个系统 dev 原生 S0 的日等权 Top-1 ADE 均值的 1%，在查看策略收益前固定，比较沿用全精度 3.1852250056378315 mm。 POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md 第 4 节相关点值规则，SHA-256 `68e134b9880cf4da4bcd5ef12dd8fd5c95231022673e5e39feb64009de5493bc`。 〔定义：PACKET_ROUND27.md:13；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:409；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:409〕
26: 
27: **1.5　数据边界与先后**　dev 暴露工作须先完成，7b 获批前不读取、不列出 confirmation 数据或结果；此次起草亦不打开切分清单。sealed 始终禁读禁列。获批后按 11.21 在受保护的写入与资格环节构建 H5、独立对键并核对评分掩码，之后才做无标签前向及账本。动作进程只接收获准的决策时输入、安全键与资格标志，不能读取写入器物化的未来轨迹、目标、误差或评分标签；用冻结参数生成策略动作和 P_diff 分数，连同参照选择、P_diff 切点与归格、各系统 M2 供体映射及各自 SHA-256、跨系统共同窗口／动作身份核查、各车日暴露标志、两尺度历史命中键及标签前计数一并封存；之后才接入标签，只读一次。留出集不用于拟合、调参或选策略。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-17 00:31 记录第 3 条；11-19 21:26 记录第 4 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:420–444；F29:555–566〕
28: 
29: **1.6　各输出的有限掩码、分母与失败处置**　下表中的“全集”为 1.1 的评分合格全集。“三级权重”依 1.2 在所列支持上逐层取等权。所有受限表均列实际窗口、录制与车日数；三系统均值须三个组成量均可用。带按 4.2 登记的范围给出。〔复审 #1、#3、#5、#10–15；把关记录:21–35〕
30: 
31: | 输出 | 有限掩码与分母 | 缺失、不可计算或抑制时的报告 |
32: |---|---|---|
33: | 总体与覆盖 | 候选键、H5 键及评分掩码依 11.21 对账；评分分母仅含 30 帧全有效的合格窗 | 单列候选、部分有效剔除、合格、可替换窗及无合格窗日；空日 NA |
34: | 全集配对收益、参照与分配差别、O3 配对收益、O11 原生总收益 | 固定全集，按所需两臂同窗有限误差作差、三级等权；登记的弃权对有限基线保留零动作增量。N6 − C-med、S − N6、S − C-med，O12 两项，§6.8 五项及 O20 两项各登记双带。O3 的 N6 − C-med 沿用上述双带，N6-1se − C-med 与 N6-1se − N6 只列点值；O11 三项只报点值与计数 | 缺全集必需误差依 2.1。仅缺额的 W 策略／匹配层级对照与依赖该对照的分配差别不可用。S − A-S 在 S 自己的出手窗均匀平均合法动作，不依赖 W 匹配。N6-1se 未定义时依 11.3 |
35: | θ1–θ4（各系统及三系统均值，mm） | θ1 为 P_del 的 U；θ2 为 P_del 出手指示乘以所选删除收益与 14 槽删除收益均值之差；θ3、θ4 分别为 G_direct 的 F_excess、F。登记的弃权按 Policy 记零贡献。录制内平均窗，车日内平均录制，再将日贡献之和除以有效日数 n_eff；日级带用 B≡1 | 整日无合格窗记 NA 并计数。出手分量所必需的损失非有限按 2.1，受影响量及依赖均值 NA 并列原因；双带依 4.2–4.5 |
36: | 历史比率与份额（描述点值） | 替换策略兑现比 U/H̄、P_del 兑现比 U_Pdel/H̄^del 各取同域均值之比；集中度用指定前列正贡献和除以全部正贡献和；正收益日、编号、日期份额各按相应有效单位计 | 各按登记分母计算，分母为零记 NA、计数，不填零。见 Policy 第 3、6 项及 Stage 2 A13 |
37: | 其余历史描述量 | Stage 2 按城市、连通块、日期分层，日中位数、截尾均值、影响最大的 5 日、窗数分布及窗等权均值各循 A13；Policy 的 U、其余适用分量、regret、条件均值、分位数及留一范围各用原登记支持与聚合 | 适用的标量日均值仅按原登记配日级带；分层、相关、分位数、留一范围等只报点值。受限支持为空依原量记 NA 并报支持，零扩展量仍照冻结定义。见 Stage 2:240–247、259–263，Policy:175–188 |
38: | 全集原始及日等权动作率（含 O3 两臂） | 原始率为出手数／该臂全部评估窗数；日等权率为同一支持上动作指示的三级均值 | 空分母 NA；有评估窗且无出手则为 0；未定义臂依 11.3 |
39: | 匹配分歧率、两参照共有出手比例 | 同系统同策略，分别以策略出手数、两参照相等的匹配数为分母；分子分别为策略出手但参照未选数、两参照出手交集数 | 零名额选空，零分母 NA；有缺口的匹配依 6.3。见 6.6、11.20 |
40: | O3 选择诊断 | 用 m 个有内层评估窗的 dev 日估 SE；按系统列 (N6, N6-1se) 原网格号，均值行按种子顺序并列三对 | m < 2 封存 N6-1se 未定义状态、m 和原因，SE、τ、编号为空，不记所选动作率。合法选中的 +∞ 保留原编号 |
41: | O16 去门动作诊断 | 四类互斥计数总和为合格可替换窗数 N，各报计数／N 与日等权指示均值；另列非空桶数、条件零率③／(③+④)，以及同一 N 上 S 最佳分数的有限性检查失败数 | N 或条件分母为零，相应率 NA；正分母零事件记 0。仅 W 排序池另需 P_diff 有限 |
42: | M2 供体分配诊断 | 按系统以封存的原索引映射计无供体数（其中单列受体速度无效数）、不同已分配供体数及单一供体最大分配次数；含过门前的所有分配 | 无分配时不同供体数与最大使用次数均记 0；无供体受体弃权，按 11.19 计零增量 |
43: | O4 切点、O5／O13 两张难度表及边际 | 合格可替换窗上逐系统分别用有限 P_diff、有限原生 J 定切点；B1 种子对的平均 J 切点先取两侧 J 均有限者，再按 7.1 检查 H、L。两张难度表按各自五分位 × 有效 L 档归格，L=0 排除并计数。每一格内量再按自身必需字段取有限支持，原始动作率用该支持的窗数，其余依 11.13 | 非有限分层量只报告不可用计数；分别报盲封 P_diff 成员及连接后实际可用、排除数，J 在唯一连接后计算。每量、每格及各预定边际独立按实际 30 窗且 5 日显示，空支持 NA，其余不足只列计数，不并格 |
44: | O8 速度三档 | 从全部合格窗起，包括 L=0 与弃权窗；有限速度按 11.8 入档，各量再限自身所需字段。原始动作率为档内出手数／实际评估窗数，日等权动作率为同支持三级指示均值 | 缺速度单列计数，各量按实际 30 窗且 5 日显示。对 M2 该窗依 11.19 记无供体，对独立必需的输入故障依 2.1 |
45: | O10 P_diff 排序相关 | 逐系统将盲封的分数有限可替换窗与该系统 J 有限窗相交，窗口等权、平均秩，先算各自 Spearman，再取三个系数的算术均值 | 分列盲封与连接后支持及两项剔除数；有效对不足两个或任一变量常量则 NA；实际 30 窗且 5 日才显示 |
46: | B1 调整值及 O17 同支持未调整参照 | 逐种子对取两侧 H、J 及共同 L、速度均有限的配对窗；调整值按 11.7 留列回归，未调整值在同窗取平均秩 Spearman，dev 历史值另栏 | 调整需 n ≥ p+2 且响应非常量、残差方差为正；未调整在 H 常量时 NA；两栏各判，留出栏按实际 30 窗且 5 日显示 |
47: | B1 分格加权相关 | 7.1 的种子对平均 J × L 格内取两侧 H、J 与 L 均有限的配对窗，格内平均秩 Spearman，以可用格的实际窗数加权 | 每格只需 30 窗；窗不足或 H 为常量的格权重零，报剔除格与窗数；无贡献格则 NA |
48: | B2 加权 AUC | 各系统／臂／分数各取可替换窗中动作已知且该分数有限的支持；三级权重，出手／弃权成对按权重积计，平分计半；分母为两类总权重之积 | 一类权重为零即 NA，列支持与剔除数；无 30 窗／5 日显示门槛 |
49: | B3 两种边际相关 | 逐种子分别取有限 (H,J)、(H,L) 配对可替换窗，各在自己的支持上窗口等权取平均秩 Spearman | 有效对不足两个或任一变量常量即 NA，列每项有效窗数；无 30 窗／5 日显示门槛 |
50: | O18 四指标各自的边际点值、侧间差 | 按该指标的已知车日状态分侧，逐系统、逐量在侧内所需的有限支持上三级等权；未知状态单列，各侧列唯一窗、录制、日、编号、日期及城市构成 | 空侧 NA；各侧实际 30 窗且 5 日才显示。两侧都可显示且各有至少两个该指标的不同单位才报差，单单位侧按 11.18 标记 |
51: | O18 联合支持 | 每车日仅入一个四指标格，逐分量保留未知；各格数唯一窗、录制、车日、编号及日期 | 仅计数；边际状态未知不抹去其他分量 |
52: | Q9 两档历史命中剔除 | 各档对三系统共用同一核实命中窗集合，剔除后重算 J、H、N6 − C-med、S − N6 的三级权重与覆盖；不可判定单列 | 空录制退出，无余窗日 NA；按各量剔除后实际 30 窗且 5 日显示，只报点值与计数 |
53: 
54: 仅在配带的标量均值具有登记的共同支持时，三系统才先按同日合成贡献，再对日序列作带。系统各自出手域的 Policy 条件均值各系统依冻结规定配带，三系统算术均值只报点。O10 先算每系统的窗口相关再平均；O13 对同名格的系统点值取算术均值，成员可异。原始率各依本行计数口径。三系统须三项均可用，任一 NA 则均值 NA，组成点受抑制则不显示均值。不得平均带端点、另取交集补救或只平均可用系统。带的可用性与报告分支见 4.2–4.5、11.15。〔解决核对:74–80；Policy 补充 01:13–17〕
55: 
56: ## 2. 冻结的策略与参照
57: 
58: **2.1　C-med（P10）**　在训练侧可替换窗口内按自车速度十分位，以窗口等权取有符号原生误差轨迹逐时刻、逐坐标的中位数；所有可评分窗口从 S0 预测减去所在层的修正，P10 空层回退至相同训练集的 P3 速度层。若 P3 也无成员，stratum_median 返回 None，直接赋给默认 float64 校准数组的 (30,2) 切片，得到全 NaN。该处分支只累计 P10 回退次数，没有第二级回退或显式停止。这是旧 dev 实现的静态行为。按 11:36 第 1 条，两级桶都空即停下报告，不让 NaN 进入均值。只为 W 匹配所需的 P_diff 缺失，先从对应池排除，缺额依 6.3；去门投影不可用依 11.16 强制弃权并计数，S 最佳分数非有限则该窗无可用 S 动作、计有限性检查失败并退出 W-S 池。M2 的供受体有限性依 11.19。两级桶都空或独立不可缺的输入、校准或拟合物非有限，才停止受影响的全 dev 终拟合（仅记允许的状态／标志）或在留出接标签前停下报告。接标签后全集必需损失依下段，受限统计用各自登记的有限掩码，均不补窗。两处都不自动换回退。网格定义的 τ = +∞ 或 −∞ 是有效设置。〔11:36 记录:18、31；复审 #3〕 SPEC_CL244_v1_0.md §1，SHA-256 `7f650e9e23de709365d67adcc71a42c640774f0272698237896576a18c1862ef`。 〔定义：SPEC_CL244_v1_0.md:12–18；REPORT_CL244.md:88；cl259_run.py:218–228〕 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；C29:63；cl259_run.py:211–229；cl243_core.py:43–61；cl244_core.py:22–25〕
59: 
60: 〔裁定：11-20 12:19 记录〕　必需输入或误差在已连接标签后才发现非有限时，维持原总体及分母，不再读取；受影响的对比及依赖它的三系统均值记 NA 并列原因。计数和独立可定义的结果照报。〔问题单:7–8〕
61: 
62: **2.2　N6(F0)**　沿用 dev 拟合的主轴符号步：在训练可替换窗的 P10 层内，从未中心化残差取定向并规范化的第一右奇异向量，以残差幅度的中位数定基准步长。用 F0 岭预测残差的投影定符号，超过数值门槛时在 C-med 上减去对应的 κ 倍步长；零投影或空训练层弃权。α、κ、τ 及并列规则照规格。 SPEC_CL259_v1_2.md §2，SHA-256 `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`。 〔定义：SPEC_CL259_v1_2.md:52–57〕〔裁定：11-18 21:52 记录第 2 条〕
63: 
64: **2.3　S(F0)**　采用 CL259 §1 复现的 CL253 臂。以 λ 倍 F0 岭预测残差为先验，为本窗全部合法替换打分，取账本顺序的首个最高分；过门才把所选轨迹相对原生的位移加到 C-med。α、λ、τ 按自身内层留出收益联合选，λ 网格止于 2.0，排除 S⁺ 扩展。 SPEC_CL253_v1_1.md §3，SHA-256 `722f9ac2a54a61b9eb9d06025f92a8bbf7c7dd8878d2b420193cdb892285e154`。  SPEC_CL259_v1_2.md §1、§4，SHA-256 `bcb272bb945157bebbb095ee7feb0a11c653f4850b8b7ff5886b88b028016254`。 〔定义：SPEC_CL253_v1_1.md:73–79；SPEC_CL259_v1_2.md:77；cl259_core.py:157–172〕
65: 
66: **2.4　最终拟合**　每个系统在全部 40 个 dev 天上重新拟合 C-med、N6、S，用 dev 已定的规则，冻结校准表、特征、权重、数值阈值及分析代码并打时间戳，之后才可读留出输入。该最终拟合由 15:46 第 26 轮第 3 问授权，不另开 dev 比较；不能用任何留出标签。依 11.6 作 40 天五折选择、全量重拟合并逐系统对 N6、N6-1se、S 每个有定义的臂封存数值 τ 和原网格号；N6-1se 未定义时按 11.3 交接空字段，N6 与 S 的 α 分存；7b 绑定不泄露性能的终拟合入口和无标签套用入口；留出读取完成前仅可读列明的运行字段。 〔定义：response_fable52/RESPONSE_ROUND26.md:33；response_codex/RESPONSE_ROUND26.md:11；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；策略登记:40、145–154、164、209〕
67: 
68: **2.5　原有参照**　H_cv 按匀速外推的最近接近距离挑替换，G_direct 给候选替换预测收益、过门执行最佳替换，P_del 给删除槽位预测收益、过门执行最佳删除。三者在第二轮只作描述。 POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P4，SHA-256 `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`。 〔定义：POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:102–111〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕
69: 
70: ## 3. 终点层级与可写的句子
71: 
72: **3.1　终点与读数**　主终点为 N6 − C-med，衡量一次前向的修正超出冻结校准的观测收益；关键次要终点为 S − N6，衡量搜索相对一次前向修正的增量。S − C-med 为描述量，在相同支持上是前两项之和。即使 dev 没有过 Δ，仍按同一次读取报告。这一读法见第 26 轮 Codex 第 11 行和 Fable 第 39 行，与 15:46 裁定的“只读一次”相容，不另列为用户裁定。三个臂各自相对原生的总收益并列，只报点值与计数，固定说明见 11.11。 〔定义：response_codex/RESPONSE_ROUND26.md:11；response_fable52/RESPONSE_ROUND26.md:39〕〔裁定：11-18 21:52 记录第 2 条；11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:337–343〕
73: 
74: **3.2　并存的原四参数族**　θ1 = U_Pdel，θ2 = Del_sel − Del_rand，θ3 = F_excess_Gdirect，θ4 = F_Gdirect。定义与地位沿用冻结文本。有限点且两带均可用时按 Stage 2 判读，情形④按 4.4 核对两个标准误；零分量回退见 4.3，缺带呈现见 11.15；第二轮的层级、两类新增对比的带与描述臂均不改变该族。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219–225；response_fable52/RESPONSE_ROUND26.md:41〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕
75: 
76: **3.3　主终点、关键次要终点的英文主句（待用户逐字确认）**　先查点值。不可用时只列 NA 和原因，不出数值主句或方向句。有限时先报 A，仅对 N6 − C-med 与 S − N6 分别使用各自的一句主句，每个终点只出一次，{D} 是有合格窗口的留出车日数，{R} 是其录制数，每个这样的车日一个录制。两终点共用可见表头“留出总体：{D} 个合格车日，{R} 段录制”，即使主终点 NA 也先列该表头，再独立报告关键次要终点。
77: 
78: > Across the {D} eligible held-out vehicle-days ({R} recordings, one per day), the frozen N6 policy changed three-second Top-1 ADE relative to the frozen, development-fitted speed-stratified calibration by a signed gain of {g} mm (calibration error minus N6 error; positive means lower error under N6), the mean of three separately trained systems ({a}, {b}, {c} mm), each a day-equal mean; this describes these recordings and is not an estimate for unseen vehicles, dates or cities.
79: 
80: > On the same vehicle-days, the frozen S policy changed three-second Top-1 ADE relative to frozen N6 by a signed gain of {g} mm (N6 error minus S error; positive means lower error under S; systems {a}, {b}, {c} mm).
81: 
82: 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:234、237–238〕
83: 
84: **3.4　带的附句及四种情形（待用户逐字确认）**　有限点值且两条带均可用时，才在对应 O9 主句后附下句：
85: 
86: > Two nominal 98.75% bands, unvalidated for this contrast and neither confidence intervals nor significance tests, were [{l_day},{u_day}] mm (city-stratified day resampling) and [{l_cluster},{u_cluster}] mm (vehicle-ID/date clustering).
87: 
88: 两带均可用时，对 0 和全精度 Δ 各选且只选一句，依 4.4 的四情形顺序。情形①按带符号收益给出参照值在两带下方或上方的位置；情形④只述参照值的位置：
89: 
90: 1. {Zero | Δ} lies {below | above} both bands.
91: 2. {Zero | Δ} lies outside the day-resampling band only; that separation depends on treating vehicle-days as independent, and the contrast is described as not separated from {zero | Δ}.
92: 3. {Zero | Δ} lies inside both bands.
93: 4. {Zero | Δ} lies outside the cluster band only; this does not strengthen the description.
94: 
95: Δ 写作 “Δ = 3.185 mm (1% of development native error; an operational reference, not a practical-effect threshold)”。展示的 mm 数值保留三位小数并带符号，比较用未舍入值（Δ = 3.1852250056378315 mm）。不用 “improved” 或 “achieved”；按未舍入收益决定后缀：正值无后缀，负值在第一主句附 “(error was higher under N6)”、在第二主句附 “(error was higher under S)”，恰为零附 “(no difference)”。仅一带可用时整段带文字改用 11.15 的现存端点、单带标签、缺带原因、固定句及方法限定；两带均缺则只报两条原因，均不出两带句或位置句。 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；F29:454–470；Stage 2:219–223、234、238〕
96: 
97: ## 4. 带与措辞
98: 
99: **4.1　关闭版主结果**　正式总体推断保持关闭。主结果为事先冻结、只开一次的测量点估计。分别与 0、Δ 比较，严格大于写“超过”，其余有限值写“未超过”。带用于描述观测波动，不给 p 值，不作显著性判断，不称置信区间。 REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md A12，SHA-256 `9bc95cf8b327f73cb0d9077c63e60ef1116cfde286b4c7d3f52ea685de3390fd`。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:198–201；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–213；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕
100: 
101: **4.2　带的范围与算法**　原双向聚类带明限于 confirmation 的四个确认性参数。本轮显式扩围：N6 − C-med、S − N6、S − C-med 各并列城市分层的日级学生化重抽带与车辆 ID／日期双向聚类带，均为名义 98.75%，标“名义、对这些对比未验证”。先形成同窗配对差，各系统用本系统逐日贡献作带，三系统均值在共同支持上先取当日三系统配对贡献的平均，再按冻结方法作带；均值版日级重抽用 B≡1。两条带的范围还包括原 θ1–θ4、6.8 的五项（N6 − W-N6 的系统级与录制内、S − W-S 的系统级与录制内、S − A-S）、11.12 的 N6 − M1 与 M2 − C-med，以及 11.20 的 N6、S 各自的分配差别。原登记只配日级带的量保持单带范围，只报点值的量仍只报点值；不把未登记聚类带当作缺带。日级带与聚类带分别判可用；θ 的带标记零宽回退时仍计作可用聚类带。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:225；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:246–247；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:176；VERIFY_AUDIT_MUSTS.md:306〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕
102: 
103: 冻结的 stat_inference.py 的族入口 `analyze_family` 只遍历 Wayformer、AutoBot 各自的 S0 与 Bstar 四个效应名。直接传入 θ 或 N6 等名称不会登记新效应。θ1–θ4 依历史 Policy 报告器 `cl162_policy_pipeline_code/code/cl162/report.py:67–74、241–245` 调用。每个 θ 的三个系统分别以 B≡1 的车日行调用 `analyze_effect(rows, replicates=10000, seed=20261021, expected_cities=EXPECTED_CITIES, bundle=None)`；其共同支持三系统均值先逐日平均三个系统的贡献，再以相同参数单独调用。`EXPECTED_CITIES` 固定为 `("boston", "las_vegas", "pittsburgh", "singapore", "未认证")`。每个进入重抽的 θ 效应各自新建 PCG64(20261021)，这些调用均在新增对比目录之外。新增对比用薄调用层为每一效应构造车日行：每有效车日恰一行，B≡1、D 为该日配对贡献（mm）；共同支持的三系统均值先平均当日三份贡献。不得直接套用原始损失聚合器的基线 B 列。逐效应调用 `analyze_effect(rows, expected_cities=…, bundle=…)`，显式传 boston、las_vegas、pittsburgh、singapore、未认证五层及该签名的索引束。7b 之前绑定调用层的版本与 SHA-256。〔解决核对:33、84–89；stat_inference.py:23–28、177–219、266–311；Stage 2:247〕
104: 
105: 新增双带对比另作一次批调用。目录范围为十二项：三个增量；N6 − W-N6、S − W-S 各自的系统级与录制内对照，及 S − A-S；N6 − M1、M2 − C-med；N6 和 S 各自的录制内减系统级分配差别。每项含三个系统及共同支持三系统均值，至多 48 个效应。所有 N6-1se 对比均不入目录。先排除未定义的对比（如 W 匹配失败的对比及依赖它的均值）和没有车日行的效应，两者均不占索引。其余效应在检验日级带的统计可用性之前，将每个非空、通过完整性检查的不同车日签名纳入目录；即使随后因缺少期望层、某层仅一日或原 SE 为零而无日级带，该签名仍分配索引束。每个签名只分配一束。签名是按城市、车日 UTF-8 字节序排列的完整字符串对 `(city, vehicle_day)` 元组序列。签名去重后按 Python `repr` 排序，从本批新建的同一个 PCG64(20261021) 随机流按序调用 `make_index_bundle(..., rng=stream)`；每束按城市字节序生成各层 (10000, nₕ) 的 int32 索引并记 SHA。同签名共用一束。调用层保存完整签名与索引束的对应关系，在调用 `analyze_effect` 前核对效应的签名及束的城市、形状、种子与次数，同层日数相等不能替代车日身份核对。束不含车日身份，冻结函数在统计不可用时先返回，此后才检查束（stat_inference.py:122–128、209–219）。完整性错误依本节后文处置。〔裁定：11-20 15:39 记录〕〔stat_inference.py:131–149、272–309〕
106: 
107: 按层权 nₕ/n、层内样本方差（除以 nₕ−1）算原 SE；10,000 次重抽均有效才排序 |t*|，取零起算 ceil(0.9875 × 10000) − 1 = 9874，以 g ± q·SE 作日级带。空支持、总分母非正或非有限、缺任一期望层、任一层仅一日、原点估计或 SE 非有限、原 SE ≤ 0 均不可用。重抽中一次分母非正、SE* 非有限或 ≤ 0、或 t* 非有限即整条日级带不可用。报告原因及实现给出的无效重抽数，保留有限点，不丢弃失败抽样、不打印无穷端点哨兵或 p 占位值。θ 沿用冻结日级返回，新对比的日级带退化也记不可用。〔stat_inference.py:152–174、192–211、233–260；12:54 记录:26〕
108: 
109: 重复车日行、行 B／D 非有限、应同支持的签名不一致、索引束的签名、城市、形状、种子或次数不符是输入／完整性错误。接标签前发现时停下报告；唯一连接后才发现时保持总体与分母、停止受影响计算并列原因，该对比及依赖的三系统均值 NA，保留计数与独立可定义输出，不重接、不另选日。上述错误不得当作统计上的单带缺失。〔解决核对:86–89；stat_inference.py:183–190、215–219、281–285；2.1〕
110: 
111: **4.3　双向聚类计算**　至少有一个合格窗口的车日为有效日，整日无合格窗记 NA。点值须有限，有效日上至少有两个不同车辆标识及两个不同日期，二者较小数恰为 2 时 df = 1。三项经修正的方差分量均须存在、有限且非负；任一条件不满足，聚类带不可用并注明原因，不以零补缺。车辆标识数和日期数均只在有效日上数，并在这些车日上计算 V_ID + V_日期 − V_车日，各项乘各自 G/(G−1)；t 分位数为 0.99375，自由度为有效 ID 数与有效日期数中较小者减一。其解释限于加性车辆与日期分量，模拟证据不能保证这些新对比的覆盖率。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:224〕 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470；Stage 2:218、237〕
112: 
113: 〔裁定：11-20 12:54 记录第 1 条〕　通过上述检查后，以存储值精确比较，不加容差。V > 0 直接用 V。V ≤ 0 时取三个修正分量的最大值并计回退次数。最大值为正，两族均用该值，标记回退，聚类带可用。最大值恰为零，θ1–θ4 依 Stage 2 的冻结回退返回 [g,g]，标“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”，另计次数并附 11.15 说明句；新增双带对比依 10:47 规则在最大值 ≤ 0 时聚类带不可用，列原因。缺分量、负分量或组数不足在回退前判不可用。〔12:54 记录:20–29；解决核对:59–66〕
114: 
115: **4.4　正文与摘要的四种措辞**　N6 − C-med、S − N6、S − C-med 均分别对 0 和 Δ = 3.1852250056378315 mm 判位置，O9 的两句主句只用于前两个终点。N6 − M1 与 11.20 的分配差别只对 0 判读；M2 − C-med 只列点值、可用的带与固定表注，不写方向句。参照值恰等于任一端点时算在带内，点值比较仍用严格大于。〔11:36 记录:19；复审 #7–8〕只在点值有限且两带均可用时，按各自登记的参照值判读，以较宽带约束文字。新增对比① 参照值在两带外且同侧，报带符号收益，写参照值位于两带下方或上方；② 在日级带外而在聚类带内，报点值，其差别未超出车辆与日期层面的波动，较窄带的读法依赖无法核实的独立性；③ 在两带内，报点值，两带均不能区分；④ 参照值仅在聚类带外，按 3.4 情形④的位置句并列两带，不据此比较方差或加强结论。θ1–θ4 双带均可用时依 Stage 2:219–223 及原参照范围。情形④并列印出实际的聚类 SE 与日级 SE；仅在前者严格小于后者时使用冻结原句：“在双向聚类带之外、登记的带之内：两条如实并列，写明这是双向聚类方差小于日级方差的情况，不据此加强结论。”若聚类 SE ≥ 日级 SE，只述位置，并披露此处偏离冻结措辞。两种方法使用不同的临界值，不能由端点位置推出标准误次序。回退所得聚类带按 4.3 判定可用性；点值有限且两带均可用时，照该对比的登记范围判读。零宽也不单独支持覆盖率或方向陈述。θ 仅一带时转 11.15。〔裁定：11-20 15:39 记录〕〔12:54 记录:27–29〕 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:219–223〕〔裁定：11-19 15:46 记录第 26 轮第 3 问〕 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；F29:353–367；F29:581–587；Stage 2:219–223；F29:37；C29:109、183〕
116: 
117: **4.5　带不可用**　日级调用依 4.2 在统计上不可用时，日级带记不可用，报告原因，不合并层、不填零；有限点估计照报。聚类方差非正按 4.3 处理。包括 θ1–θ4 在内的登记双带量，点值 NA 时点与带均 NA 并列原因；有限点仅一带时列点值、现存端点、单带标签、缺失方法名与原因、11.15 固定句和现存方法限定，不作双带判读。两带都缺时只列有限点及各自原因；O12 的固定表注在这些分支均保留。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:237；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:259；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:218；response_fable52/RESPONSE_ROUND26.md:43〕 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470〕
118: 
119: ## 5. 描述臂与两个描述读法
120: 
121: **5.1　M1 与 M2**　两臂只作描述。M1 固定 N6 的出手窗口和步长，方向改为完整 r̂，g(r̂) = 0 时保留 N6 的修正。M2 固定 N6 参数。dev 上用同 P3 速度层、不同车日、按速度排序键取秩近邻的首个供体之 r̂ 替代本窗预测，用受体层的主轴和幅度重新过门，无供体即弃权。留出集供体来自其他留出车日；各系统在有限速度且本系统 60 个残差坐标均有限的合格可替换供体中按 11.19 建图。受体自身残差可非有限，受体速度非有限记 −1 并弃权。M2 以本系统供体残差和受体轴、幅度重新过 N6 数值门。两臂均不重新调参。 DESIGN_CL290_v0_1.md §2，SHA-256 `f05eb8a57b0ba257045c33a2ee372ef220c1a2a631327452e22e4dfec3741665`。  CODE_FREEZE_CL290_PART1.md §3 第8项，SHA-256 `0006e0828c2e0a6b34de891f27db62c8e99e4a0309687653c00d578ed5a4efd3`。 〔定义：DESIGN_CL290_v0_1.md:59–60；SUPPLEMENT_01_CL290_PART1.md:16–19；CODE_FREEZE_CL290_PART1.md:36〕〔裁定：11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:555–566；cl259_core.py:243–255；cl240_core.py:101–118〕
122: 
123: **5.2　N6-1se 的候选及选择**　每系统固定 N6 选中的 α*、κ*；保留同一组合原有的 12 个门槛行（含 +∞ 全不出手）。U* 和 SE 均取 N6 选中的 τ* 那一行。在有限 U ≥ U* − SE 的候选中，取全部评估窗口日等权动作率最低者，同率取网格号最小者，不加新容差，不另建分位点；只作描述，不进入判定。对每个有定义的臂，所选数值 τ 和原网格号按 11.6 单独封存；合法选中的 +∞ 仍有原编号。m < 2 时跳过选择，按 11.3 封存未定义记录。 〔定义：WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:195–199〕〔裁定：11-18 22:50 记录第 1 条；11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；策略登记:145、154、164〕
124: 
125: **5.3　N6-1se 的 SE 与移植边界**　以内层留出单位的对 C-med 增量算样本标准差（分母 m−1），再除以 √m；弃权、强制弃权和不可替换窗的零增量保留。WOMD 的单位为场景，少于两个时 SE 无定义并停止。nuPlan 的单位为车日，m < 2 时该系统的 N6-1se 输出及依赖均值 NA，封存未定义状态、m、原因，SE、τ、编号为空，不记所选动作率；其他有定义的臂照报；边界、配对点值和 U* ≤ SE 时全弃权的设计后果见 11.3。共享核心有窗口→录制→车日的合成分支。CL298 的九臂 nuPlan 回测没有计算 N6-1se；它只作合成手算，nuPlan 没有已验证实现。写定后不在 nuPlan dev 上验证。 〔定义：cl298_core.py:78–88；SPEC_CL298_v0_2.md:134–135；REPORT_CL298.md:268；WOMD_REGISTRATION_ADDENDUM_04_DRAFT_v0_10.md:197–201〕〔裁定：11-18 21:52 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105〕
126: 
127: **5.4　两个描述对照**　留出集登记 N6 − M1 与 M2 − C-med，只作描述。两者各给两条名义 98.75% 带。N6 − M1 使用 11.12 固定句，M2 − C-med 只配固定说明。N6-1se − N6 只报配对点值（11.3）。第 26 轮第 4 问的 95% 读法及并列水平仅适用于 WOMD（M2 − C-eval）。 〔定义：DESIGN_CL290_v0_1.md:81；PACKET_ROUND26.md:123〕〔裁定：11-18 21:52 记录第 4 条；11-19 15:46 记录第 26 轮第 4 问（仅 WOMD）〕 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；F29:353–367〕
128: 
129: ## 6. 难度挑窗参照、A-S 与分层
130: 
131: **6.1　P_diff 的单次拟合**　此为 21:52 关闭的窄例外。每个系统在全部 40 个 dev 天上只拟合一次，每个可替换窗口一行，按原三级权重抽样。N 为窗口对象数，L 为截断外对象数。输入为 18 个窗口上下文特征加 N/100、L/100，目标为原生 J/100。固定 3,000 步，无内层搜索。旧草稿的“四折日拟合、给第五折日打分”仅描述原 dev 设计；此处用全 dev 冻结拟合给留出批打分。 〔定义：PACKET_ROUND27.md:35〕〔裁定：11-19 21:15 记录第 2 条；11-19 21:39 采纳记录第 3 条〕
132: 
133: **6.2　P_diff 的拟合与读取边界**　沿用 G_direct 的训练侧加权标准化和常数列处理、LayerNorm→64→32→1 的网络（两隐层 SiLU）、分层权重有放回抽样、MSE、AdamW 与全 dev 拟合的种子派生规则。以窗口取代动作行，每步抽 8,192 行，学习率 0.001，不裁剪梯度。不读取任何 P_diff 的 dev 结果，包括自身 dev 精度。拟合参数在解封前封存。 POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md P3、P5，SHA-256 `3e59ed9967e2060c440ea8218d9bba2c4b76680cae951f9dc4c8bf7f5a8945de`。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:16–19；PACKET_ROUND27.md:72；POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:124–134；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_02.md:7–9（不裁剪梯度）〕〔裁定：11-19 21:39 采纳记录第 3 条〕
134: 
135: **6.3　盲选的候选池与动作**　在留出集用冻结 P_diff 对可替换窗作无标签打分。每个策略只在去掉自身门槛后有动作且 P_diff 有限的窗中挑（缺额处置见下段）。N6 用受体层主轴上的带符号步，要求训练桶非空且投影有限、非零。S 用本窗全菜单首个最高分的合法替换；候选域为可替换窗。冻结代码以 isfinite(最佳分数) 与分数 > τ 合取，只去掉后者，非有限的最佳分数不构成可用动作。普通 S 不受供体缺失、配对或 N6 投影条件约束。两种匹配共用此池。 〔定义：SPEC_CL259_v1_2.md:55；SPEC_CL259_v1_2.md:69–77；cl259_core.py:193–195；cl259_run.py:373–388；cl259_run.py:404–405〕〔裁定：11-19 21:26 记录第 3 条；11-19 21:43 采纳记录第 1 条〕
136: 
137: 〔裁定：11-20 12:19 记录〕　W-N6、W-S 在各自去门后有动作的候选中还要求 P_diff 有限，两种匹配均只在该池内排序。名额为零选空集。若不足实际系统名额 n 或录制名额 nᵣ，将所需名额、可用数与缺口在接标签前封存；该匹配对照和依赖它的分配差别记不可用。策略原动作不动，不补窗。〔问题单:11；复审 #5〕
138: 
139: **6.4　系统级整批匹配（标题对照）**　对每个系统、每个策略，n 取该策略在整个留出批中的实际出手数，从其候选池按 P_diff 由高到低选 n 窗（n = 0 时选空集）；同分按窗口 ID 的 UTF-8 字节序；名额缺口依 6.3。论文中“胜过难度挑窗”以该对照为准，写“在相同干预次数下”。 〔裁定：11-19 21:26 记录第 1 条；11-19 21:26 记录第 2 条；11-19 21:26 记录第 4 条〕
140: 
141: **6.5　录制内匹配（分解对照）**　对每个系统、每个策略、每段录制，以该策略在该录制的出手数 nᵣ，选该录制候选池中 P_diff 最高的 nᵣ 窗；同分规则同上，零名额选空集；正名额不足按 6.3 记缺口。只有这一对照可写“在匹配的开窗率下”。另报录制内参照收益减系统级参照收益。留出集上录制内匹配即车日内匹配，两种开窗率同时对齐；“不按日匹配”在留出集上与录制内匹配相同，无单独含义。该差表示将难度门的车日间分配换成策略的车日间分配所带来的差别。勘误 03 的措辞已由用户于 11-19 22:46 确认。分配差别给两条名义 98.75% 带，只对 0 判读（11.20）。 〔定义：SPLIT_REGISTRATION_V2_REPORT.md:33,39–40；ERRATUM_03_heldout_one_recording_per_day.md:23–30,33–38〕〔裁定：11-19 21:26 记录第 1、2 条；11-19 22:46 确认记录第 1–3 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:581–587；CL370:56–59；22:46 记录:16–21〕
142: 
143: **6.6　报告计数与封存**　对策略及匹配参照同时报出手窗数／评估窗数，以及全部评估窗的出手指示的三级日等权均值。两种匹配均按系统、策略报告选窗分歧率，即策略已出手的窗中参照未选的比例；只报数，不设阈值；出手数为零时分歧率无定义，记 NA。解封后并列报告 N6 的四类计数、全体分母比率和条件零投影率，以及 S 的有限性检查失败数（11.16）。选窗不看标签；名额及匹配缺口、参照选择、P_diff 分数及策略动作在连接标签前一并封存。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:261〕〔裁定：11-19 21:26 记录第 2、3、4 条；11-19 21:43 采纳记录第 3 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:484–496；C29:197–199〕
144: 
145: **6.7　A-S 与取舍**　A-S 保留 S 自己的出手窗口，在每一窗对全部合法替换在相同校准基线上的收益取等概率精确均值（对全部动作求和再除以动作数，不抽样）；其他窗口的动作增量为零。S − A-S 描述同门下选动作的差别。不设 N6 符号平均参照。G_direct 的 D1–D3 分解在 dev 和留出集都放弃。 〔裁定：11-19 21:39 采纳记录第 4 条；11-19 21:15 记录第 2、4 条〕
146: 
147: **6.8　五个参照对照**　分别报告 N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）和 S − A-S。五项均标“看过 dev 收益之后设计的次要描述”；五项总体配对差均给两条名义 98.75% 带（4.2），标“名义、对这些对比未验证”，措辞受较宽带约束。带含零／跨零记“未定”。分配差别单列于 6.5。 〔裁定：11-19 21:26 记录第 1 条；11-19 21:39 采纳记录第 5 条〕
148: 
149: **6.9　分层**　可替换窗口的主分层为 P_diff 分数五分位 × L 档（1–26、27–52、≥53；L 为超出输入槽位的对象数）。实际原生 J 五分位 × 同一 L 档只作事后描述，实际 J 只能在连接标签后用于报告，不能据以挑窗。分层格子只报点值。切点、稀疏格与格内报告量依次见 11.4、11.5、11.13。速度三档表及 P_diff 留出排序精度分见 11.8、11.10。 〔定义：PACKET_ROUND27.md:60〕〔裁定：11-19 21:15 记录第 2 条；11-19 21:39 采纳记录第 1 条；11-19 21:39 采纳记录第 5 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:30–36、157–166；F29:263–271；F29:316–322；F29:386–400、403–405〕
150: 
151: ## 7. B1–B3
152: 
153: **7.1　B1：调整后的跨种子 headroom 相关**　对每对种子的可替换窗，把两颗种子各自的事后最优替换空间 H、各自原生误差 J 和 L 转为平均秩。两组 H 秩分别对两种 J 的秩、L 的秩、截距及新增的自车速度项作回归，报告两组残差的 Pearson 相关。窗口等权，速度也取平均秩；同支撑、删列和可计算条件见 11.7。并保留分层统计。按 11.4 的种子对平均原生 J 五分位 × L 三档分格；取同窗两颗种子的 H、J 与 L 均有限的配对可替换窗。每格以平均秩算 Hₐ、Hᵦ 的 Spearman，可定义格按本格实际窗数加权，总权重为贡献格窗数之和。少于 30 窗或任一 H 为常量的格权重为 0，按原因报告剔除格数、窗数及前置有限配对排除数。无格可贡献则 NA。0.851／0.830／0.823 为 dev 上的未调整跨种子 Spearman 值；这三个历史值与同窗留出参照分栏并列（11.17）。这里分格要求至少 30 窗，无 5 日条件；11.17 的 O17 留出栏另用 30 窗且 5 日。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:46–49；PACKET_ROUND27.md:54〕〔裁定：11-19 21:15 记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:231–244；F29:510–515〕
154: 
155: **7.2　B2：N6、S 的出手与难度**　分别对各系统的 N6 与 S，在可替换窗上以出手为二元标签，分别用实际原生 J、P_diff 为连续分数，计算加权 ROC AUC。每个分数分别取动作指示已知且该分数有限的窗，按该支持依 1.2 的录制内窗、日内录制、有效车日三级等权取得窗口权重。每一出手／弃权有限分数对按两窗权重之积计入，正例分数较大计 1，并列计半分。分母为两类总权重的乘积；一类总权重为零则 AUC 为 NA，报告支持与剔除数。这样量度分数区分出手与弃权窗口的程度。分层的量另见 11.13。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:51〕〔裁定：11-19 21:39 采纳记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:386–400、403–405〕
156: 
157: **7.3　B3：两种边际关系**　每颗种子在可替换窗上分别算 Spearman(H, J) 与 Spearman(H, L)。各自限该对两个量均有限的窗，跨窗等权取平均秩；少于两个有效配对或任一量常数则 NA，列有效窗数。B1–B3 均在留出集报告，只列描述点值；标明 B1、B3 在看过未调整的跨种子 H 后提出，第 27 轮改写与扩展均属事后设计。 〔定义：POLICY_ADDENDUM_05_DRAFT_v0_1.md:53–55；PACKET_ROUND27.md:33〕〔裁定：11-19 21:15 记录第 2 条〕
158: 
159: ## 8. 暴露检验的前置条件与解封后的报告顺序
160: 
161: **8.1　解封前的暴露工作**　11 月 17 日 00:31 已确认暴露检验的 dev 部分前置。dev 共同观测普查及安慰剂校准可先做；设计须独立复审后冻结。dev 交叉以 7 个车辆编号、26 车日为主域（23 个登记拉斯维加斯日及 3 个未认证日），另报同一对模型仅在已知城市日上的敏感性，先做一对种子，按精度规则决定是否追加，重训等 WOMD 第三颗种子训练完。11 月 17 日 09:40 记录“记录”第 2 条确认选择器暴露比较（第三层）可选，第 27 轮材料包第 7 行为转述。11-20 裁定第三层跳过；四个指标及读法随本登记独立冻结，由 7b 引用版本及 SHA-256。 〔定义：PACKET_ROUND27.md:7；response_fable52/RESPONSE_ROUND26.md:47〕〔裁定：11-17 00:31 记录第 3 条；11-17 09:40 记录“记录”第 2 条（第 9 行）；11-19 15:46 记录 nuPlan 待办第 1 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；F29:529–539；10:47 记录:31–33、38〕
162: 
163: **8.2　一次读取后的报告次序**　先报全部合格录制的结果，再按车日的四个二值指标分别报告：车辆 ID 是否见于 dev，车辆 ID 是否见于预测器训练，日期是否见于 dev，日期是否见于同城预测器训练。各侧报平均 H、原生 J(S0)、N6 − C-med 与 S − N6。校准背景行的归属见 11.18 的 12:19 裁定。四个边际二分只报点值，不给带；每侧至少 30 窗且 5 个车日才显示均值。两侧均达门槛后，按 11.18 已裁定的单单位规则决定是否列“未见过 − 见过”之差。另作仅列计数的联合支持表。未知状态、同城日期、三系统显示与原 Stage 2 日期表见 11.18。7b 批准后在接标签前，按已绑定的训练池、dev 录制元数据及获准留出录制元数据，分别比对车辆编号、日期及已认证城市／日期，冻结四个车日标志。用可核实的历史 ego 锚点在同一认证城市、同一米制平面及同一绝对时基比对原训练名单；紧档为距离 ≤ 100 m 且时间差 ≤ 10 s，宽档为 ≤ 300 m 且 ≤ 60 s。分别封存命中窗的安全键及不可判定覆盖，两档均含等号。不同层的城市与路线构成不同，暴露比较只作观察性描述。 〔定义：EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈第四层：获批 7b 后的留出分层〉，版本与 SHA-256 由 7b 绑定；PACKET_ROUND26.md:111–113；response_codex/RESPONSE_ROUND26.md:11〕 〔裁定：11-20 10:47 记录〕〔定义：F29:529–539；C30:124；F30:193；10:47 记录:31–33、38〕
164: 
165: 〔裁定：11-20 12:19 记录〕　紧、宽两档各自只剔除核实命中原训练名单的窗。三个正式系统使用同一剔除集合，在剩余共同合格窗上重算录制内、日内、有效日三级权重。每档只报原生 J、H、N6 − C-med、S − N6 的点值和覆盖（原支持、命中、不可判定、保留窗／录制／日数），不给带；空录制退出，无余窗日 NA，重新在剔除后实际支持上套用 30 窗且 5 日的显示门槛。dev 剔除敏感性另按暴露设计只作 J、H、Hdel。暴露设计引用本登记的留出表定义。〔问题单:28；复审 #12〕
166: 
167: ## 9. 解封前须冻结、须完成的清单（含状态）
168: 
169: **9.1　已完成｜上位规则与可追溯基准**　原四参数、估计对象、三级权重、Δ、正式推断关闭及原措辞均有冻结文本。7a 的 dev 窗口对账与测速名单已记入 Stage 2；这是 dev 证据。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:70–75；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:145–149；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212–225；POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_04.md:44〕
170: 
171: **9.2　已完成｜第二轮角色和带的范围已裁定**　主终点、关键次要终点、三个增量与五个参照对照的带、一次读取及暴露前置顺序已有裁定。未完成｜按本稿所载裁定及待确认说明定稿，独立复审、冻结并打时间戳。 〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:39 采纳记录第 5 条；11-19 21:15 记录第 2 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444〕
172: 
173: **9.3　未核｜全 dev 策略与分析代码封存**　须按系统封存 C-med 校准表、N6、S 分存的 α 及拟合权重、N6／N6-1se／S 中每个有定义的臂的数值 τ 与对应原网格号（未定义的 N6-1se 交接 11.3 的状态记录）、特征代码及列清单哈希、标准化参数和常数列掩码、分析代码并打时间戳。既有参照的 H_cv、G_direct、P_del 参数（H_cv 无训练预算）、相应权重与强制出手诊断照冻结 P9。现有 dev 冻结代码不能证明第二轮最终拟合物已封存。 〔定义：POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md:209；response_fable52/RESPONSE_ROUND26.md:44–45；cl259_run.py:371–391〕
174: 
175: **9.4　未核｜P_diff 与匹配程序封存**　须封存 P_diff 全 dev 单次拟合的种子与权重、动作和匹配规则、参照与分层的分析代码。分层算法、稀疏规则和读法已列于 11.4–11.5、11.13；P_diff 切点、归格及计数在 7b 批准后盲算封存。模型封存早于解封；留出分数、参照选窗与策略动作的封存则位于 7b 批准后、连接标签前。 〔定义：response_fable52/RESPONSE_ROUND27.md:22–24〕〔裁定：11-19 21:39 采纳记录第 3 条；11-19 21:26 记录第 4 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；F29:30–36、157–166；F29:386–400、403–405〕
176: 
177: **9.5　未完成｜所列暴露设计的冻结；未核｜dev 工作完成状态**　本次引用的配套输入为暴露设计 v0.6 草稿，版本与 SHA-256 由 7b 绑定；7b 必须交叉绑定最终冻结的暴露设计版本、完整 SHA-256 和执行回执（7 编号／26 日，含 3 个未认证日，并附已知城市子集敏感性）。共同观测普查、安慰剂校准、交叉重训及适用的 dev 暴露诊断须按已批准范围完成；材料仅载待执行、复审及冻结安排，具体各步的完成回执未核。四指标分层与读法独立冻结，由 7b 引用版本与 SHA-256；暴露第三层记“跳过”。 〔定义：EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈范围与分块〉、〈判读、封存触发与终局〉、〈第四层：获批 7b 后的留出分层〉；response_fable52/RESPONSE_ROUND26.md:46–47〕〔裁定：11-19 15:46 记录 nuPlan 待办第 1 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；F29:529–539；10:47 记录:31–33、38〕
178: 
179: **9.6　未核｜模型方案锁定**　第三个模型的选择在 AutoBot dev 结果后决定，第三模型方案与 Wayformer 次要复现方案均须在 AutoBot 的 confirmation 结果揭盲前锁定。现有指定原文给出时点，未核到相应锁定凭据。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:88；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:424〕
180: 
181: **9.7　未核｜D2 及必要诊断审定**　D2 的方法已冻结，执行及审定须在训练后、7b 及 confirmation 开放前完成；所列输入未提供完成与审定的凭据。无论结果如何，正式总体推断保持关闭。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:74；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:212；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:427〕
182: 
183: **9.8　已完成／未核｜次要非自车登记**　15:46 确认非自车实验照已冻结登记执行。Stage 2 丙部另列“AutoBot 主线之后，启封前另行补登记”；现有冻结安排已确认，其范围是否满足该项启封要求未核。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:428；PACKET_ROUND27.md:7〕〔裁定：11-19 15:46 记录 nuPlan 待办第 2 条〕
184: 
185: **9.9　未核｜7b 预算、账本和批准**　confirmation 账本的保留内容、预算及其余安排在 7b 定。暴露分层、诊断、分析与封存清单均须就位并获 7b 批准；现有材料未核到预算定案或 7b 批准。7b 引用最后独立冻结版本与 SHA-256，逐项凭据见 11.14。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:430；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:440；PACKET_ROUND26.md:113–115〕 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444〕
186: 
187: **9.10　规则已定／接口待绑定、构建未执行｜confirmation 的 H5 构建与合格窗口**　保留 dev 资格函数的掩码，另要求 1.1 的 30 帧全有效。Stage 2 A3 定义 dev 的 ego 窗口总体，豁免 ego 的移动距离条件，其余过滤条件照旧；按原生方式重算新 H5 记录的工具绑定写入器 651d3030，同一份数据只在一台机器上构建，不跨机器拼接。按 11.21 先绑定独立枚举与比较接口，整份同机重建，前向前逐键、逐掩码对账。7b 获批前只定规则，实际留出输入的构建在获批后进行。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:109–125,128,440〕 〔裁定：11-20 10:47 记录〕〔定义：F29:602–627〕
188: 
189: ## 10. 披露清单
190: 
191: **10.1　时间与选择**　披露 CL231、CL243–CL290 的 dev 结果先于本稿、N6 六选一、S 三选一、21:52 的层级选择及 15:46 的审计重问裁定；第 27 轮参照与分层一律标“看过 dev 收益之后设计的次要描述”。 〔定义：DISPATCH_CODEX_DRAFT_HELDOUT_REGISTRATION_v0_2.md:149–152；response_fable52/RESPONSE_ROUND26.md:25〕〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:15 记录第 2 条〕
192: 
193: **10.2　N6 收益集中**　dev 上 N6 相对 C-med 在 40 天中的 33 天为正。把 2,206 个非零窗口中加权贡献最大的 67 窗置零、保持分母，均值从 +5.118 降到 +0.264 mm；这 67 窗约占全部 dev 窗的 2.3%。33/40、67 窗与 2.3% 均列在 dev 披露栏，不作为留出测量。 〔定义：PACKET_ROUND27.md:21；response_fable52/RESPONSE_ROUND26.md:55〕
194: 
195: **10.3　只留出录制**　论文列出 1.1 的资格过滤前的车日数及 ID、日期重叠数，登记时合格日数未知；读取后报告实际合格车日数及无合格窗车日数。留出只发生在录制层，不能由这些估计量推出新车辆、新日期或新城市的表现。 〔定义：PACKET_ROUND27.md:27；EXPOSURE_TEST_DESIGN_v0_6_DRAFT.md〈事实与分析域〉，版本与 SHA-256 由 7b 绑定；REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:238〕
196: 
197: **10.4　未做的实验和分解**　实验 B 于 11 月 17 日 09:33 获批，从未冻结或运行，论文披露。全部实验结束后若另做 B，须另立登记，并由用户解除对应关闭。G_direct 的 D1–D3 分解在 dev 和留出集均不做，论文披露。 〔裁定：11-19 21:15 记录第 1、2、4 条；11-19 21:43 采纳记录第 2 条〕
198: 
199: **10.5　名义带的限制**　三项策略增量、五项参照对照以及 11.12、11.20 的配带描述对照均披露“名义、对这些对比未验证”。原四参数两带均可用时按 Stage 2 及 4.4 判读。披露 12:54 裁定的先后：θ 沿用冻结的零宽回退，新增对比用 10:47 的非正最大项规则；θ 缺带时的 O15 格式补足冻结文本未载的情形。零宽回退单列标记、次数及 11.15 说明句，不据带宽作覆盖或方向主张。展示原重抽带时，补充材料按 Stage 2 A12 附原定英文说明，正文不把模拟格点解释成安全阈值。 〔定义：REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md:214–225〕〔裁定：11-19 15:46 记录第 26 轮第 3 问；11-19 21:39 采纳记录第 5 条〕 〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；F29:581–587〕
200: 
201: ## 11. 第 29 轮裁定与实施条款
202: 
203: **11.1　O1 训练集双门校准表**　nuPlan 留出集不纳入 C-train。双门指只用 v₀ ≥ 0.5 m/s 的训练记录拟表，再只对同速度域的评估窗施用。WOMD 的 W3 没有授权 nuPlan 新臂。这张表尚未拟合或执行，在 dev 试跑会重开已关闭的一次前向修正实验，且没有 P_diff 的例外。与 C-med 相比，拟合总体从 dev 可替换窗变为 51,814 条训练 ego 记录，拟合与应用都有速度门，切点来自训练 v₀，拟合按窗等权且没有录制标识。因此差别不能单独归因于是否使用 dev 标签。若这些记录也是预测器的训练记录，中位数还涉及样本内残差，此点仅为推断。全速度结果不能判定双门表的效果。只读一次，略去此项后不能补测。 〔裁定：11-20 10:47 记录〕〔定义：F29:51–61〕
204: 
205: **11.2　O2 已核清**　S 的有限性检查与本窗菜单已在 6.3 绑定到原规格和冻结代码。 〔定义：cl259_run.py:387；cl259_run.py:404–405；cl259_core.py:193–195〕
206: 
207: **11.3　O3 N6-1se 的单位、选择与配对点值**　每系统从选中 N6 行的内层留出窗口取 J(C-med) − J(N6)（mm）。全部评估窗零扩展，弃权、强制弃权及不可替换窗的增量为 0。窗口在录制内等权、录制在车日内等权。m 为至少有一个内层留出评估窗的 dev 车日数（预期 40），无窗日排除。用 m 个日均值求样本标准差 s（分母 m−1），SE = s/√m，单位 mm。m < 2 时该系统 N6-1se 不作选择，封存“未定义”、m 和原因，SE、τ、原网格号均为空，不记所选动作率；该臂的收益、动作率、配对差及依赖的三系统均值 NA，其他臂照常交接，不代入 N6、零或 +∞。m = 2 可算。s = 0 时保留有限 U ≥ U* 的行。
208: 
209: 有定义时固定所选 (α*, κ*)，只在原 12 行中取有限 U ≥ U* − SE 者。U* 是 N6 选中行的 U。float64 原值比较，等号入选，不加 10⁻⁶ mm 容差。取全部评估窗口日等权动作率最低者，同率取较小网格号；重复门槛的原编号全部保留。合法选中的全弃权 +∞ 是数值门槛，和原编号一起封存。评分有限且严格超过所选数值门槛才出手。全弃权行 U = 0，因此 U* ≤ SE 时 N6-1se 从不出手，配对差等于 −(N6 − C-med)。这是设计后果。两门槛相同时逐日差均为零。
210: 
211: 按系统及三系统汇总列 N6 − C-med、N6-1se − C-med，两臂的原始与日等权出手率，并列每个有定义的臂的所选网格号；系统行各列 (N6, N6-1se) 的编号对，三系统均值行按种子 1、2、3 顺序并列三对原编号，不平均编号。未定义的 N6-1se 在对应编号位置留空并注明状态、m 与原因，其所选动作率留空，依赖统计按上段记 NA。N6-1se − N6 = J(N6) − J(N6-1se)，正值表示 N6-1se 误差较低。此配对差只报点值，注明 “no band was specified for this contrast”。 〔裁定：11-20 10:47 记录〕〔定义：F29:79–95、101–105；策略登记:145–154、164〕
212: 
213: **11.4　O4 五分位的来源、归格与封存**　三个维度均取窗口等权的 Hyndman–Fan 第 7 型 0.2、0.4、0.6、0.8 分位数 c₁…c₄。Q1 为 x ≤ c₁，Q2–Q4 为 cₖ₋₁ < x ≤ cₖ，Q5 为 x > c₄。并列同档，不按窗口 ID 拆分；切点重合时保留中间空档，常量全部进 Q1 并标“退化”。无可用窗时切点 NA。某维非有限或缺失，只从对应表剔除，在“不可用”行只报计数。缺分层维度不缩减全集分母；缺全集必需误差则按 2.1 处置。P_diff 匹配缺口另依 6.3 的 12:19 裁定。
214: 
215: P_diff 按系统在合格、可替换且分数有限的留出窗上计算；7b 获批后用无标签输入，切点及格子归属与动作一起先于标签封存。实际原生 J 的切点按系统在 J 有限的合格可替换窗上取；种子对平均 J 的切点按对在两侧 J 均有限的配对窗上以 (Jₐ+Jᵦ)/2 取。两种 J 都只在同一次标签连接中计算，标“按结果分层，仅作描述”，不用来选窗或选策略。 〔裁定：11-20 10:47 记录〕〔定义：F29:117–135；策略登记:149（第 7 型）〕
216: 
217: **11.5　O5 两张难度表的显示门槛**　P_diff × L 和实际 J × L 的每个系统、每个格都按该量实际取均值的支撑计数。至少 30 个合格窗口且至少 5 个各含一窗的车日才显示数值；30 窗、5 日正好通过，29 窗或 4 日只列窗口、录制、车日数。空支撑记 NA，计数 0/0/0。三个系统同名格都通过才显示均值。不合并五分位或 L 档；预定的边际行（每一五分位跨全部 L 档、每一 L 档跨全部五分位）独立按同一规则显示。每系统每表报抑制格数及其中的窗口和车日数。P_diff 格的归属与计数先于标签封存，实际 J 表的计数仅在接入标签后生成。报告盲封成员数及唯一一次标签连接后的逐量有限可用窗、录制、车日数，30 窗且 5 日以该量实际可用支持判定。7.1 原 B1 分格自有 30 窗规则。 〔裁定：11-20 10:47 记录〕〔定义：F29:30–36、157–166；Stage 2:323（B5 的先例）〕
218: 
219: **11.6　O6 全 dev 五折终拟合及其读取边界**　每系统保留各臂原有网格、并列顺序和定义，按下列次序终拟合。
220: 
221: 1. 沿用原五折。各城市内依 SHA256("selector-fold-v1|" + vehicle_day) 升序，自折 0 起在 0–4 轮转。整车日的全部录制与窗口同折。
222: 2. 给折 k 评分时，排除集 K = {k}，用于评价该折的 C-med 仅用另四折拟合。训练折 j ≠ k 的残差行使用排除 {k,j} 的校准表；标准化、N6 主轴及岭拟合也只用 k 以外的折。P10/P3 在同一训练支撑上拟合，双空桶的确切行为见 2.1。
223: 3. 合并五折留出贡献，按每行算全部评估窗零扩展、日等权的 U。N6 与 S 分别按自身 U、原容差与原并列顺序选择；按 11.3 对有定义的 N6-1se 算 SE 并选择门槛，未定义则交接状态，M1、M2 继承 N6 的行。门槛分位数的样本是可评分的可替换训练侧窗口的有限留出分数，最终选择使用全部 40 天上的五折留出分数。沿用策略登记的 12 行数值定义及重复行编号。
224: 4. 最终 K 为空，各残差训练行用排除其自身折的校准表；最终 C-med、标准化、主轴、岭拟合用足全部 40 天。对每个有定义的臂，数值门槛原样移交，留出集不重取门槛分位数。40 天模型的分数未必复现目标出手率。顺序为 C-med、N6 及其派生臂、S；P_diff 另按 6.1–6.2 的窄例外拟合。
225: 
226: 校准表、常数、主轴、系数、N6 与 S 各自的 α*、κ*（N6）、λ*（S）、内部候选行的 U／动作率表均封存。对 N6／N6-1se／S 中每个有定义的臂封存数值 τ 及原网格编号；有定义的 N6-1se 另封存 SE。m < 2 时其未定义状态、m、原因一并封存，SE、τ、编号为空，不记所选动作率；合法选择的 +∞ 仍封存为带原编号的数值。留出读取完成前，可读日志仅含退出状态、代码和输入／输出 SHA-256、各折的车日／录制／窗口数、P10 回退到 P3 的次数、非有限标志及 m。不得读任何 U、增益、动作率、J 摘要、臂间比较、图或选出的参数值（+∞ 门槛会泄露选择信息）。依 11:36 记录第 3 条，留出读取之前不读任何一臂“选出的行是否全不出手”的标志。M1 沿用 N6 已生成的出手；M2 重新过 N6 的数值门。7b 绑定盲终拟合与无标签套用两个入口的版本、SHA-256 及其日志边界。不读取新的 dev 性能结果；读取后披露封存的选择表须另有授权；P_diff 的 dev 输出禁读规则继续有效。 〔裁定：11-20 10:47 记录〕〔定义：F29:185–196、198–213、220；C29:63；策略登记:40、145–154、164、209；cl259_run.py:100–103、211–233；cl243_core.py:43–61；cl244_core.py:22–25〕
227: 
228: **11.7　O7 B1 的同窗秩回归**　每种子对只用两侧 Hₐ、Hᵦ、Jₐ、Jᵦ 及共同的 L、v₀ 均有限的配对可替换窗。窗口等权。两侧 H 的平均秩各作一次回归，同一设计按截距、rank(Jₐ)、rank(Jᵦ)、rank(L)、rank(v₀) 的顺序入列；所有平均秩均在该支撑上取。速度用缓存的锚点自车速度（m/s，与 P3/P10 同源），两颗种子共用一列。缺速度的窗从调整值与 11.17 同支撑参照同时排除并计数。
229: 
230: 截距先保留。常量协变量（中心化平方和为零）删列并标记。其余各列向已保留列投影，残差平方和除以本列中心化平方和 ≤ 10⁻¹⁰ 即删列并标记，等于也删。以保留的 p 列（含截距）为准，n ≥ p+2 才取两组残差的 Pearson 相关，等于可算。样本不足、任一响应为常量或残差零方差，调整值记 NA。 〔裁定：11-20 10:47 记录〕〔定义：F29:231–244〕
231: 
232: **11.8　O8 锚点自车速度三档表**　从全部评分合格窗起，包括 L = 0 及弃权窗。按锚点自车速度 v₀（m/s）另列三档：静止 v₀ < 0.5，低速 0.5 ≤ v₀ < 5，行驶 v₀ ≥ 5。非有限速度单列不可用行，只计数。逐系统与三系统汇总列窗、录制、车日数、平均原生 J、N6 与 S 的原始及日等权动作率、同一档内的 C-med − S0、N6 − C-med、S − N6（mm）。只列点值，按 11.5 的 30 窗且 5 日门槛显示，不与难度或 L 交叉；标“看过 dev 收益之后设计的次要描述”。 〔裁定：11-20 10:47 记录〕〔定义：F29:263–271；F29:30–36〕
233: 
234: **11.9　O9 主终点和关键次要终点的论文句**　主句先报 A，即留出集中有合格窗口的车日的实现均值。3.3–3.4 载明两条英文主句、带的附句及对 0 与 Δ 分别使用的四个固定句。固定英文待用户逐字确认。 〔裁定：11-20 10:47 记录〕〔定义：F29:287–306；Stage 2:219–223、234、237–238〕
235: 
236: **11.10　O10 P_diff 在留出集的排序精度**　先封存各系统合格、可替换且 P_diff 有限的留出窗集合。在唯一一次连接标签时，另外剔除原生 J 非有限的窗并计数。逐系统算 P_diff 与本系统原生 J 的窗口等权 Spearman 相关，同分取平均秩。报窗口、录制、车日数，以及 P_diff 不可用和原生 J 不可用两项排除数。常量给 NA；按 11.5 门槛显示。列三个系统的点值及其算术均值，任一系统 NA 则均值 NA。均值标为系统汇总，不能解释成合并所有窗口的相关。不给带，不再修改评分。 〔裁定：11-20 10:47 记录〕〔定义：F29:316–322；F29:30–36〕
237: 
238: **11.11　O11 三臂对原生 S0 的总收益**　C-med − S0、N6 − S0、S − S0 三臂并列，按系统及三系统均值报点值与计数，不配带、不判四情形、不与 Δ 比较。固定表注和条件句如下。
239: 
240: > Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).
241: 
242: 当 C-med − S0 的三系统均值有限且 ≤ 0 时必须附句：
243: 
244: > The calibration baseline did not have lower error than the native prediction on these recordings.
245: 
246: 〔裁定：11-20 10:47 记录〕〔定义：F29:337–343〕
247: 
248: **11.12　O12 N6 − M1 与 M2 − C-med 的固定读法**　两个描述对照各报配对点值和两条名义 98.75% 带（4.2）。逐日差配对，三系统均值先平均每日贡献再重抽。N6 − M1 的带位只对 0，点值严格 > 0 才称正；点值不可用时记 NA 和原因，不出数值句。M2 − C-med 只列点值、可用的带和固定表注。N6 − M1 的英文与 M2 − C-med 的表注待用户逐字确认。
249: 
250: N6 − M1 的情形①，零在两条带下方：
251: 
252: > With action windows and step magnitudes held at N6's, the principal-axis step had lower error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.
253: 
254: 〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　情形①、零在两条带上方时，以下 higher error 句的 {g} 填 |g|（mm）；表中及未定句仍填有符号的 g。〔问题单:14–16〕
255: 
256: > With action windows and step magnitudes held at N6's, the principal-axis step had higher error than the full predicted-residual direction by {g} mm on these recordings under both dependence treatments.
257: 
258: 情形②至④使用下句，②、④另加 3.4 对应的零位置披露。缺带按 11.15 呈现，不写方向。
259: 
260: > The direction of N6 − M1 is unresolved ({g} mm)
261: 
262: 下列固定说明始终作为 N6 − M1 的表注保留，包括点值 NA 或缺带时。
263: 
264: > Descriptive; N6 was the largest of six development variants, and this is not a test of the axis restriction.
265: 
266: 其中六个 dev 变体是 N1–N6。M1 为 CL290 后加的方向对照，不在六个之内。M2 − C-med 只列点值、可用的带以及固定表注，不另写方向句。
267: 
268: 〔裁定：11-20 12:19 记录〕（英文冻结时逐字确认）　M2 的固定表注改用 “can differ”，在点值或带不可用时也保留，待用户逐字确认。〔问题单:14–16〕
269: 
270: > M2 − C-med is the gain of a whole policy in which the gate is reapplied to a donor window's predicted residual; its action set can differ from N6's and it does not isolate the source of N6's gain. Both registered band procedures condition on the sealed donor assignment.
271: 
272: 〔裁定：11-20 10:47 记录〕〔定义：F29:353–367；Stage 2:218–225；cl259_run.py:11；cl259_core.py:29；DESIGN_CL290_v0_1.md:59–60〕
273: 
274: **11.13　O13 难度 × L 格内的量与分母**　先限制到本系统该格的合格可替换窗，再在录制内窗口等权、日内剩余录制等权、剩余车日等权。两表每格只列下列各量：
275: 
276: | 格内量 | 单位、支撑与读法 |
277: |---|---|
278: | 窗口、录制、车日数 | 计数，限本格 |
279: | 平均原生 J、平均原生 H | 各以 mm 表示。H 为相对 S0 的单次替换空间，作尺度参照，不能作 N6 或 S 增量的界 |
280: | C-med − S0 | mm，本格同窗配对 |
281: | N6、S 出手率 | 每臂各列出手窗数／本格窗数及动作指示的日等权均值；零窗记 NA |
282: | N6 − C-med、S − N6 | mm，本格同窗配对，各策略弃权窗保留、该策略的动作增量记 0 |
283: 
284: L = 1–26、27–52、≥53；L = 0 排除并计数。三个系统的同名格可有不同的五分位成员；按同名格取算术均值，一系统 NA 或被抑制即不显示该均值。只报点值，执行 11.5。相同支撑上 S − C-med 等于两增量之和，不另印。不列收益／H 比，原生 H 不能作兑现份额的分母，另造相对 C-med 的事后最优动作也未经定义。不列格内参照对照，W-N6、W-S 按最高 P_diff 挑窗，其在高分位的集中主要由选窗规则决定。 〔裁定：11-20 10:47 记录〕〔定义：F29:386–400、403–405；F29:30–36、157–166〕
285: 
286: **11.14　O14 独立冻结及 7b 凭据清单**　本登记独立复审、冻结。修改另发新版本、保留修订日志。7b 引用最后冻结版的版本与完整 SHA-256。以下为 7b 应核凭据；逐项列工件、SHA-256 和日期。
287: 
288: 1. 登记冻结版本、摘要与修订日志。
289: 2. dev 依赖诊断 D2 的执行及审定记录。
290: 3. 盲终拟合与无标签套用入口的版本及 SHA-256，各系统 N6 与 S 分存的两套 α、相应封存终拟合物及仅含 11.6 许可字段的运行日志。对每个有定义的臂核数值门槛（含合法选中的 +∞）及原网格号；未定义的 N6-1se 核状态、m、原因、空 SE／τ／编号及未记录所选动作率。
291: 4. 已封存的 P_diff 参数及未读其 dev 输出的声明。
292: 5. 预测器 checkpoint 摘要、第三模型与 Wayformer 次要复现方案在 AutoBot 的 confirmation 结果揭盲前锁定的回执（版本、时间与 SHA-256），以及重训所依赖的 WOMD 第三种子状态。
293: 6. 启封前须补办的登记。
294: 7. 冻结暴露设计版本与 SHA-256，第一、二层完成及 T3 终局回执（含七编号／26 日、3 个未认证日与已知城市敏感性）；第三层记“跳过”。冻结四个指标的定义、普查和配对敏感性的读法。
295: 8. 账本保留项目及预算。
296: 9. 11.21 的录制到锚点枚举器、时间网格与场景配置、键序列化、独立覆盖比较器四项绑定，换机时的 dev 子集及字节不一致处置，另列写入器摘要、机器标识及输入清单摘要（不列内容）。
297: 10. 4.2 日级带薄调用层的版本与 SHA-256、分析代码摘要及合成数据端到端测试凭据。
298: 11. 封存次序的记录：批准 → 受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签。
299: 12. 7b 批准前未读、未列 confirmation 数据或结果的声明。
300: 13. 明载批准人、时间及确切摘要集合的批准记录。
301: 
302: 独立冻结、文件命名均不构成启封批准。 〔裁定：11-20 10:47 记录〕〔定义：F29:420–444；Stage 2:424–430、440；策略登记:207–209〕
303: 
304: **11.15　O15 缺带、退化与不可计算**　缺带规则仅适用于 4.2 明列的双带量。原四参数也按以下缺带分支报告，只有有限点且两带均可用时按 Stage 2 及 4.4 的冻结措辞与情形④限定判读；原单带量沿用各自登记。点值有限就报告；严格超过 0 或 Δ 只是点值陈述，各对照沿用自己的参照范围。点值 NA 时各项 NA 并给原因。有限点值在两带均缺时列点值和两项原因，不出位置句；11.12 的固定表注照列。仅一带可算时列有限点及该带端点，标 “single nominal 98.75% band; paired reading unavailable”，并列缺失方法的名称及失败原因。不判四情形，正文不对 0 或 Δ 作“在带外”的陈述。固定句：
305: 
306: > Only the {day-resampling | cluster} band could be computed ({missing_band} band unavailable because {failure_reason}); no two-band reading is made.
307: 
308: 仅余日级带加 “this band assumes independent vehicle-days”；仅余聚类带加 “this band alone does not support a directional statement”。日级带的完整失败条件见 4.2，不并层、不填零。聚类在有效日上数车辆标识与日期，二者较小数 < 2 时不可算，正好 2 时 df = 1。方差边界按 4.3 区分 θ 与新增对比。θ 的 [g,g] 是可用带，打印两个相等的端点、零宽回退标记及单列次数；无论另一条带是否可用均附下列说明（冻结时逐字确认）。 〔裁定：11-20 10:47 记录〕〔定义：F29:454–470；Stage 2:218–223、237、259〕
309: 
310: > The frozen fallback gives a zero-width cluster band because the observed daily contributions have zero variation. Its width does not establish 98.75% coverage.
311: 
312: 示例（仅说明输出分支）：若 θ 的贡献恒为零、五个城市层各至少两日且有效编号和日期充足，点值为 0，原日级 SE 为零，聚类带为 [0,0]。列“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”、该例零宽回退计数 1、上述说明及 “single nominal 98.75% band; paired reading unavailable”。O15 固定句填为 “Only the cluster band could be computed (day-resampling band unavailable because the original day-level standard error was zero); no two-band reading is made.”，再列 “this band alone does not support a directional statement”。不作四情形或 0／Δ 带外陈述。同条件下新增对比恒为零时只列点 0 和两项原因（日级：原 SE 为零；聚类：三项最大值为零），不出位置句；适用的 O12 固定表注仍列。〔12:54 记录:20–29〕〔裁定：11-20 15:39 记录〕〔解决核对:66–68〕
313: 
314: **11.16　O16 候选池与强制弃权的分母**　按系统以全部合格可替换窗 N 为分母逐窗互斥归类：① 所需训练桶为空，无轴，投影不可测；② 桶非空但投影非有限或无法计算，强制弃权；③ 桶非空，float64 投影恰为 +0.0 或 −0.0，不用容差；④ 桶非空，投影有限且非零，具备 N6 去门动作资格，次正规非零值也在内。列四类计数并核和为 N，各列计数／N 及相应指示的日等权均值。并列非空桶窗数及条件零投影率 = ③／(③+④)，即零投影数 ÷ 桶非空且投影有限的窗口数。分母为 0 记 NA，正分母零分子为 0。S 的最佳分数未通过有限性检查的窗数在同一分母上并列，供解释 W-S 池。上述四类保持全 N 分母；按 6.3 的 12:19 裁定，W-N6 排序池在④上另要求 P_diff 有限，W-S 排序池在最佳分数有限的可替换窗上也要求 P_diff 有限。 〔裁定：11-20 10:47 记录〕〔定义：F29:484–496；C29:197–199（条件零投影率）〕
315: 
316: **11.17　O17 B1 的两组未调整参照**　按种子对分栏：留出栏并列调整后的 B1 和在 11.7 完全相同窗口上取的未调整 H 跨种子 Spearman（平均秩、窗口等权）。dev 历史栏明确标为 (1,2) = 0.851、(1,3) = 0.830、(2,3) = 0.823，标“dev、原支撑、登记前计算”。不计算两栏之间的差。逐对报 n，留出值按 11.5 的门槛显示。任一侧 H 为常量则该未调整相关 NA；调整与未调整值分别判定，一项 NA 不压下另一项的已定义值。 〔裁定：11-20 10:47 记录〕〔定义：F29:510–515；F29:30–36；PACKET_ROUND27.md:54〕
317: 
318: **11.18　O18 四个暴露指标的边际报告**　按 8.2 的四个指标分别将整车日归入见过／未见过。先报全体，再报每侧的日等权均值。两项策略量为 N6 − C-med 与 S − N6。校准背景行的归属按下段 12:19 裁定。每侧列唯一合格窗、录制、车日、不同车辆 ID、不同日期的数量及城市构成；每个系统在该侧至少 30 窗且 5 车日才显示点值，等号通过，不并格。不达门槛只列计数，空侧点值 NA；一侧被抑制不压下另一侧可显示的点。三系统均值须三者都有可显示的量，缺一则均值 NA，有抑制即抑制均值。
319: 
320: 〔裁定：11-20 12:19 记录〕　C-med − S0 仅在本登记的四个边际表中作校准背景行；配套暴露设计引用本登记。差 = 未见过 − 见过，正值表示未见侧较大。两侧均达显示门槛，且各自至少有两个该指标对应的不同单位（车辆指标数不同车辆 ID，日期指标数不同日期）才报差，恰有两个通过。若一侧只有一个对应车辆或日期，保留可显示的侧值，差标“单一车辆／日期侧，不显示”。〔问题单:17–19〕
321: 
322: 未知状态单列计数，不归入任一侧。同城训练日期指标如未能在封存前计算，整项比较 NA，不拿任一城市的 44/86 代替。只报点值，不给带。另作一张四指标联合支持表，各格只列不同合格窗、录制、车日、车辆编号和日期计数。四指标均取 8.2 的盲封车日标志，任一分量未知就在该分量保留“未知”，其余已知分量照录，每个车日只入一个联合格；边际表的未知只影响对应指标，不列联合分格结果。Stage 2 原有“日期是否曾见于 dev 或训练”的描述另表沿用。各侧城市与路线构成不同，本比较只作观察性描述。 〔裁定：11-20 10:47 记录〕〔定义：F29:529–539；C30:124；F30:193（仅联合计数与原有日期表）；Stage 2:240–241〕
323: 
324: **11.19　O19 M2 的跨车日供体选择**
325: 
326: 〔裁定：11-20 12:19、12:42 记录〕　7b 获批后，在共同的原始窗口索引上按系统执行以下步骤，供体图分别生成和封存。〔解决核对:45–51〕
327: 
328: 1. 受体为全部评分合格、可替换窗。由本系统封存的终拟合 N6 在选中设置下生成 30×2 预测残差。供体须评分合格、可替换、速度有限且该系统全部 60 个预测残差坐标有限。受体自身残差无需有限。
329: 2. 受体速度非有限，直接记 −1、弃权、相对有限基线的动作增量为 0，在无供体总数内单列速度无效数；该窗不进任何供体池。有限速度受体只借同一 P3 档、其他车日的供体，可同一车辆编号。三档为 v₀ < 0.5、0.5 ≤ v₀ < 5、v₀ ≥ 5 m/s。
330: 3. 每次以“本系统合格供体掩码加当前受体”调用绑定的 `first_donor`，向函数传原始 v₀，由函数形成 1 + |v₀| 排序键，仅保留当前受体返回的原索引。为自己的秩补入的受体不会因此成为别人的供体。批量实现须给出逐位相同的原索引；只在供体上调用或事后过滤共用候选的前 20 个均不足以实现本规则。
331: 4. 排序、并列、空池及原索引映回依下段。
332: 
333: cl259_core.py:243–255 的 first_donor 传入可替换窗的 P3 档、车日、1 + |v₀| 和窗口 ID；cl259_run.py:100–106 给出调用。cl240_core.py:101–118 的 donor_pools 先在同档中排除本车日，要求供体排序键 > 0（此处传入速度键，不用 J）。把该受体放回它自己的合格供体序列，按（速度键升序，窗口 ID 的 UTF-8 字节升序）排秩。候选按（与受体的绝对秩差，候选自身的秩，候选索引）升序；秩距并列取较低秩。每池最多 20 个（cl240_core.py:19、117），first_donor 只取池首并映回原窗口索引；空池为 −1。速度键并列用 ID、秩距并列用较低秩，这两步依代码执行。
334: 
335: 5. 供体可复用，空池记 −1 并弃权。取得供体时，将该系统的供体残差投影到受体轴上，使用受体步长；仅当投影有限、非零且绝对值严格超过封存的 N6 数值门槛才出手。受体轴或投影不可用则弃权，相对有限基线的动作增量为 0；C-med 独立必需故障依 2.1。各系统在接标签前分别核验并封存按原受体顺序的供体索引／−1、该映射的 SHA-256 及动作。依 1.6 逐系统报告无供体数、其中速度无效数、不同已分配供体数和单一供体的最大使用次数。按分配计数，不受随后是否过门影响；无分配时后两数均为 0。 〔裁定：11-20 10:47 记录〕〔定义：F29:555–566；cl259_core.py:243–255；cl240_core.py:19、101–118；cl259_run.py:100–106；DESIGN_CL290_v0_1.md:60〕
336: 
337: **11.20　O20 车日间分配差别**　对 N6、S 各自算录制内参照收益减系统级参照收益，正值表示车日内匹配参照误差较低。报配对点值和两条名义 98.75% 带；基于逐日配对差，三系统先平均每天的贡献再作带。仅对 0 判四情形，点值严格 > 0 才称正；文字受较宽带约束。缺带按 11.15。两种参照在每个窗口的选择都相同时，点值恰为 0、日级重抽退化，如实报告退化。对匹配成功的同系统同策略，另报共有出手比例 = 两种参照出手窗集合的交集数 ÷ 两者相等的匹配数；匹配数为零记 NA，匹配缺口依 6.3。系统级匹配仍为标题对照，正式推断仍关闭。 〔裁定：11-20 10:47 记录〕〔定义：F29:581–587；Stage 2:218–223〕
338: 
339: **11.21　O21 整份 H5 重建与逐键对账**　7b 批准前不打开、不列、不构建任何留出输入。获批后按封存切分清单的摘要，整份重建哈希选中的 243 段录制。另 631 段未选录制不构建，不拿来替补失败录制。整次构建只用一台机器，允许在同机按录制续跑。记录主机、CPU、操作系统及库版本。7b 前须绑定录制到锚点的枚举器、时间网格与场景配置、键的序列化、独立覆盖比较器四项的版本与 SHA-256。优先 dev 构建机；若不可用，批准前只在新机重建 dev 子集，对比字节及哈希，不读性能；所用 dev 子集的范围／摘要、字节不一致时如何处置均须在 7b 前预定，当前未核到定案。
340: 
341: 写入器 base_dataset_provenance_cl133.py，SHA-256 `651d30308687b7a7b72e28f8a3cb97b4f3824d9132df71b1b8ce534dee0d3af7`。移动距离豁免只给 sdc_id，非 ego 对象沿用原生过滤：原生条件适用的非 ego 车辆移动 < 2 m 排除，恰好 2 m 通过该条件。此条件与 0.5 m/s 速度切点无关。按完整场景处理全部预测中心及其他对象，保留写入器的原生退路，不按目标窗分别构建。候选 ego 资格与掩码原样调用 dev 的 eligibility_v1_0_1.py:217–253（ego_evaluation_eligibility，SHA-256 `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945`）；7a 窗口计数对应 cl78_window_counts_v2.py，见绑定表。按 1.1 将其 30 位评分掩码与 H5 权威评分位逐位逐键核对，另要求 30 帧全有效。记录候选覆盖、部分有效排除数与最终评分合格数，再算合格日、名额、切点。受保护写入器及资格检查可接触构建所需目标字段；动作与前向进程不得接触未来目标或误差。
342: 
343: 由已绑定枚举器从获批录制及冻结时网、场景配置独立导出期望键，不从 H5 或遍历既有 ego 清单反推。键由录制、锚点时间戳、轨迹标识确定，两侧按同一键序列化，分别查重复，按两个方向核对遗漏及多余；前向前出具独立比较器回执。按城市报请求／建成／失败的录制数及失败原因、候选／合格／可替换窗口数、有效车日数和无评估窗车日数；无窗日 NA。标签连接前有故障则停下记录，只修不涉及标签的构建故障，并在同一台机器上整份重建，不局部修补；连接后不得通过重建改变总体，如实报告故障。 〔裁定：11-20 10:47 记录〕〔定义：F29:602–627；Stage 2:75、109–128、145–149、234–238、440；REPORT_CL133.md:35；base_dataset_provenance_cl133.py:1000–1018；CL82_REPORT.md:65、273；eligibility_v1_0_1.py:217–253；cl78_window_counts_v2.py:238–256〕

======== FILE T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | sha256 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164 | lines 1-56 of 56 | governing: v1.1 version page ========
1: # nuPlan 留出录制第二轮登记 v1.1 版本页（冻结版）
2: 
3: **冻结于 2026-12-05 01:21（UTC+08:00）**，依据负责人 2026-12-05 01:19 的裁定（`cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md`）。留出登记 v1.1 由两个文件组成：v1.0 冻结件（`cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md`，SHA-256 `739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87`）与位移份额补充文本的冻结版（`cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md`，SHA-256 `d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052`）。第 1 节第 2 项所说在冻结时填入的文件名与完整摘要，即本段所列。正文与版本页候选 r8（`cl940_keyan2_heldout_v1_1_candidates_r11\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r8.md`，SHA-256 `92e62f553653274feb14241652cffe4a5e7ab0bc84f86278124519d3969e510e`）相同，改动有三处：本标题；本段；下面“候选稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。自该行之后，以下全文与候选稿第 2 行以后逐字节相同。正文里“未冻结”“草稿”“候选”等字样是候选稿的历史文字，冻结状态以本段为准。
4: 
5: 候选稿原文的抬头：nuPlan 留出录制第二轮登记 v1.1 版本页（候选 r8，未冻结）
6: 
7: 级别 3 - 本页冻结之后是 7b 引用的版本凭据；写错的代价是 7b 绑定的组成文件或修订项有误。本件自身不冻结任何文本：冻结要等负责人的冻结裁定。
8: Action: none
9: 写于 2026-12-05 01:14（UTC+08:00），统筹会话「科研（2）」。底稿是审查会话「模态翻转做强」的版本页草稿 [C01]。r8 替换候选 r7 [C13]，r7 与 r6 [C16] 都作废；更早的候选 r2 [C08] 也已作废。r8 相对 r7 的全部变动如下：标题里的版次；本段；第 1 节第 2 项改为绑定候选稿 r11；声明块里 C03 与 C13 改绑、新增 C16。r7 相对 r6 的全部变动如下：标题里的版次；本段；第 1 节第 2 项改为绑定候选稿 r10；第 2 节第 1 项列举新增描述量的一句；第 2 节末尾说英文句子的一句；声明块里 C03 与 C13 改绑、新增 C15。第 2 节的两句照 Codex 会话全文核查记录 [C15] 给的替换句改。除以上各处外，r8 与 r6 逐字相同。[N01]
10: 
11: ## 1 组成
12: 
13: 留出登记 v1.1 由两个文件组成，v1.0 原件保留、不改一字：[N02]
14: 
15: 1. 留出登记 v1.0 冻结件 [C02]。
16: 2. 位移份额补充文本的冻结版。它的内容取自冻结候选稿 r11 [C03]；冻结版的文件名与完整摘要在冻结时填入本页的冻结说明。[N02]
17: 
18: ## 2 修订日志（v1.0 → v1.1）
19: 
20: v1.1 相对 v1.0 的全部变动都是新增，列在下面四类里；v1.0 的臂、终点、读法、已登记的带及其目录、随机流、显示与缺带规则都不变。[N02]
21: 
22: 1. 新增描述量（标“看过 dev 收益之后设计的次要描述”）：两种位移 D′ 与 D″；A、G′、G″ 各自的窗口、录制与车日数；两个分点、两个组各自的权重份额和位移份额；G′ 对 x′ 和 x 的贡献、G″ 对 x 的贡献；V′、V″、V 与 C_x；各组和 A 每毫米位移的收益、两条约束的违反数、A 上的四格附表，以及安慰剂抽样次数、有限可报告带数和其中不含零的比例。定义见补充文本第 2、4、5、6 节。[N02]
23: 2. 带的点名范围新增三项：V′、V″ 与 C_x，各给两条名义 98.75% 带，另作一次批调用，不进入 v1.0 的十二项目录。V 与其余新增量只报点值。见补充文本第 3 节。[N02]
24: 3. 接入标签之前的封存项新增：S 所选动作的账本行号，S 与 N6 的出手标志，逐窗的 D′ 与 D″，两个分点，两个组的成员，四个份额，四格两个指标的逐窗取值，安慰剂的随机种子与假组成员，标签之前三项核对的结果；以及这些封存件与窗口键、账本摘要、录制－车日－城市映射的绑定。接入标签之前新增可读的是三项核对合并的通过或失败位，列入 7b 所绑定的无标签套用入口日志。出手集合为空时按通过处理；合并核对失败表明至少一个系统的 S 有出手，此时停止，不接标签、不展示明细。排查限于合成数据及 dev 已存产物，确需查看留出明细由负责人裁定。见补充文本第 2 节封存段、第 6 节及第 9 节第 6 条。[N02]
25: 4. 新增七项核对（标签之前三项，标签之后四项）及其在 7b 之前跑通的要求。见补充文本第 6 节。[N02]
26: 
27: 本补充不固定新增描述量的论文英文句子；固定的是这些量的中文含义、判读规则与门槛。v1.0 已冻结的措辞继续适用。[N02]
28: 
29: ## 3 7b 怎么引用
30: 
31: 本页与补充文本冻结、打时间戳之后，7b 引用本页的完整摘要，并核对第 1 节两个组成文件的完整摘要。冻结件第 11.14 节凭据清单第 1 项所说的“登记冻结版本、摘要与修订日志” [C04]，对 v1.1 即指本页。[N02]
32: 
33: ## 4 复审与裁定
34: 
35: 补充文本经跨家族终审一轮，结论为修订后可冻结 [C05]；终审意见的处置与 r3 的确认见统筹的两份记录 [C06][C07]；起草方对照冻结件全文的复核与统筹的两次把关见另三份记录 [C09][C10][C14]。负责人 12-05 00:00 的答复：第二种位移“只要代价不大，就可以登记” [C11]；论文英文句子先不定；对以 v1.1 的形式冻结答“可以，但是务必要检查清楚，不要有缺漏或者错误” [C12]。[N01]
36: 
37: ```claims
38: C01 | sha | T5\cl917_heldout_supplement_displacement_r3\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_DRAFT.md | d78498ce57af8d3a946611992c2c11079f77343e8c0d15f79509744ca8a44127
39: C02 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
40: C03 | sha | T5\cl940_keyan2_heldout_v1_1_candidates_r11\CANDIDATE_CL940_HELDOUT_SUPPLEMENT_DISPLACEMENT_r11.md | c9ad8286c4cca5ceaecae1834d441a51336f63b0714001e1f8b3ee1af6bf19ed
41: C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 288 | contains "登记冻结版本、摘要与修订日志"
42: C05 | sha | T5\cl915_autobot_independent_review\REVIEW_CL915_HELDOUT_SUPPLEMENT.md | f5b943374eab4c4015a72882f0deedfce89892e93571aa090e4ba64d02586721
43: C06 | sha | T5\cl916_keyan2_gate_review_heldout_supplement\GATE_CL916_REVIEW_HELDOUT_SUPPLEMENT.md | 4d1393c95b2010f73641e2c812ee9f31b72d1a06716f1360dfa2c02590b82fa9
44: C07 | sha | T5\cl918_keyan2_confirm_heldout_supplement_r3\CONFIRM_CL918_HELDOUT_SUPPLEMENT_r3.md | 0c1bbc5b29981d88d0b9b05d98dc76c79907c8cf7ea24d9ff23b5ec7f181ffe9
45: C08 | sha | T5\cl920_keyan2_heldout_supplement_candidate_r5\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r2.md | 9b6abf471f3e6af24ab6353d629746443d58fc9c2e991c36dabb748869a0342c
46: C09 | sha | T5\cl924_recheck_heldout_r5\RECHECK_CL924_HELDOUT_r5.md | 05a1f1751f157f41332f44005ca194aa61c479517a19b0cf3b9d08bcb5955a0c
47: C10 | sha | T5\cl925_keyan2_gate_recheck_and_erratum_check\GATE_CL925_RECHECK_AND_ERRATUM_CHECK_v2.md | 0538a9734d711d38299cad32ff937ac88c5bcd99f0c795430424b3324107db02
48: C11 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4762 | contains "只要代价不大，就可以登记"
49: C12 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4762 | contains "可以，但是务必要检查清楚，不要有缺漏或者错误"
50: C13 | sha | T5\cl937_keyan2_heldout_v1_1_candidates_r10\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r7.md | 3d4ab58c7a0e633df9f9bf58e5c10e5aa32d79c2a61d621720c9bd204824e8ac
51: C14 | sha | T5\cl932_keyan2_gate_check_of_cl928\GATE_CL929_CHECK_OF_CL928_v2.md | 893e18ecaaf9e0fa865d4e9f1147e99e78532f0c4ccb70d79b162af217754931
52: C15 | sha | T5\cl936_autobot_document_review\CHECK_CL936_WHOLE_DOCUMENT.md | d5f1b0ea38247c7c79e95770e8a41a4f2f734f261c45a3d3431e74688550d0ab
53: C16 | sha | T5\cl935_keyan2_heldout_v1_1_candidates_r9\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_CANDIDATE_r6.md | 676655c8e505967a1187f85e664eb79d87b59a2565ed4e9dc8e933e7a48b37e5
54: N01 | nocode | 本页的状态、底稿、复审与裁定的出处；不是对代码行为的断言
55: N02 | nocode | v1.1 的组成、修订日志与 7b 的引用方式；候选，未冻结
56: ```

======== FILE T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | sha256 d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052 | lines 1-175 of 175 | governing: v1.1 displacement-share supplement ========
1: # nuPlan 留出录制第二轮登记 v1.1 位移份额补充文本（冻结版）
2: 
3: **冻结于 2026-12-05 01:21（UTC+08:00）**，依据负责人 2026-12-05 01:19 的裁定（`cl943_keyan2_heldout_v1_1_freeze\RULINGS_2026-12-05_0119_heldout_v1_1_freeze.md`）。本件是留出登记 v1.1 的第二个组成文件。正文与候选稿 r11（`cl940_keyan2_heldout_v1_1_candidates_r11\CANDIDATE_CL940_HELDOUT_SUPPLEMENT_DISPLACEMENT_r11.md`，SHA-256 `c9ad8286c4cca5ceaecae1834d441a51336f63b0714001e1f8b3ee1af6bf19ed`）相同，改动有三处：本标题；本段；下面“候选稿原文的抬头”一行（原为一级标题，去掉了行首的井号）。自该行之后，以下全文与候选稿第 2 行以后逐字节相同。正文里“未冻结”“草稿”“候选”等字样是候选稿的历史文字，冻结状态以本段为准。
4: 
5: 候选稿原文的抬头：冻结候选稿 CL940（r11）：nuPlan 留出录制第二轮登记的补充文本——位移份额这组描述性次要量
6: 
7: 级别 1 - 一份未冻结的草稿；写错的代价是统筹按错的定义并入留出登记的补充，冻结前由跨家族终审与负责人的冻结裁定改正。本件不冻结任何文本，不放行任何运行或真值读取。
8: Action: none
9: 写于 2026-12-05 01:14（UTC+08:00），统筹会话「科研（2）」。r11 替换 r10 [C51]，r10 与 r9 [C48] 都作废。r11 相对 r10 的全部变动如下：标题里的版次；本段（改正 r10 同段里的一处定位，照 Codex 会话的核查记录 [C52] 给的替换句）；第 9 节第 1 条末句里“起草方与统筹没有找到”改为“统筹没有找到”（该记录把涉及起草方的这一部分列为核不到）；声明块新增 C51 与 C52。r10 相对 r9 的全部变动如下：标题里的版次；本段；第 0 节“与 r2 的差别”一段的首句与“改动所在”一句；第 3 节以“在表头点明系统或三系统日均”开头的段落里关于论文英文如何对应中文读法的文字；第 6 节“7b 之前”一段里说第二种位移的一句；第 9 节第 1 条的末句；声明 N02 的说明；声明块里 C48 改绑、新增 C49 与 C50。其中第 0 节两句、第 3 节一句与 N02 的说明照 Codex 会话全文核查记录 [C50] 给的替换句改；第 6 节与第 9 节的两句是该记录列为核不到的两句，由统筹收窄成可核的说法。除以上各处外，r11 与 r9 逐字相同。设计页为 r3 [C02]。更早的沿革见 r9 的同一段，另有 r3 [C24]、r4 [C25]、r5 [C37] 与起草方的复核记录 [C38]。[N01]
10: 
11: ## 0 范围、依据、与 r2 的差别
12: 
13: 范围：留出登记冻结件 [C03] 所管的 AutoBot 三个系统。不涉及 Wayformer 与 MTR 的留出轮。[N01]
14: 
15: 依据的裁定：台账记负责人 12-04 16:03 同意做强三步（统筹当时的转述，非逐字原话）[C39]，三步的第二步是 WOMD 与留出集读取前的登记补充文本 [C40]。19:13、20:34、21:02 三句的原话见台账快照 [C41][C42][C43]。第二种位移：负责人 12-05 00:00 答复“只要代价不大，就可以登记” [C44]；代价见设计页第 7 节（不增加标签访问，多封存几列逐窗标量，多一次三项的带批调用），起草方与统筹据此判断为代价不大，据此登记。英文句：同一答复定为论文句子先不定，记入写作备忘待定。版本：同一答复对以 v1.1 的形式冻结答“可以，但是务必要检查清楚，不要有缺漏或者错误” [C45]。[N01]
16: 
17: 起草方编制 r3 时按跨家族终审 [C23] 及统筹处置 [C06] 纳入八段意见及其替换句、增补句，并落实两处加强（第二种位移取两臂实际输出之差，第 6 节增加第 7 项核对）；负责人随后决定论文英文句子待定，本版第 3 节只登记中文含义、判读规则与门槛。起草方（审查会话「模态翻转做强」）逐条看过，没有反驳项：这些都是读取之后不能再定的口径，或现有核对抓不到的故障。r3 相对 r2 的改动在第 2 节第 4 项、权重与报告口径、封存段，第 3 节的门槛与当时的英文固定句，第 4 节边界情形，第 5 节，第 6 节第 1 至 7 项及第 7 节；后续版本沿革见本稿首段所引记录。r2 相对 CL912 的五处改动保留。[N01]
18: 
19: 起草方读了：留出登记冻结件全文（343 行）；统筹答复 CL911、把关记录 CL913 与 CL916 全文；跨家族终审 CL915 全文；WOMD 补充说明 05 冻结件全文。起草方没有读：Stage 2 登记与策略阶段登记的原文、CL259 与 CL253 的规格、留出侧带的薄调用层（尚未写成）、7b 的现有材料。本稿凡涉及这些的地方只引冻结件自己的表述。[N01]
20: 
21: ## 1 服务的句子与性质
22: 
23: 句子：选择的净收益贡献在它移动得远的窗口里，是否高于按位移份额分配的参照；在选择出手的窗里，它相对 N6 的那部分在两臂输出相距远的窗口里是否也如此。[N02]
24: 
25: 性质：次要描述，标“看过 dev 收益之后设计的次要描述” [C07]。不设状态，不与 Δ 比较，不参与主终点与关键次要终点的判读，正式总体推断保持关闭 [C08]。[N02]
26: 
27: ## 2 定义
28: 
29: 对每个系统，在冻结件第 1.1 节的评分合格全集上：[N02]
30: 
31: 1. 两个逐窗增量，照冻结件的配对与符号 [C09]：x′ 是 S 相对 C-med 的观测收益；x 是 S 相对 N6 的观测收益。登记的弃权按冻结件记零增量。[N02]
32: 2. 出手集合 A：S 出手的窗。三个超比例量都以它为总体。[N02]
33: 3. 第一种位移 D′：S 所选替换动作的 Top-1 输出与 S0 的 Top-1 输出之间，评分所用 30 帧的平均欧氏距离，单位 mm。冻结件规定 S 过门后把所选轨迹相对原生的位移加到 C-med 上 [C10]，所以 D′ 就是 S 的输出与 C-med 的输出之间的距离。[N02]
34: 4. 第二种位移 D″：S 的输出与 N6 的输出之间，同 30 帧的平均欧氏距离，单位 mm，在 A 内取。N6 在 C-med 上减去由决策时输入定出的步长 [C11]，所以 D″ 不用标签；N6 不出手的窗里 D″ 等于 D′。D″ 由两臂冻结代码实际给出的输出直接作差，不由位移与步长另行拼出。[N02]
35: 5. 约束（逐帧反三角不等式再取平均）：A 内每个窗，x′ 的绝对值不超过 D′，x 的绝对值不超过 D″。接入标签后逐窗检查两条，容差 1e-6 mm，报违反数；某一条的违反数不为零时，用到它的量不报并列原因。[N02]
36: 6. 两个大位移组。G′：A 内 D′ 严格高于该系统 A 上 D′ 的线性 80% 分点（`numpy.quantile` 线性插值）的窗；G″：A 内 D″ 严格高于该系统 A 上 D″ 的同法分点的窗。等于分点者不入组，组可为空。[N02]
37: 7. 份额，用冻结件的三级窗口权重 α [C12]：σ′ 等于 G′ 内 α·D′ 之和除以 A 内 α·D′ 之和，π′ 等于 G′ 内 α 之和除以 A 内 α 之和；σ″、π″ 把 D′、G′ 换成 D″、G″。[N02]
38: 8. 逐窗的量。z′ 等于 x′ 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）；z″ 等于 x 乘（是否在 G″ 内，减 σ″ 乘是否在 A 内）；为与 WOMD 补充说明 05 对照，另设 z 等于 x 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）。超比例量 V′、V″、V 是三者在全集上的三级等权均值。[N02]
39: 9. 出手部分的贡献。A 之外 x′ 为零，所以 A 对 x′ 的贡献就是已登记的 S − C-med，不另设量。A 之外 x 可以不为零（S 不出手而 N6 出手），所以另设 C_x：x 乘是否在 A 内，在全集上的三级等权均值。[N02]
40: 10. 三系统均值照冻结件：有共同支持的量先取当日三个系统贡献的平均 [C13]；三个系统都可用才给均值。各系统的组、分点与份额各自取值。[N02]
41: 
42: **权重与报告口径。** α 在每个系统的评分合格全集上按第 1.2 节一次确定；贡献是组内 α 乘有符号增量之和，组外记零。四格的权重份额和 D′ 份额均以本系统 A 为分母；每毫米收益是同组 α 加权增量之和除以同组 α 加权位移之和，分别标出所用的（x′,D′）、（x,D′）或（x,D″）。窗、录制、车日数、分点与违反数在均值行按系统顺序并列；可显示的份额与效率取三个同名系统值的算术平均，注明为系统描述。三系统贡献与带仍按共同车日逐日合成。[N02]
43: 
44: **标签之前封存。** 冻结件规定策略动作在接入标签之前生成并封存 [C14]。本补充要求把下列各项与动作一起、在接入标签之前按系统封存并记摘要：S 所选动作的账本行号，S 与 N6 的出手标志，逐窗的 D′ 与 D″，两个分点，两个组的成员，σ′、π′、σ″、π″，第 5 节两个指标的逐窗取值，第 6 节安慰剂的随机种子与假组成员，以及第 6 节标签之前的核对结果。封存清单并入 7b 的账本保留内容 [C15]。[N02]
45: 
46: 各系统以共同合格全集的有序窗口键、系统／动作账本摘要及录制－车日－城市映射绑定封存件，关联可复算 α 的计数与代码版本；未出手行号记 −1。7b 前只绑定清单、规则、程序及既有 dev／合成核对凭据，留出实值在 7b 后至唯一标签连接前生成并封存；此前不展示成员、份额、动作率或可识别全弃权的状态。读取后按显示规则只报登记汇总。[C03][N02]
47: 
48: ## 3 带、判读与措辞
49: 
50: 带：V′、V″ 与 C_x 各给冻结件的两条名义 98.75% 带（城市分层的日级学生化重抽带与车辆标识／日期双向聚类带），方法、参数与可用性规则照冻结件第 4.2、4.3 节，标“名义、对这些对比未验证”。V 只报点值。冻结件的带的范围是逐项点名的 [C16]，本补充点名把这三项扩进去。新扩入的三项在第 4.3 节里按“新增双带对比”一支处置，不用原四参数的零宽回退 [C46]。[N02]
51: 
52: 批调用与随机流：这三项另作一次批调用，不进入冻结件的十二项目录 [C17]，不改该目录的签名、索引束与随机流。本批的规则与冻结件对新增双带对比的规定相同 [C18]：每项含三个系统与共同支持的三系统均值；车日签名去重后按 Python `repr` 排序；本批新建一个 PCG64(20261021) 随机流，按序为每个签名取一束索引并记摘要。薄调用层的版本与摘要由 7b 绑定。份额在带的计算里是常数。[N02]
53: 
54: 判读只对 0，照冻结件的口径：参照值等于任一端点算在带内，文字受较宽带约束 [C19]；点值与 0 的比较写“超过”或“未超过”；点值有限且两条带都可用时才按带判读；缺带照冻结件第 11.15 节的格式，不写方向。[N02]
55: 
56: 门槛：已登记的 S − C-med 点值有限、两带可用且 0 在两条带下方时，才对 V′ 给读法；V″ 的门槛是 C_x，条件相同。门槛未满足时只报该门槛量的实际点值、可用带及原因，写“未满足正净贡献读法门槛”，不给对应 V 的方向句；门槛通过后，V 自身仍须点值有限且两带均可用才判四种位置，缺带沿用 11.15。[N02]
57: 
58: 读法（登记的是下列中文含义；英文句子本补充不固定）：[N02]
59: 
60: - 0 在 V′ 的两条带下方：大位移组的选择净收益贡献高于按其位移份额分配的参照。
61: - 0 在 V′ 的两条带上方：大位移组的选择净收益贡献低于该参照。
62: - 其余：方向未定，报点值；0 在一条带外时另列冻结件第 3.4 节对应的位置句。
63: - V″ 的三句同上，把“选择净收益贡献”换成“选择出手的窗里 S 相对 N6 的净收益贡献”，把“位移份额”换成“两臂输出距离的份额”。
64: 
65: 在表头点明系统或三系统日均，注明全体合格窗三级权重；两带各自标注名义 98.75%、对该对比未验证；V′ 对应 S 与 C-med 的距离及相应净收益，V″ 对应 S 与 N6 的距离及相应净收益；缺带时用 11.15。英文句子不在本补充里固定：负责人 12-05 00:00 定为论文句子先不定。终审给过三句英文（终审记录第 6 段 [C23]），留作写作时的参考，不属登记内容。论文英文逐项对应上述中文读法。门槛未通过时只报告门槛量及原因；门槛通过、相应点值有限且两带均可用时，才按零的位置写方向句或方向未定句。缺带或点值不可用按第 11.15 节报告，空组及显示受抑制时按本补充第 4 节处理。措辞不超出冻结件第 4 节的口径。[N02]
66: 
67: 比例参照是比较参照，不是几何定律。任何一句都不写“几何必然”或“位移所能解释”，不说模态跳变是原因。三系统均值的方向不必在每个系统里都出现。一个恒等关系可用于正文：在一个系统里，V′ 大于零等价于 G′ 内每毫米位移的 x′ 收益高于 A 整体的每毫米收益；V″ 对 x 与 D″ 同理。[N02]
68: 
69: ## 4 报什么
70: 
71: 按系统与三系统均值：A、G′、G″ 的窗数、录制数与车日数；两个分点；π′、σ′、π″、σ″；G′ 对 x′ 与对 x 的贡献，G″ 对 x 的贡献；C_x 的点值与两条带；V′、V″ 的点值与两条带，V 的点值；各组与 A 每毫米位移的收益；两条约束各自的违反数。[N02]
72: 
73: 显示门槛：冻结件第 11.5 节为两张难度表定了“至少 30 窗且 5 个车日才显示数值” [C20]；本补充借用这个门槛，用于组内的量与第 5 节的四格，不足时只列计数。三系统均值要三者都可显示。[N02]
74: 
75: 边界情形：在全集必需输入有效时，空 A 的 C_x 与各空组零扩展贡献为 0，分点、π、σ 和对应 V 类量为 NA；A 非空时分别判定 D′、D″，各自零总质量只使依赖该质量的份额 σ、每毫米比值及对应 V 类量为 NA，π 仍由权重计数决定。某组为空而份额有定义时，该组贡献及相应 V 为 0，不给方向句；只有 G 与 A 的加权位移分母都为正时才表述效率恒等关系。每个量独立判可用和显示，缺一系统仅使依赖它的三系统量不可用；不换分母、不补窗、不重连。组内或四格数值按本系统该量实际支持执行 30 窗且 5 车日，计数保留，抑制时不以文字泄露该格数值。[C03][N02]
76: 
77: ## 5 描述性附表
78: 
79: 在 A 上按两个无标签指标分成四格：所选动作自己的最高概率模态编号是否不同于 S0 的；所选动作的 Top-1 输出最近的 S0 原生模态是否不同于 S0 的最高概率模态。各格报窗数、录制数、车日数、权重份额、D′ 的份额、对 x′ 与 x 的贡献、每毫米位移的收益。只给点值。[N02]
80: 
81: Top-1 均按原账本概率首个最大模态；最近原生模态按 30 个评分帧的二维欧氏距离均值取最小，并列取原生模态最小编号。A 内权重份额与位移份额分别以该系统 A 的总权重与总加权 D′ 为分母；四格保留点值层级。[N02]
82: 
83: ## 6 核对
84: 
85: 接入标签之前，在留出集封存的动作上做并封存结果：[N02]
86: 
87: 1. 分组方向：每个系统两个组非空时，组内位移的最小值严格大于分点，A 内其余窗的位移不大于分点，σ 不小于 π。应失败的情形：把大位移组错取成同样大小的小位移组。[N02]
88: 2. N6 不出手的窗里 D″ 与 D′ 相差不超过 1e-9 mm。应失败的情形：把 N6 的步长加到了 S 的输出上。[N02]
89: 3. 安慰剂的假组：在 A 内按封存的随机数无放回等概率抽与 G′ 同样大小的假组 200 次，成员封存。[N02]
90: 
91: 对第 1 至 3 项的增补：两种位移各自在 A 上独立求分点并核对全部成员是否恰等于严格高于分点的窗口，非空组再核对 σ≥π；空组也核验无一窗超过分点。第 2 项的负例是在 A 内 N6 弃权窗违规施用非零步并使两距离不同。每系统按冻结窗口键的 UTF-8 字节序排列 A，以 PCG64(SeedSequence([20261204,914,系统序号])) 独立生成 200 次等概率不放回子集，系统序号按冻结三系统顺序取 1、2、3，各次之间允许重复。[N02]
92: 
93: 标签之前三项核对的处置：三项的明细与假组成员只封存、不展示；接入标签之前可读的是一个合并的通过或失败位，它列入 7b 所绑定的无标签套用入口的日志边界 [C47]。出手集合为空时三项按无可核对记通过。失败时停下报告，不接标签，不展示明细；排查限于合成数据与 dev 已存产物，确需查看留出明细时由负责人裁定。失败位本身说明至少一个系统的 S 有出手，这一点记入披露 [C32]。[N02]
94: 
95: 接入标签之后：[N02]
96: 
97: 4. 锚点：x′ 与 x 在全集上的均值与聚类带，和冻结件已登记的 S − C-med 与 S − N6 的点值与聚类带相差不超过 1e-9 mm。对每系统及共同支持均值，先逐日按城市、车日键比较完整签名与两个既有对比的配对日贡献（绝对差 ≤10⁻⁹ mm）；签名错位按 4.2 完整性失败。用既有目录该签名的原束复算锚点，核对可用状态及可用日级端点；若另以新批合法束展示日级带，仅当束摘要相同时要求端点一致。聚类带独立核对可用状态及可用端点；同一原因的统计缺带按原规则报告。锚点和安慰剂均不增加或推进两个登记目录的随机流。应失败的情形：把三级权重换成窗口等权。[C03][N02]
98: 5. 第 2 节第 5 项两条约束的违反数为零。应失败的情形：所选动作的行号错一位。[N02]
99: 6. 安慰剂：对第 3 项的每个假组重算份额与 V′，只算日级带，报带不含零的比例；它是描述，不设通过线。[N02] 每系统各假组在重抽中固定，份额用同一系统 A 的加权 D′ 总和作分母，复用核实签名的全集日级索引束；列抽样次数、有限可报告带数及其中不含零的比例，分母为零记 NA。只作描述。[N02]
100: 7. 算式：逐系统 V′ 等于 G′ 对 x′ 的贡献减 σ′ 乘 S − C-med 的系统点值，V″ 等于 G″ 对 x 的贡献减 σ″ 乘 C_x，V 等于 G′ 对 x 的贡献减 σ′ 乘 C_x，相差不超过 1e-9 mm。应失败的情形：把 σ′ 用到了 V″ 上。[N02]
101: 
102: 7b 之前：脚本定稿并记摘要，七项全部跑通。第一种位移一路在 dev 的已存结果上跑（未修正基线的 S-PI-med，已有交付可对 [C21]）。第二种位移不在已交付的那份 dev 结果里，用替身数据跑：替身里要有 N6 出手与不出手两类窗、与 S 输出不同的 N6 输出，以及由合成的标签算出的增量，使第 2、5、7 三项各有一个通过的情形和一个被检出的情形。dev 上的演练限于重用已交付的未修正基线产物与合成数据，不为此在 dev 上重跑选择或 N6，也不构成在修正后基线上做新 dev 比较的豁免。[N02]
103: 
104: ## 7 版本
105: 
106: 冻结件写“修改另发新版本、保留修订日志” [C22]。本补充与原冻结正文组成留出登记 v1.1；保留 v1.0 原件。v1.1 的版本页逐项记录新增描述量、三项双带扩围及标签前封存项，固定 v1.0 与本补充的完整摘要；独立复审并冻结、打时间戳后，7b 引用 v1.1 版本页及其完整摘要并核对两个组成文件。[N02]
107: 
108: ## 8 不登记的量
109: 
110: 过半量；按收益幅度造的参照；按窗数份额的富集量；S_proj；以“S 与 N6 至少一方出手的窗”为总体的超比例量。[N02]
111: 
112: ## 9 披露
113: 
114: 1. 五分之一分组、两种位移与超比例量这个统计量，是看过 nuPlan dev 的探索性结果之后选的：未修正基线、S-PI-med、三系统平均，位移最高的五分之一占位移份额 60.7%、承载收益 71.6%（组贡献 6.376 mm 除以出手贡献 8.899 mm），超出部分 0.946 mm，名义 98.75% 日级带 0.110 至 1.781；S-PI-mean 的带含零 [C33]；第三个系统的点值为 −0.019 mm，带 −1.114 至 1.076 [C26][C27][C28][C29][C30][C31][C34][C35][C36]。实测值与带端点取自执行方原始报告；收益份额由组贡献除以出手贡献得到，带的名义水平按登记，端点向外取整。修正后基线上，dev 已有的是 S 的整体增量读数（S − C-med、S − N6 等 [C49]）；这组位移份额的量，统筹没有找到它在修正后基线上的 dev 读数，也没有穷举全部 dev 产物。[N03]
115: 2. 第二种位移在 WOMD 补充说明 05 里没有登记（那里读取后不能重建）；留出集上它能在标签之前算出，所以在这里登记。V 是为与 WOMD 对照而保留的点值。[N02]
116: 3. S 不出手而 N6 出手的窗不在本补充的总体里；这些窗对已登记的 S − N6 有贡献，本补充不对它们作分解。[N02]
117: 4. 留出集的合格车日数在登记时未知，分辨力不能事先给定。[N02]
118: 5. 英文句子没有在登记时固定（负责人 12-05 00:00 的决定）；登记固定的是中文含义、判读规则与门槛。[N02]
119: 6. 标签之前三项核对的合并位在接入标签之前可读。它为“失败”时，说明至少一个系统的 S 有出手；这是失败分支带出的信息，登记时已知并在此披露。[N02]
120: 
121: ```claims
122: C01 | sha | T5\cl914_heldout_supplement_displacement_r2\DRAFT_CL914_HELDOUT_SUPPLEMENT_DISPLACEMENT_r2.md | fde8a69c1b562020eae0b1892d36ce7254ef4f9ee1bef1cd0ff56a98d3b57f2e
123: C02 | sha | T5\cl924_recheck_heldout_r5\DESIGN_CL924_HELDOUT_DISPLACEMENT_SHARE_r3.md | 3e8564e75d569972dbb18ea1f3f507a5415cdaab0535a4af063e378d197e4480
124: C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
125: C06 | sha | T5\cl916_keyan2_gate_review_heldout_supplement\GATE_CL916_REVIEW_HELDOUT_SUPPLEMENT.md | 4d1393c95b2010f73641e2c812ee9f31b72d1a06716f1360dfa2c02590b82fa9
126: C07 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 15 | contains "看过 dev 收益之后设计的次要描述"
127: C08 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 99 | contains "不称置信区间"
128: C09 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "S − C-med 为描述量"
129: C10 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 64 | contains "过门才把所选轨迹相对原生的位移加到 C-med"
130: C11 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 62 | contains "在 C-med 上减去对应的 κ 倍步长"
131: C12 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 21 | contains "合格车日等权，再取三个系统的算术平均"
132: C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 54 | contains "三系统才先按同日合成贡献"
133: C14 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "用冻结参数生成策略动作"
134: C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 185 | contains "账本的保留内容、预算及其余安排在 7b 定"
135: C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 101 | contains "本轮显式扩围"
136: C17 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "目录范围为十二项"
137: C18 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 105 | contains "从本批新建的同一个 PCG64(20261021) 随机流"
138: C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 115 | contains "以较宽带约束文字"
139: C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 217 | contains "至少 30 个合格窗口且至少 5 个各含一窗的车日才显示数值"
140: C21 | sha | T5\cl903_gate_cl900_delivery\GATE_CL903_CL900_DELIVERY.md | eda455c2262f3cf04fdacba5b9ee89f3e8ee7f21f8bbe25a286fa61c54807635
141: C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "修改另发新版本、保留修订日志"
142: C23 | sha | T5\cl915_autobot_independent_review\REVIEW_CL915_HELDOUT_SUPPLEMENT.md | f5b943374eab4c4015a72882f0deedfce89892e93571aa090e4ba64d02586721
143: C24 | sha | T5\cl917_heldout_supplement_displacement_r3\CANDIDATE_CL917_HELDOUT_SUPPLEMENT_DISPLACEMENT_r3.md | 21ab26610ed6502b93c8626d4952b269b551ddd415b5adf9439b51d0a8b596d6
144: C25 | sha | T5\cl919_keyan2_heldout_supplement_candidate_r4\CANDIDATE_CL919_HELDOUT_SUPPLEMENT_DISPLACEMENT_r4.md | 170da0a9d65b85f019256fd7274fe8520e9329b824a85824fb1f75ae81c31e02
145: C26 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "60.716395%"
146: C27 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "6.37560551"
147: C28 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "8.89886709"
148: C29 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.94577998"
149: C30 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "0.11092149"
150: C31 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-0.01878722"
151: C32 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "选出的行是否全不出手"
152: C33 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 46 | contains "-0.33204906"
153: C34 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 29 | contains "1.78063847"
154: C35 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "-1.11324268"
155: C36 | line | T5\cl900_excess_over_displacement_bands\exec\REPORT_CL900.md | 26 | contains "1.07566823"
156: C37 | sha | T5\cl920_keyan2_heldout_supplement_candidate_r5\CANDIDATE_CL920_HELDOUT_SUPPLEMENT_DISPLACEMENT_r5.md | 5f279456e6ca423921acaa8a6c88f60f9c087693b5a25c9fa1838dfa53732d1a
157: C38 | sha | T5\cl924_recheck_heldout_r5\RECHECK_CL924_HELDOUT_r5.md | 05a1f1751f157f41332f44005ca194aa61c479517a19b0cf3b9d08bcb5955a0c
158: C39 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4459 | contains "同意做强三步并尽快排期"
159: C40 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4467 | contains "WOMD 与留出集读取前的登记补充文本"
160: C41 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4609 | contains "负责人 19:13 原话"
161: C42 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4635 | contains "负责人 20:34 原话"
162: C43 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4658 | contains "负责人 21:02 原话"
163: C44 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4762 | contains "只要代价不大，就可以登记"
164: C45 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4762 | contains "可以，但是务必要检查清楚，不要有缺漏或者错误"
165: C46 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 113 | contains "新增双带对比依 10:47 规则在最大值 ≤ 0 时聚类带不可用"
166: C47 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "7b 绑定盲终拟合与无标签套用两个入口的版本"
167: C48 | sha | T5\cl935_keyan2_heldout_v1_1_candidates_r9\CANDIDATE_CL935_HELDOUT_SUPPLEMENT_DISPLACEMENT_r9.md | 292a4c7837bc957a21e3d566274090a407612a73d120b525e8a5de9a23cd2754
168: C49 | line | T5\cl922_keyan2_dispatch_recheck_heldout_r5\LEDGER_SNAPSHOT_20261205_0010.txt | 4477 | contains "S(F0) − C-med +7.620"
169: C50 | sha | T5\cl936_autobot_document_review\CHECK_CL936_WHOLE_DOCUMENT.md | d5f1b0ea38247c7c79e95770e8a41a4f2f734f261c45a3d3431e74688550d0ab
170: C51 | sha | T5\cl937_keyan2_heldout_v1_1_candidates_r10\CANDIDATE_CL937_HELDOUT_SUPPLEMENT_DISPLACEMENT_r10.md | c9dd426efd4b436ee34362af35cfafb7f61db056f3464a67f903e9f0e71299c9
171: C52 | sha | T5\cl939_autobot_revision_review\CHECK_CL939_r10.md | 0020f46adb3a959544c4ac010bd438aaec99d8837fba3c854fcc780cc5e75284
172: N01 | nocode | 草稿的状态、范围、依据的裁定及其出处、对把关意见的处置、已读与未读的文件；不是对代码行为的断言
173: N02 | nocode | 建议登记的量的定义、封存项、带、读法、报告项与核对；本件是未冻结的草稿，冻结登记原件按摘要绑定，部分条款另有逐行声明。
174: N03 | nocode | 开发集依据的披露：实测值与带端点按行绑定执行方原始报告；收益份额由报告中的两项贡献相除，带的名义水平按登记。
175: ```

======== FILE T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | sha256 032201e7e82d70e27cc6e5dc94ecb1335199d2fc0821520760307448984eb252 | lines 85-110 of 246 | governing: blind-final-fit spec v0.2, items 6-8 region (item 8 at 104) ========
85: Use the scoped exception in `R:131–133,175,224,291` and the once-only ruling in `RULINGS_2026-11-19_2115_round27.md:40`. In the authorized development pass form one row for each scorable replaceable window on the 40 days, sorted by UTF-8 window ID. Use exactly §1's first 20 columns. Its target is this seed's **native** S0 Top-1 J in mm divided once by 100, cast to FP32 for MSE. Use the same 30 scoring times and stored S0 mode, before any C-med correction. For this target use the S0-only path of `scoring.py:31–41,74–96` and its bound `ego_scorer.py:94–119`: first maximal mode, float64 2D Euclidean distances and 1000·fsum(distances)/30. Use the original unrounded S0 and target rather than reconstructing y from E. `cl240_core.py:49–62` uses a NumPy reduction for CL259 swap gains. Preserve that reduction in S selection and the registered native scorer for the P_diff target. No candidate-action row, swap label, S0 model summary, extra v₀ column, fold indicator or other seed's target enters the network.
86: 
87: For window w in recording r on day d the unnormalized share is 1/(number of evaluation recordings on d × number of evaluation windows in r). Compute denominators on the full evaluated population before removing nonreplaceable rows. Normalize the retained shares once by their total (fsum). There is no factor 1/(14L), and no renormalization per recording/day. Zero total stops the fit. `P:92,124–134`, `162/core.py:98–110,427–457`. Use the policy standardizer on the whole training table: float64 weighted population mean and SD, mask SD<10⁻⁶, safe divisor 1 for masked columns, clip standardized values to [−10,10], force masked columns to zero and cast to FP32. This differs from the unweighted exact-zero ridge rule. `162/core.py:387–424`.
88: 
89: Use `derived_seed(s,5,5)=100s+55`, respectively 2026100655, 2026100755 and 2026100855. Reuse `stream_seeds` verbatim for init (SeedSequence [seed,1], uint64 state reduced modulo 2⁶³) and sampling (PCG64 with SeedSequence [seed,2]). CPU initialization through fork_rng/manual_seed precedes transfer to device. Preserve `setup_torch` deterministic algorithms, highest float32 matmul precision, TF32 disabled and cuDNN benchmark off. The historical real G_direct launch used CUDA, four CPU threads and CUBLAS_WORKSPACE_CONFIG=:4096:8 (`REPORT_CL231.md:47,73`). Bind the actual runtime before the single fit. Per step, sample 8192 window rows with replacement, in original order of draws, via uniform PCG64, cumsum of the normalized shares and right search at u·CDF[-1] clipped to the last row. Use ordinary batch mean squared error with no second weighting. Network is LayerNorm(20) → Linear(20,64) → SiLU → Linear(64,32) → SiLU → Linear(32,1). AdamW has constant lr .001, betas (.9,.999), eps 10⁻⁸ and weight decay .0001. Zero gradients, backward, no gradient clipping, optimizer step. Save after precisely the 3000th update. `162/core.py:343–424,464–501`, `A2:7–10`.
90: 
91: Differences from G_direct extend beyond the target and d. Replace TrainTable and the 111-column action input, remove action-row offsets and within-window division, use all days once, and remove intermediate budgets, validation, prediction on dev, best-action reduction and threshold selection. A training batch forward and loss are necessary to differentiate MSE. They remain transient inside the worker. Only internal finiteness is checked. No loss/step pair, TensorBoard event, progress statistic, accuracy, correlation, prediction vector, or secondary dev pass is emitted or archived. The sole snapshot supplies §3's network. The inherited regressor converts its prediction back to mm by multiplying by 100 after FP32 inference and float64 conversion (`P:125`, `162/core.py:556–573`). Apply the frozen model only on authorized held-out inputs. The ban on reading P_diff's dev output continues after the held-out read.
92: 
93: ## 6. Label-free apply · after 7b only
94: 
95: **Entry contract.** Accept the approved input-manifest digest, protected builder/eligibility receipt, common ordered eligible window and action keys, day/recording grouping and decision-time cache/feature columns, three checkpoint-bound label-free ledgers, and the sealed parameter/reference bindings. The consumer receives only approved data, projected into a label-free input directory. It must have no read handle or filesystem permission to the source H5, scenes with future targets, dev truth, unlocks, scores, offline action labels, or any ground-truth join. The builder and eligibility checker are distinct from the process that decides. Prove both the producer's field projection and the consumer's actual read set for the bound implementation. Calling a feature “label-free” or passing a column mask after loading the whole H5 is insufficient. `R:19,27,175,298,339–343`.
96: 
97: 1. After recorded approval, the protected builder processes the 243 hash-selected recordings on one machine, whole scenes, all centers. Use the CL133 writer bound in the source register, and the R:341 eligibility_v1_0_1.py identity `0de573016638ddb4315b7961d1611565926fba933c0290946f9846e9f2727945` for ego_evaluation_eligibility (lines 217–253). CL133 exempts only the SDC from the native vehicle movement filter. Other vehicles to which it applies are excluded for movement <2 m, with equality passing. Bind writer, input manifest and host, plus the independent recording-to-anchor enumerator, grid/scene config, key serializer and coverage comparator. Independently enumerate expected recording/anchor/track keys, reject duplicates on each side and compare both directions before forward. The protected checker applies the registered ego eligibility, checks its 30 scoring bits against H5 for each key, and requires all 30 valid. Send only safe keys and qualification flags. Record regulated coverage and partial-valid exclusions privately before quotas or strata. No fallback recordings. `R:19,296–298,339–343`, `base_dataset_provenance_cl133.py:1000–1018`.
98: 2. Build the decision-time cache using only approved object histories/masks, current positions, map/identity fields used by the predictor and registered action construction. CL131's explicit H5 field allowlist excludes future, trajectory type and difficulty. Bind predictions to checkpoint, model source, cache/header digest, action semantics, batch and store. Verify S0 plus ordered legal deletion/swap identities and the common window IDs across systems. Produce F0 and its first 20 columns from the same contexts and S0 summaries as §1. Legacy feature CLI requires a dev folds file and enumerates a dev corpus. Implement the held-out transform from its pure column functions; no invented folds for new days. The CL131 closed-split guard requires an explicitly authorized 7b entry, never a renamed split or a dev unlock. `common.py:20–37,49–77`, `cache_build.py:28–43,162–245`, `model_adapter.py:34–63,85–116`, `ledger.py:34–38,77–121,137–171`, `features_v1.py:198–235,311–329`.
99: 3. Apply C[∅] to all scorable S0 trajectories using stored cuts, support and medians. On replaceable windows compute N6/S r̂ from their own sealed standardizers, intercepts, coefficients and α bindings. Apply §2's selected numeric gates, with no fold fit, threshold, scaler or speed-decile recomputation. C-med is the common fallback when a policy abstains. N6-1se uses the N6 field with its own τ if defined. M1 reuses N6's actual action mask and c₆, replacing c₆ on acting rows with (κ* · (b/g(r̂)))r̂ when g>0, where g=1000·meanₜ‖r̂ₜ‖. At g=0 retain c₆. S uses only the recipient's own entire legal swap menu. Keep S's first-best action even for the ungated W-S reference. `cl290_run.py:777–802`, `cl248_core.py:42–52`, `R:58–66,121,135`.
100: 4. Build M2 maps **per seed**, on the common original index array, from the frozen N6 prediction for that seed. A donor must be eligible, replaceable, finite-speed and finite in every one of its 60 r̂ coordinates. A recipient's own r̂ need not be finite. Invalid recipient speed gives −1. For each finite-speed recipient call `first_donor(tier,day,raw_v0,window_ids,donor_mask ∪ {recipient})` and retain that recipient's original index result only. Same P3, different day, possibly same vehicle. The function forms 1+|v₀| once, sorts admissible donors plus recipient by (key, UTF-8 ID); pool order is (absolute rank distance, lower rank, original tie order), cap 20, take first. No donor gives −1. Donors can be reused. Use donor r̂ with recipient V and b, require finite nonzero projection and |p|>τ_N. No axis/donor/action gives baseline. Seal each original-index map, its own SHA and the counts of unassigned, invalid-speed unassigned, distinct assigned donors and max reuse before gating. Never prefilter a shared top-20. `cl259_core.py:243–255`, `cl240_core.py:101–118`, `R:324–335`.
101: 5. Score P_diff on held-out replaceables. For each seed's W-N6 pool require a finite difficulty and a valid ungated signed N6 action. Classify all eligible replaceables into empty axis layer, occupied layer with unavailable/non-finite projection, exact signed zero, or finite nonzero. Preserve the all-replaceable denominator and count/rate denominators of R:314. For W-S require a finite own-menu best S score and finite difficulty. A missing donor or N6 projection has no bearing on S. A missing difficulty affects only its required uses. The legacy `162/core.py:565–572` prediction wrapper stops the whole batch on one non-finite output. Apply must preserve the other windows' scores and use the registered per-window exclusion for a matching-only missing score. For each policy take n from its own actual batch actions and nᵣ from its own actions in each recording. Select from the respective pool by descending P_diff, breaking ties in UTF-8 window-ID byte order, once over the full system and separately within recording. Each selected reference uses that policy's ungated action on the selected window. Zero quota gives an empty selection. Insufficient candidates seal requested/available/shortfall and make that match and dependent allocation contrast unavailable. Retain actual strategy actions. A-S fixes S's actual gate and the full legal menu for later exact equal-probability gain averaging. No realized gain needed to seal it. `R:135–145,314`.
102: 6. For P_diff, form window-equal type-7 .2/.4/.6/.8 cuts on finite scores of eligible replaceables **per system in this batch**. Use right-closed quintiles (x≤c₁ in Q1), repeated cuts leave empty bins, all equal → Q1/degenerate, empty support → NA. Seal assignments, unavailable counts and counts by quintile × L bands 1–26, 27–52, ≥53. Actual J and paired-J cuts belong only to the later label join. These descriptive cuts have no role in policy gating. `R:149,213–217`.
103: 7. Include the previously frozen descriptive H_cv, G_direct and P_del policies and any registered first-round reference/diagnostic actions required by the same read. Use the original own-system weights/standardizers, budgets and numeric thresholds. H_cv chooses the admissible occupied slot with greatest closest-approach distance and candidate with smallest distance, abstains if unavailable, and applies its stored gate. G_direct takes the first maximal predicted legal swap, P_del the first maximal deletion, each with its own gate. Preserve the registered forced G_direct and τ=0 H_cv definitions where required. CL231's own final weights and standardizers stayed on 241, with hashes in its run inventory. Do not substitute the label variants or rerun their training. `P:102–113,209`, `R:68,74`, `REPORT_CL231.md:138–144`.
104: 8. Before **one** label join, seal the ordered keys, eligibility/coverage and cross-system identity evidence, native and corrected prediction/action identities and fields sufficient for the registered losses, gate scores and actions per arm, P_diff scores and cuts/cells, both W pools, quotas/deficits/selections and ungated actions, A-S gate/menu, per-system M2 maps/digests, registered diagnostic counts, per-day exposure flags and both historical-hit key scales from the separately bound exposure pipeline. Mark undefined and unavailable outputs distinctly. Bind each required artifact to these exact inputs/versions/digests and seal time. No label-triggered changes to the denominator, mapping, cell, action or reference. `R:27,143,215–217,296–299,335`. Retention and budget for held-out ledgers are for 7b.
105: 
106: The evidence list in R:286–300 also requires the dated registration and revision history, D2 decision, P_diff no-dev-output statement, predictor/replication locks, outstanding registrations, exposure receipts, ledger budget, builder/coverage and inference-layer bindings, seal sequence, no-prior-confirmation-access declaration, and named approval over the exact digest set. This draft supplies neither the external prerequisites nor an approval.
107: 
108: ## 7. Development-truth access and the CL286 journal
109: 
110: The blind fit **uses development truth**. Following the CL259/CL290 pattern, plan one reader lifetime for each seed, 2,915 unique dev gets per successful full pass, three lifetimes in total. Reuse the private E and J formed in that seed's pass for calibration, OOF utilities, SE, full-dev fits and P_diff. P_diff needs no second H5 read. No retrieval of old per-window/day performance, full action-label table or CL253/CL259 regression target is required. The planning and stand-in stages open zero development truth readers. The held-out action consumer has zero truth readers.

======== FILE T5\cl449_heldout_blind_fit_entry\code\cl449\seal.py | sha256 2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f | lines 1-316 of 316 | code: frozen entry v5, sealing and in-process verify ========
1: """CL449 sealed handoff (spec v0.2 section 3): fixed-layout serialization, in-process read-back check, permissions.
2: 
3: HANDOFF.bin = b'CL449HO1' | u64 little-endian META_BYTES | interpretation metadata (canonical JSON, space-padded to
4: META_BYTES) | array blob.  The blob follows the CL162 core.py save_arrays pattern (C-order bytes, sorted keys, index of
5: key / dtype / shape / offset); the metadata carries that index, the blob SHA-256, identity and interpretation.  Every
6: numerical value - including thresholds, choices, nulls and status codes - is a typed array in the blob, so the metadata and
7: the file length do not depend on the outcome.  The handoff digest is SHA-256 of the complete file bytes (binary and
8: interpretation metadata).  The seal record (SEAL.json: digest, entry version, launch id, UTC seal time) sits next to it in
9: the sealed directory; it is outside the digest so that two launches on the same inputs give the same handoff digest.
10: """
11: import hashlib
12: import json
13: import os
14: import struct
15: 
16: import numpy as np
17: 
18: MAGIC = b'CL449HO1'
19: META_BYTES = 1 << 17
20: N_P10, N_P3 = 10, 3
21: P3_CUTS = (0.5, 5.0)
22: NULL_INT = -1
23: 
24: 
25: class SealError(Exception):
26:     pass
27: 
28: 
29: def canonical(obj):
30:     return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False)
31: 
32: 
33: def f8(x):
34:     return np.array([x], dtype=np.float64)
35: 
36: 
37: def i8(x):
38:     return np.array([x], dtype=np.int64)
39: 
40: 
41: def i1(x):
42:     return np.array([x], dtype=np.int8)
43: 
44: 
45: # ================================================================================================ arrays of one system
46: def handoff_arrays(res, pd):
47:     """Fixed-shape arrays of the section-3 records from the private result tree res (fitcore.run_section2) and the P_diff
48:     record pd (pdiff.fit)."""
49:     A = {}
50:     fin = res['final']
51:     cal = fin['cal']
52:     # ---- C-med (final table C[empty])
53:     A['cmed.p10_cuts'] = np.asarray(cal.p10['cuts'], dtype=np.float64)
54:     occ = np.zeros(N_P10, dtype=np.int8); cnt = np.zeros(N_P10, dtype=np.int64); med = np.full((N_P10, 30, 2), np.nan)
55:     for s, v in cal.med10.items():
56:         occ[s] = 1; cnt[s] = cal.p10['count'][s]; med[s] = v
57:     A['cmed.p10_occupied'], A['cmed.p10_count'], A['cmed.p10_median'] = occ, cnt, med
58:     A['cmed.p3_cuts'] = np.asarray(P3_CUTS, dtype=np.float64)
59:     occ = np.zeros(N_P3, dtype=np.int8); cnt = np.zeros(N_P3, dtype=np.int64); med = np.full((N_P3, 30, 2), np.nan)
60:     for s, v in cal.med3.items():
61:         occ[s] = 1; cnt[s] = cal.p3['count'][s]; med[s] = v
62:     A['cmed.p3_occupied'], A['cmed.p3_count'], A['cmed.p3_median'] = occ, cnt, med
63:     # ---- N6 and S ridge bindings (two named bindings even for an equal alpha)
64:     for nm, rg, ch in (('n6', fin['ridge_N6'], res['chN']), ('s', fin['ridge_S'], res['chS'])):
65:         A[nm + '.mu'] = np.asarray(rg.mu, dtype=np.float64)
66:         A[nm + '.safe_sd'] = np.asarray(rg.sd, dtype=np.float64)
67:         A[nm + '.keep'] = np.asarray(rg.keep, dtype=np.int8)
68:         A[nm + '.ybar'] = np.asarray(rg.ybar, dtype=np.float64)
69:         A[nm + '.beta'] = np.asarray(rg.beta, dtype=np.float64)
70:         A[nm + '.alpha'] = f8(ch['alpha'])
71:         A[nm + '.tau'] = f8(ch['tau'])
72:         A[nm + '.grid'] = i8(ch['grid'])
73:         A[nm + '.row'] = i8(ch['row'])
74:     A['n6.kappa'] = f8(res['chN']['p'])
75:     A['s.lam'] = f8(res['chS']['lam'])
76:     occ = np.zeros(N_P10, dtype=np.int8); V = np.zeros((N_P10, 30, 2)); b = np.zeros(N_P10)
77:     for s, (v, m) in fin['n6'].items():
78:         occ[s] = 1; V[s] = v; b[s] = m
79:     A['n6.layer_occupied'], A['n6.V'], A['n6.b_mm'] = occ, V, b
80:     # ---- N6-1se
81:     one = res['n6_1se']
82:     A['n6_1se.defined'] = i1(1 if one['defined'] else 0)
83:     A['n6_1se.m'] = i8(one['m'])
84:     A['n6_1se.reason'] = i1(one['reason'])
85:     A['n6_1se.se_mm'] = f8(one['SE'] if one['defined'] else np.nan)
86:     A['n6_1se.tau'] = f8(one['tau'] if one['defined'] else np.nan)
87:     A['n6_1se.grid'] = i8(one['grid'] if one['defined'] else NULL_INT)
88:     A['n6_1se.row'] = i8(one['row'] if one['defined'] else NULL_INT)
89:     # ---- M1 / M2: references to the selected N6 row only
90:     for nm in ('m1', 'm2'):
91:         A[nm + '.ref_n6_grid'] = i8(res['chN']['grid'])
92:         A[nm + '.ref_n6_row'] = i8(res['chN']['row'])
93:         A[nm + '.ref_n6_tau'] = f8(res['chN']['tau'])
94:     # ---- internal candidate tables (duplicates preserved, original order)
95:     for nm, rows, par in (('cand_n6', res['rowsN'], 'p'), ('cand_s', res['rowsS'], 'lam')):
96:         A[nm + '.alpha'] = np.array([c['alpha'] for c in rows], dtype=np.float64)
97:         A[nm + '.param'] = np.array([c[par] for c in rows], dtype=np.float64)
98:         A[nm + '.grid'] = np.array([c['grid'] for c in rows], dtype=np.int64)
99:         A[nm + '.tau'] = np.array([c['tau'] for c in rows], dtype=np.float64)
100:         A[nm + '.U_mm'] = np.array([c['U'] for c in rows], dtype=np.float64)
101:         A[nm + '.rate'] = np.array([c['rate'] for c in rows], dtype=np.float64)
102:     # ---- P_diff
103:     A['pdiff.mean'] = pd['std_mean']
104:     A['pdiff.sd'] = pd['std_sd']
105:     A['pdiff.const_mask'] = pd['std_mask'].astype(np.int8)
106:     A['pdiff.seed'] = i8(pd['seed'])
107:     A['pdiff.init_seed'] = i8(pd['init_seed'])
108:     A['pdiff.n_updates'] = i8(pd['n_updates'])
109:     for k, v in pd['state'].items():
110:         A['pdiff.state.' + k] = v
111:     return A
112: 
113: 
114: INTERPRETATION = {
115:     'units': 'U, SE, b in mm; trajectories, medians, V, corrections in m; tau in the score unit of its arm (N6: |<rhat,V>|, '
116:              'm^2-scale inner product of 60-vectors; S: predicted gain, mm)',
117:     'frames': 'every (30,2) array: output frames +0.1 .. +3.0 s, (x, y), predictor output frame, C order',
118:     'cmed': 'final table C[empty set]: P10 cuts (numpy linear deciles of v0 on the support), stratum = searchsorted(cuts, '
119:             'v0, right); P3 cuts 0.5 / 5 m/s (equality enters the higher tier); *_occupied 0 marks an empty layer whose '
120:             'median row is NaN; lookup: P10 median, P3 median on a P10 miss',
121:     'ridge': 'Xs = (X - mu) / safe_sd, columns with keep = 0 set to 0; rhat = ybar + Xs @ beta reshaped (30, 2); F0 order '
122:              'in identity.f0_columns',
123:     'n6': 'layer = P10 stratum under cmed.p10_cuts; layer_occupied 0: no axis (abstain); p = <rhat, V[layer]>; act iff '
124:           'layer occupied, p finite and nonzero and |p| > tau (strict); correction (kappa * b_mm / 1000) * sign(p) * V '
125:           'subtracted from the C-med prediction',
126:     's': 'prior lam * rhat, cl243_core.dhat on the window\'s legal swaps, first maximum in ledger order; act iff finite and '
127:          '> tau; add Y_swap - Y0 to the C-med prediction',
128:     'grid': 'original 1-based grid number within its (alpha, param) setting; row = 0-based position in the candidate table',
129:     'n6_1se': 'defined = 1: se_mm, tau, grid, row hold the record; defined = 0 (undefined): reason 1 = insufficient '
130:               'represented dev days (m<2), se_mm and tau NaN = null, grid and row -1 = null; no selected rate is stored',
131:     'm1_m2': 'references to the selected N6 row (grid, row, tau); no independent threshold or refit',
132:     'candidates': 'cand_n6: 420 rows (alpha outer, kappa inner, grid 1..12), cand_s: 480 rows (alpha outer, lambda inner); '
133:                   'param = kappa or lambda; U_mm pooled zero-extended day-equal utility, rate all-evaluation day-equal rate',
134:     'pdiff': 'LayerNorm(20) -> Linear(20,64) -> SiLU -> Linear(64,32) -> SiLU -> Linear(32,1) (net.0, net.1, net.3, net.5); '
135:              'input standardized with mean / sd (const_mask columns: divisor 1, then 0), clipped to [-10, 10], FP32; '
136:              'output x 100 = mm; state after update 3000',
137:     'nulls': 'NaN in a float null slot and -1 in an integer null slot mean null only where stated above',
138: }
139: 
140: 
141: # ================================================================================================ serialization
142: def serialize(arrays, identity):
143:     keys = sorted(arrays)
144:     blob = bytearray()
145:     index = []
146:     for k in keys:
147:         a = np.ascontiguousarray(arrays[k])
148:         if a.dtype.byteorder == '>':
149:             raise SealError('byte order')
150:         index.append({'key': k, 'dtype': a.dtype.str, 'shape': list(a.shape), 'offset': len(blob), 'nbytes': a.nbytes})
151:         blob += a.tobytes()
152:     meta = {'schema': 'cl449-handoff-v1', 'arrays': index, 'blob_sha256': hashlib.sha256(bytes(blob)).hexdigest(),
153:             'byte_order': 'little', 'identity': identity, 'interpretation': INTERPRETATION}
154:     mb = canonical(meta).encode('ascii')
155:     if len(mb) > META_BYTES:
156:         raise SealError('metadata too long')
157:     mb = mb + b' ' * (META_BYTES - len(mb))
158:     return MAGIC + struct.pack('<Q', META_BYTES) + mb + bytes(blob)
159: 
160: 
161: def parse(data):
162:     if data[:8] != MAGIC:
163:         raise SealError('magic')
164:     (ml,) = struct.unpack('<Q', data[8:16])
165:     meta = json.loads(data[16:16 + ml].decode('ascii'))
166:     blob = data[16 + ml:]
167:     if hashlib.sha256(blob).hexdigest() != meta['blob_sha256']:
168:         raise SealError('blob digest')
169:     out = {}
170:     for e in meta['arrays']:
171:         a = np.frombuffer(blob, dtype=np.dtype(e['dtype']), count=int(np.prod(e['shape'], dtype=np.int64)),
172:                           offset=e['offset']).reshape(e['shape'])
173:         out[e['key']] = a
174:     if sum(e['nbytes'] for e in meta['arrays']) != len(blob):
175:         raise SealError('blob length')
176:     return meta, out
177: 
178: 
179: # ================================================================================================ read-back check
180: def _same(a, b):
181:     a = np.ascontiguousarray(a); b = np.ascontiguousarray(b)
182:     return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()
183: 
184: 
185: def _fbits(x):
186:     return np.float64(x).tobytes()
187: 
188: 
189: def verify(data, arrays, identity, res, pd):
190:     """In-process check of the exact serialized bytes against the private selection rows and fit values (spec 3)."""
191:     meta, got = parse(data)
192:     if meta['identity'] != json.loads(canonical(identity)) or meta['interpretation'] != INTERPRETATION:
193:         raise SealError('metadata')
194:     if sorted(got) != sorted(arrays):
195:         raise SealError('keys')
196:     for k in arrays:
197:         if not _same(got[k], arrays[k]):
198:             raise SealError('array ' + k)
199:     fin = res['final']
200:     # selected rows of the private pooled tables: numeric tau (incl. +-inf) and original index, number for number
201:     for nm, ch, rows, tab in (('n6', res['chN'], res['rowsN'], 'cand_n6'), ('s', res['chS'], res['rowsS'], 'cand_s')):
202:         row = rows[ch['row']]
203:         if row is not ch:
204:             raise SealError(nm + ' row identity')
205:         if got[nm + '.tau'][0].tobytes() != _fbits(ch['tau']) or int(got[nm + '.grid'][0]) != ch['grid'] \
206:                 or int(got[nm + '.row'][0]) != ch['row']:
207:             raise SealError(nm + ' tau / index')
208:         j = ch['row']
209:         if got[tab + '.tau'][j].tobytes() != _fbits(ch['tau']) or int(got[tab + '.grid'][j]) != ch['grid'] \
210:                 or got[tab + '.alpha'][j].tobytes() != _fbits(ch['alpha']):
211:             raise SealError(nm + ' table row')
212:         if got[nm + '.alpha'][0].tobytes() != _fbits(ch['alpha']):
213:             raise SealError(nm + ' alpha binding')
214:         rg = fin['ridge_N6'] if nm == 'n6' else fin['ridge_S']
215:         for f, v in (('mu', rg.mu), ('safe_sd', rg.sd), ('ybar', rg.ybar), ('beta', rg.beta)):
216:             if not _same(got[nm + '.' + f], np.asarray(v, dtype=np.float64)):
217:                 raise SealError(nm + ' ridge ' + f)
218:         if not _same(got[nm + '.keep'], np.asarray(rg.keep, dtype=np.int8)):
219:             raise SealError(nm + ' keep')
220:         par = 'p' if nm == 'n6' else 'lam'
221:         for j2, c in enumerate(rows):
222:             if got[tab + '.tau'][j2].tobytes() != _fbits(c['tau']) or got[tab + '.U_mm'][j2].tobytes() != _fbits(c['U']) \
223:                     or got[tab + '.rate'][j2].tobytes() != _fbits(c['rate']) or int(got[tab + '.grid'][j2]) != c['grid'] \
224:                     or got[tab + '.alpha'][j2].tobytes() != _fbits(c['alpha']) \
225:                     or got[tab + '.param'][j2].tobytes() != _fbits(c[par]):
226:                 raise SealError(tab + ' row')
227:     if got['n6.kappa'][0].tobytes() != _fbits(res['chN']['p']) or got['s.lam'][0].tobytes() != _fbits(res['chS']['lam']):
228:         raise SealError('kappa / lambda')
229:     for nm in ('m1', 'm2'):
230:         if int(got[nm + '.ref_n6_grid'][0]) != res['chN']['grid'] or int(got[nm + '.ref_n6_row'][0]) != res['chN']['row'] \
231:                 or got[nm + '.ref_n6_tau'][0].tobytes() != _fbits(res['chN']['tau']):
232:             raise SealError(nm + ' inheritance')
233:     one = res['n6_1se']
234:     if int(got['n6_1se.m'][0]) != one['m']:
235:         raise SealError('1se m')
236:     if one['defined']:
237:         r1 = res['rowsN'][one['row']]
238:         bad = (int(got['n6_1se.defined'][0]) != 1 or got['n6_1se.se_mm'][0].tobytes() != _fbits(one['SE'])
239:                or got['n6_1se.tau'][0].tobytes() != _fbits(one['tau']) or int(got['n6_1se.grid'][0]) != one['grid']
240:                or int(got['n6_1se.row'][0]) != one['row'] or int(got['n6_1se.reason'][0]) != 0
241:                or _fbits(r1['tau']) != _fbits(one['tau']) or r1['grid'] != one['grid']
242:                or r1['alpha'] != res['chN']['alpha'] or r1['p'] != res['chN']['p'])
243:         if bad:
244:             raise SealError('1se defined record')
245:     else:
246:         if int(got['n6_1se.defined'][0]) != 0 or int(got['n6_1se.reason'][0]) != 1 \
247:                 or not np.isnan(got['n6_1se.se_mm'][0]) or not np.isnan(got['n6_1se.tau'][0]) \
248:                 or int(got['n6_1se.grid'][0]) != NULL_INT or int(got['n6_1se.row'][0]) != NULL_INT:
249:             raise SealError('1se undefined record')
250:     for k, v in pd['state'].items():
251:         if not _same(got['pdiff.state.' + k], v):
252:             raise SealError('pdiff state')
253:     if not (_same(got['pdiff.mean'], pd['std_mean']) and _same(got['pdiff.sd'], pd['std_sd'])
254:             and _same(got['pdiff.const_mask'], pd['std_mask'].astype(np.int8))):
255:         raise SealError('pdiff standardizer')
256:     if int(got['pdiff.n_updates'][0]) != 3000 or int(got['pdiff.seed'][0]) != pd['seed']:
257:         raise SealError('pdiff spec')
258:     return hashlib.sha256(data).hexdigest()
259: 
260: 
261: # ================================================================================================ files
262: def fsync_dir(path):
263:     """Best effort: a write-only (0300) directory cannot be opened for fsync; file data is fsynced before naming."""
264:     try:
265:         fd = os.open(path, os.O_RDONLY)
266:     except PermissionError:
267:         return
268:     try:
269:         os.fsync(fd)
270:     finally:
271:         os.close(fd)
272: 
273: 
274: def write_file(path, data, hooks=None):
275:     with open(path, 'wb') as f:
276:         if hooks and hooks.get('partial_write'):
277:             f.write(data[:len(data) // 2])
278:             f.flush()
279:             os.fsync(f.fileno())
280:             hooks['partial_write']()
281:         f.write(data)
282:         f.flush()
283:         os.fsync(f.fileno())
284: 
285: 
286: def read_file(path):
287:     with open(path, 'rb') as f:
288:         return f.read()
289: 
290: 
291: def write_fd(fd, data, hooks=None):
292:     """Write all bytes to an (unnamed) descriptor; the partial-write fixture dies after half of them."""
293:     view = memoryview(data)
294:     if hooks and hooks.get('partial_write'):
295:         half = view[:len(data) // 2]
296:         while half:
297:             n = os.write(fd, half)
298:             half = half[n:]
299:         os.fsync(fd)
300:         hooks['partial_write']()
301:         view = view[len(data) // 2:]
302:     while view:
303:         n = os.write(fd, view)
304:         view = view[n:]
305:     os.fsync(fd)
306: 
307: 
308: def read_fd(fd, size):
309:     """Read the descriptor back from offset 0 (the bytes that will be linked)."""
310:     out = bytearray()
311:     while len(out) < size:
312:         chunk = os.pread(fd, size - len(out), len(out))
313:         if not chunk:
314:             break
315:         out += chunk
316:     return bytes(out)

======== FILE T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | sha256 303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522 | lines 1-391 of 391 | code: frozen entry v5, worker ========
1: """CL449 blind-fit worker (spec v0.2 'To write' item 1).  Started only by cl449/supervisor.py:
2: 
3:     python -I -B cl449/worker.py RUN_ROOT LAUNCH_ID SYSTEM PIPE_FD BINDING_FD LOCK_FD BINDING_SHA256 T0 DELAY PERIOD
4: 
5: The supervisor has taken the system lock (LOCK_FD, inherited: the exclusion survives either process), done the recovery
6: under it and created the private pending directory.  The binding arrives as the unnamed snapshot BINDING_FD (one read by
7: the supervisor; its SHA-256 is checked here).
8: Order of work (the phase boundary decides REFUSED versus FAILED):
9:   pre-truth  binding schema; code table; real mode: fixed identities and the release file (before any truth reader);
10:              imports; frozen grid literals; every label-free input (inputs.LabelFree); runtime / device check.
11:   truth      real: check_split gate, H5 byte hash, cl131.scoring.H5Truth; stand-in: synthetic labels.  One get per window;
12:              mask and shape checked, then the required 30 target xy must be finite (typed non-finite stop) before the
13:              scorer is called.
14:   fit        fitcore.run_section2 (section 2), pdiff.fit (section 5), seal.serialize, written into an UNNAMED file of the
15:              private pending directory, read back through the descriptor and verified, read permission removed.
16:   publish    at the first bound slot t_k = T0 + DELAY + k * PERIOD not earlier than now, the file is linked as
17:              pending/HANDOFF.bin and the record (with k) is written.  The supervisor commits.
18: Outward: exactly one wire record on PIPE_FD and the exit status.  stdout / stderr are /dev/null from the first statement;
19: warnings are ignored; tracebacks go nowhere; the process ends with os._exit.  A handled failure also waits for the next
20: slot before it exits.
21: """
22: import os
23: import sys
24: 
25: 
26: def _quiet():
27:     """Process setup, first thing when run as the worker: fds 0-2 on /dev/null, Python streams on /dev/null, warnings and
28:     logging off, no traceback or unraisable hook output, core limit 0, umask 077."""
29:     fd = os.open(os.devnull, os.O_RDWR)
30:     for k in (0, 1, 2):
31:         os.dup2(fd, k)
32:     if fd > 2:
33:         os.close(fd)
34:     import logging
35:     import resource
36:     import warnings
37:     warnings.simplefilter('ignore')
38:     logging.disable(logging.CRITICAL)
39:     logging.raiseExceptions = False
40:     sys.stdout = sys.stderr = open(os.devnull, 'w')
41:     sys.excepthook = lambda *a: None
42:     sys.unraisablehook = lambda *a: None
43:     resource.setrlimit(resource.RLIMIT_CORE, (0, 0))
44:     os.umask(0o077)
45: 
46: 
47: if __name__ == '__main__':
48:     _quiet()
49: 
50: import hashlib  # noqa: E402
51: import json  # noqa: E402
52: import logging  # noqa: E402
53: import signal  # noqa: E402
54: import time  # noqa: E402
55: import warnings  # noqa: E402
56: 
57: HERE = os.path.dirname(os.path.abspath(__file__))
58: ROOT = os.path.dirname(HERE)
59: FROZEN = os.path.join(ROOT, 'frozen')
60: sys.path[:0] = [ROOT, os.path.join(FROZEN, 'cl259'), os.path.join(FROZEN, 'cl162v12'), os.path.join(FROZEN, 'cl131')]
61: SCORER_DIR = os.path.join(FROZEN, 'scorer')
62: 
63: from cl449 import codefiles, wire  # noqa: E402
64: 
65: FIXTURES = ('controlled_failure', 'nonfinite', 'library_exception', 'library_warning', 'partial_write',
66:             'force_1se_undefined', 'kill_after_link', 'segv', 'truth_nan', 'late_completion',
67:             'pause_before_commit', 'kill_supervisor_before_receipt', 'kill_supervisor_after_receipt')   # stand-in only
68: FULL_RECORDINGS_SHA256 = '8998cbaa6b69655307d024c820ae6d3e4d5964a86f582b41f96b290863bac2df'
69: 
70: 
71: class Refuse(Exception):
72:     pass
73: 
74: 
75: class RefuseNonFinite(Exception):
76:     pass
77: 
78: 
79: def sha256_bytes(b):
80:     return hashlib.sha256(b).hexdigest()
81: 
82: 
83: def need(cond):
84:     if not cond:
85:         raise Refuse()
86: 
87: 
88: def sleep_until(t):
89:     while True:
90:         d = t - time.time()
91:         if d <= 0:
92:             return
93:         time.sleep(min(d, 30.0))
94: 
95: 
96: def noise():
97:     """Fixture only: text on every channel a library could use; all of it must end in /dev/null."""
98:     import numpy as np
99:     print('fixture stdout text')
100:     print('fixture stderr text', file=sys.__stderr__)
101:     warnings.warn('fixture warning')
102:     np.float64(1.0) / np.float64(0.0)
103:     os.write(1, b'fixture fd1 text\n')
104:     os.write(2, b'fixture fd2 text\n')
105:     logging.getLogger('fixture').error('fixture log record')
106: 
107: 
108: # ================================================================================================ binding / release
109: def load_binding(raw, system, run_root):
110:     from cl449 import realbind
111:     b = json.loads(raw.decode('utf-8'))
112:     need(b.get('schema') == 'cl449-blindfit-binding-v1' and int(b['system']) == system)
113:     need(b['mode'] in ('standin', 'real'))
114:     lab = b['labels']
115:     if b['mode'] == 'real':
116:         need(lab['kind'] == 'real' and b.get('fixture') is None and realbind.real_binding_ok(b, run_root))
117:     else:
118:         need(lab['kind'] == 'standin' and lab['family'] in ('A', 'B', 'C', 'D') and int(lab['label_seed']) >= 0)
119:         need(b.get('fixture') is None or b['fixture'] in FIXTURES)
120:     return b
121: 
122: 
123: def slot_time(slots, k):
124:     t0, delay, period = slots
125:     return t0 + delay + k * period
126: 
127: 
128: def next_slot(slots, t):
129:     t0, delay, period = slots
130:     if t <= t0 + delay:
131:         return 0
132:     return int(-(-(t - t0 - delay) // period))
133: 
134: 
135: def read_snapshot(fd):
136:     size = os.fstat(fd).st_size
137:     data = b''
138:     while len(data) < size:
139:         chunk = os.pread(fd, size - len(data), len(data))
140:         if not chunk:
141:             break
142:         data += chunk
143:     return data
144: 
145: 
146: def truth_pass(tr, window_ids, Y0, TS0, PS0, ES, np, fitcore):
147:     """One get per window.  Mask: 1-D, >= 30 binary bits, the first 30 all valid; target: 2-D, >= 30 rows, >= 2 columns;
148:     the required first-30 xy must be finite (typed non-finite stop, review finding 5) before the scorer is called."""
149:     n = len(window_ids)
150:     E = np.empty((n, 30, 2))
151:     J0 = np.empty(n)
152:     for k, w in enumerate(window_ids):
153:         gt, mask = tr.get(w)
154:         m = np.asarray(mask)
155:         if m.ndim != 1 or len(m) < 30 or not np.all(np.isin(m[:30], [0, 1])) or not m[:30].astype(bool).all():
156:             raise fitcore.FitStop('scoring mask')
157:         g = np.asarray(gt)
158:         if g.ndim != 2 or g.shape[0] < 30 or g.shape[1] < 2:
159:             raise fitcore.FitStop('target shape')
160:         y = g[:30, :2].astype(np.float64)
161:         if not np.all(np.isfinite(y)):
162:             raise fitcore.NonFiniteStop()
163:         E[k] = Y0[k] - y
164:         J0[k] = ES.multimodal_metrics(TS0[k], PS0[k], gt, m[:30])['top1_ade']
165:     return E, J0
166: 
167: 
168: class NanTruth:
169:     """Stand-in fixture: one window's target comes back writer-shaped (60 x 4, mask 60) with NaN in valid xy."""
170: 
171:     def __init__(self, tr, wid):
172:         self.tr, self.wid, self.gets, self.gate = tr, wid, 0, tr.gate
173: 
174:     def get(self, w):
175:         import numpy as np
176:         gt, mask = self.tr.get(w)
177:         self.gets += 1
178:         if w != self.wid:
179:             return gt, mask
180:         g = np.zeros((60, 4), dtype=np.float32)
181:         g[:30, :2] = np.asarray(gt)[:30, :2]
182:         g[7, 0] = np.nan
183:         return g, np.ones(60, dtype=np.float32)
184: 
185:     def close(self):
186:         self.tr.close()
187: 
188: 
189: def check_release(b, bsha, code_sha, system):
190:     """Real mode only.  The release file must exist and name this binding, this code manifest and this system."""
191:     p = b['labels']['release_path']
192:     need(os.path.isfile(p))
193:     with open(p, 'rb') as f:
194:         rel = json.loads(f.read().decode('utf-8'))
195:     need(rel.get('schema') == 'cl449-release-v1' and int(rel.get('system', 0)) == system
196:          and rel.get('binding_sha256') == bsha and rel.get('code_manifest_sha256') == code_sha
197:          and rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha))
198: 
199: 
200: # ================================================================================================ the run
201: def run(st, braw, bsha, run_root, launch_id, system, slots):
202:     need(sha256_bytes(braw) == bsha)
203:     b = load_binding(braw, system, run_root)
204:     code_sha, code_table = codefiles.manifest(ROOT)
205:     need(b['code'] == code_table)
206:     pending = os.path.join(run_root, 'private', 'pending_s%d' % system)
207:     need(os.path.isdir(pending) and not os.path.lexists(os.path.join(pending, 'HANDOFF.bin')))
208:     if b['mode'] == 'real':
209:         check_release(b, bsha, code_sha, system)                   # before any truth reader
210:     fixture = b.get('fixture')
211:     hooks = {}
212:     if fixture == 'force_1se_undefined':
213:         hooks['force_1se_undefined'] = True
214:     if fixture == 'partial_write':
215:         hooks['partial_write'] = lambda: os.kill(os.getpid(), signal.SIGKILL)
216:     if fixture == 'late_completion':
217:         hooks['after_section2'] = lambda: time.sleep(100)
218:     # ---------------------------------------------------------------- imports (all text sinks already closed)
219:     import numpy as np
220:     from cl162 import core as PC
221:     from cl162 import features_v1 as FV
222:     from cl131 import ledger as L
223:     from cl131 import cache_build as CB
224:     from cl131 import common as CM
225:     from cl131 import scoring as SC
226:     from cl449 import fitcore, inputs, pdiff, seal, truth as TR
227:     ES = SC.load_ego_scorer(SCORER_DIR)
228:     fitcore.check_grids(PC)
229:     # ---------------------------------------------------------------- label-free inputs
230:     try:
231:         lf = inputs.LabelFree(PC, FV, L, CB, CM, b, system)
232:     except inputs.InputNonFinite:
233:         raise RefuseNonFinite()
234:     except inputs.InputRefused:
235:         raise Refuse()
236:     dev = lf.dev
237:     rt = b['runtime']
238:     import torch
239:     need(torch.__version__ == rt['torch'] and str(torch.version.cuda) == rt['cuda'] and np.__version__ == rt['numpy'])
240:     if rt['device'].startswith('cuda'):
241:         need(torch.cuda.is_available())
242:         torch.zeros(1, device=rt['device']).sum().item()
243:         device_name = torch.cuda.get_device_name(torch.device(rt['device']))
244:     else:
245:         device_name = 'cpu'
246:     need(device_name == rt['device_name'])
247:     # ---------------------------------------------------------------- truth phase (from here every stop is FAILED)
248:     st['phase'] = 'truth'
249:     h5sha = None
250:     if b['mode'] == 'real':
251:         lab = b['labels']
252:         with open(lab['unlock_path'], 'rb') as f:
253:             uraw = f.read()
254:         if sha256_bytes(uraw) != lab['unlock_sha256']:
255:             raise fitcore.FitStop('unlock')
256:         unlock = json.loads(uraw.decode('utf-8'))
257:         CM.check_split('dev', 'scoring', unlock)                    # gate before the H5 is touched
258:         if lf.cache_header.get('h5_sha256') != lab['h5_sha256'] or CM.sha256_file(lab['h5_path']) != lab['h5_sha256']:
259:             raise fitcore.FitStop('h5')
260:         h5sha = lab['h5_sha256']
261:         tr = TR.RealTruth(SC, lab['h5_path'], b['inputs']['cache_dir'], unlock)
262:     else:
263:         tr = TR.StandinTruth(b['labels'], system, dev.window_id, lf.Y0, dev.v0, lf.F0, lf.r_idx)
264:     if fixture == 'truth_nan':
265:         tr = NanTruth(tr, dev.window_id[int(lf.r_idx[0])])
266:     E, J0 = truth_pass(tr, dev.window_id, lf.Y0, lf.TS0, lf.PS0, ES, np, fitcore)
267:     tr.close()
268:     if tr.gets != dev.n:
269:         raise fitcore.FitStop('gets')
270:     del tr
271:     if not np.all(np.isfinite(E)) or not np.all(np.isfinite(J0)):
272:         raise fitcore.NonFiniteStop()
273:     if fixture == 'segv':
274:         os.kill(os.getpid(), signal.SIGSEGV)
275:     if fixture == 'nonfinite':
276:         E[int(lf.r_idx[0]), 0, 0] = np.nan          # caught by the fit's own finiteness checks (calibration medians)
277:     if fixture in ('library_warning', 'library_exception'):
278:         noise()
279:     if fixture == 'library_exception':
280:         np.linalg.solve(np.zeros((2, 2)), np.ones(2))
281:     # ---------------------------------------------------------------- section 2
282:     fd = fitcore.FitData(PC, dev, E, lf.F0, lf.YALL, lf.KIND)
283:     res = fitcore.run_section2(fd, hooks)
284:     if fixture == 'controlled_failure':
285:         raise fitcore.FitStop('fixture')
286:     # ---------------------------------------------------------------- section 5
287:     r_idx = lf.r_idx
288:     X20 = np.ascontiguousarray(lf.F0[:, :pdiff.N_COLS])
289:     p = pdiff.shares(dev, r_idx)
290:     pd = pdiff.fit(PC, X20, J0[r_idx], p, system, rt['device'], int(rt['threads']))
291:     # ---------------------------------------------------------------- handoff
292:     wids = [dev.window_id[int(k)] for k in r_idx]
293:     identity = {
294:         'entry_version': 'cl449-blindfit-1.0', 'system': system, 'mode': b['mode'],
295:         'standin': {'family': b['labels']['family'], 'label_seed': int(b['labels']['label_seed'])} if b['mode'] == 'standin' else None,
296:         'checkpoint': {'filename': b['inputs']['checkpoint_filename'], 'sha256': b['inputs']['checkpoint_sha256']},
297:         'code_manifest_sha256': code_sha, 'code_files': code_table, 'binding_sha256': bsha,
298:         'inputs': {'features_manifest': b['inputs']['features_manifest_sha256'], 'features_files': b['inputs']['features_files'],
299:                    'folds_csv': b['inputs']['folds_csv_sha256'], 'ledger_header': b['inputs']['ledger_header_sha256'],
300:                    'ledger_index': b['inputs']['ledger_index_sha256'], 'cache_header': b['inputs']['cache_header_sha256'],
301:                    'cache_windows': b['inputs']['cache_windows_sha256'],
302:                    'cache_header_canonical': b['inputs']['cache_header_canonical_sha256'],
303:                    'tools_sha256': b['inputs']['tools_sha256'], 'window_list_sha256': lf.cache_header.get('window_list_sha256'),
304:                    'full_recordings_sha256_bound_not_opened': FULL_RECORDINGS_SHA256, 'h5_sha256': h5sha,
305:                    'unlock_sha256': b['labels'].get('unlock_sha256'), 'scorer_sha256': {
306:                        'ego_scorer.py': SC.EGO_SCORER_SHA256, 'reference_predictors.py': SC.REFERENCE_PREDICTORS_SHA256}},
307:         'f0_columns': lf.f0_names, 'pdiff_columns': lf.f0_names[:pdiff.N_COLS],
308:         'frame_order': 'output frames +0.1..+3.0 s (30), (x, y) in m, predictor output frame',
309:         'fold_derivation': "folds.csv: per city stratum, days ordered by SHA-256 of UTF-8 'selector-fold-v1|'+vehicle_day, "
310:                            "folds 0..4 cyclic from 0; verified against the evaluation table",
311:         'weights': 'U and rates: window -> recording -> day equal (PC.agg3, fsum) over all evaluation windows, zero-extended; '
312:                    'C-med and ridge: equal training windows; P_diff: 1/(recordings of day x windows of recording) on the full '
313:                    'evaluated population, normalized once over the retained rows (fsum)',
314:         'grids': {'alpha': list(fitcore.ALPHAS), 'kappa': list(fitcore.KAPPAS), 'lambda': list(fitcore.LAM8),
315:                   'rho': list(fitcore.RHOS), 'sel_tol_mm': fitcore.SEL_TOL_MM},
316:         'pdiff_training': {'rows': int(len(r_idx)), 'window_ids_sha256': sha256_bytes('\n'.join(wids).encode('utf-8')),
317:                            'normalized_weights_sha256': sha256_bytes(np.ascontiguousarray(p).tobytes()),
318:                            'x20_sha256': sha256_bytes(X20.tobytes()), 'derived_seed': pd['seed'],
319:                            'init_seed': pd['init_seed'], 'sampling': 'PCG64(SeedSequence([seed, 2]))',
320:                            'init': 'SeedSequence([seed, 1]) uint64 mod 2^63 -> torch.manual_seed in fork_rng on CPU',
321:                            'optimizer': 'AdamW lr 1e-3 betas (0.9, 0.999) eps 1e-8 weight_decay 1e-4, no clipping',
322:                            'updates': pd['n_updates'], 'batch': pd['batch'], 'draw': 'PC.weighted_draw on cumsum(p)',
323:                            'loss': 'batch mean squared error, FP32', 'target': 'native S0 Top-1 J (mm) / 100 -> FP32'},
324:         'runtime': {'python': sys.version.split()[0], 'numpy': np.__version__, 'torch': torch.__version__,
325:                     'cuda': str(torch.version.cuda), 'cudnn': int(torch.backends.cudnn.version() or 0),
326:                     'device': rt['device'], 'device_name': device_name, 'threads': int(rt['threads']),
327:                     'cublas_workspace_config': rt['cublas_workspace_config']},
328:         'first_round_references': 'bound separately by the label-free apply entry (spec 6.7); not part of this fit',
329:         'apply_and_analysis_code': 'bound separately in the 7b release binding (CL449 supplement 01, item 1); not part of '
330:                                    'this fit',
331:     }
332:     arrays = seal.handoff_arrays(res, pd)
333:     data = seal.serialize(arrays, identity)
334:     fd = os.open(pending, os.O_TMPFILE | os.O_RDWR, 0o600)          # unnamed: no name, no length, no time outside
335:     seal.write_fd(fd, data, hooks)
336:     back = seal.read_fd(fd, len(data))
337:     if back != data:
338:         raise seal.SealError('read-back bytes')
339:     digest = seal.verify(back, arrays, identity, res, pd)
340:     os.fsync(fd)
341:     os.fchmod(fd, 0)                                                 # read permission goes before the file gets a name
342:     k = next_slot(slots, time.time())
343:     sleep_until(slot_time(slots, k))
344:     dfd = os.open(pending, os.O_PATH | os.O_DIRECTORY)              # O_PATH: pending is write-only (0300)
345:     try:                                                             # linkat(AT_SYMLINK_FOLLOW) via dst_dir_fd
346:         os.link('/proc/self/fd/%d' % fd, 'HANDOFF.bin', dst_dir_fd=dfd, follow_symlinks=True)
347:     finally:
348:         os.close(dfd)
349:     os.close(fd)
350:     seal.fsync_dir(pending)
351:     if fixture == 'kill_after_link':
352:         os.kill(os.getpid(), signal.SIGKILL)                        # linked, no record: the supervisor deletes it unread
353:     return {'counts': lf.fold_counts, 'fallbacks': res['fallbacks'], 'm': res['n6_1se']['m'], 'handoff': digest,
354:             'h5': h5sha, 'slot': k}
355: 
356: def main(argv):
357:     run_root, launch_id, system = argv[1], argv[2], int(argv[3])
358:     wfd, bfd, lockfd, bsha = int(argv[4]), int(argv[5]), int(argv[6]), argv[7]
359:     slots = (int(argv[8]), int(argv[9]), int(argv[10]))
360:     st = {'phase': 'pre', 'lock': lockfd}
361:     try:
362:         out = run(st, read_snapshot(bfd), bsha, run_root, launch_id, system, slots)
363:         rec, code = wire.pack(0, system, out['counts'], out['fallbacks'], 0, out['m'], out['handoff'], out['h5'],
364:                               out['slot']), 0
365:     except BaseException as e:                                       # noqa: B902 - every stop maps to the bound status
366:         nonfinite = None
367:         if st['phase'] == 'pre':
368:             code = 2
369:             if isinstance(e, RefuseNonFinite):
370:                 nonfinite = 1
371:         else:
372:             code = 3
373:             if type(e).__name__ == 'NonFiniteStop':
374:                 nonfinite = 1
375:             try:
376:                 sleep_until(slot_time(slots, next_slot(slots, time.time())))
377:             except BaseException:                                    # noqa: B902
378:                 pass
379:         rec = wire.pack(code, system, nonfinite=nonfinite)
380:     try:
381:         os.write(wfd, rec)
382:     except BaseException:                                            # noqa: B902
383:         pass
384:     return code
385: 
386: if __name__ == '__main__':
387:     try:
388:         c = main(sys.argv)
389:     except BaseException:                                            # noqa: B902
390:         c = 3
391:     os._exit(c)

======== FILE T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | sha256 1f476d97ff168bb1d562ad7039e8742bb00a57635651b523fa0c0ddcc0ce8227 | lines 1-113 of 113 | code: frozen entry v5, receipt ========
1: """CL449 fixed-schema receipt writer (spec v0.2 section 4).  Standard library only.
2: 
3: The receipt is built field by field from predeclared typed scalars and digests: no dictionary argument, no object
4: formatter, no exception text, no log callback.  Field order, key spelling and value encoding are fixed here; every
5: value is type-checked and range-checked before it is encoded, and anything else raises ReceiptTypeError (the caller then
6: falls back to the all-null FAILED template).
7: 
8: Bound encoding (also for incomplete execution):
9:   status SUCCESS / exit 0 : every field present; nonfinite_flag 0.
10:   status REFUSED / exit 2 : the entry stopped before constructing any truth reader.  fold_counts, p10_to_p3_fallbacks,
11:                             n6_1se_m, handoff_sha256, h5_sha256 null; nonfinite_flag 1 if the refusal was a non-finite
12:                             label-free required input, else null.
13:   status FAILED / exit 3  : anything after the truth phase began, a signal, an incomplete write, an unparseable worker
14:                             record or a supervisor fault.  The same fields null; nonfinite_flag 1 only when the worker
15:                             itself stopped on an unexpected non-finite required quantity, else null.
16:   code_manifest_sha256    : the measured digest of the fixed code list, emitted only when it equals the binding's code
17:                             table; null ('unavailable') only on REFUSED, when it could not be measured or did not match.
18:   input_sha256 entries    : a measured digest only when it equals the bound value; otherwise null (and the launch is REFUSED).
19:   receipt_utc             : SUCCESS / FAILED: the bound publication slot (launch + publish_delay_s + k * publish_period_s),
20:                             not a measured completion time; REFUSED: the launch second.
21: """
22: import re
23: import time
24: 
25: SCHEMA = 'cl449-blindfit-receipt-v1'
26: ENTRY_VERSION = 'cl449-blindfit-1.0'
27: STATUS = {'SUCCESS': 0, 'REFUSED': 2, 'FAILED': 3}
28: INPUT_KEYS = ('features_manifest', 'folds_csv', 'ledger_header', 'ledger_index', 'cache_header', 'cache_windows')
29: _HEX = re.compile(r'[0-9a-f]{64}\Z')
30: _LAUNCH = re.compile(r'[A-Za-z0-9_-]{1,40}\Z')
31: 
32: 
33: class ReceiptTypeError(Exception):
34:     pass
35: 
36: 
37: def _hex(x, nullable):
38:     if x is None and nullable:
39:         return 'null'
40:     if type(x) is not str or not _HEX.match(x):
41:         raise ReceiptTypeError()
42:     return '"' + x + '"'
43: 
44: 
45: def _int(x, nullable, lo=0, hi=(1 << 62)):
46:     if x is None and nullable:
47:         return 'null'
48:     if type(x) is not int or not lo <= x <= hi:
49:         raise ReceiptTypeError()
50:     return '%d' % x
51: 
52: 
53: def _flag(x):
54:     if x is None:
55:         return 'null'
56:     if type(x) is not int or x not in (0, 1):
57:         raise ReceiptTypeError()
58:     return '%d' % x
59: 
60: 
61: def _utc(t):
62:     if type(t) is not int or t < 0:
63:         raise ReceiptTypeError()
64:     return '"' + time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime(t)) + '"'
65: 
66: 
67: def _counts(c):
68:     if c is None:
69:         return 'null'
70:     if type(c) is not tuple or len(c) != 5:
71:         raise ReceiptTypeError()
72:     parts = []
73:     for row in c:
74:         if type(row) is not tuple or len(row) != 4:
75:             raise ReceiptTypeError()
76:         parts.append('[' + ','.join(_int(v, False) for v in row) + ']')
77:     return '[' + ','.join(parts) + ']'
78: 
79: 
80: def build(launch_id, system, status, code_manifest_sha256, binding_sha256, input_sha256, h5_sha256, fold_counts,
81:           fallbacks, nonfinite_flag, n6_1se_m, handoff_sha256, receipt_utc):
82:     if type(launch_id) is not str or not _LAUNCH.match(launch_id):
83:         raise ReceiptTypeError()
84:     if type(status) is not str or status not in STATUS:
85:         raise ReceiptTypeError()
86:     if type(input_sha256) is not tuple or len(input_sha256) != len(INPUT_KEYS):
87:         raise ReceiptTypeError()
88:     if status != 'SUCCESS' and (fold_counts is not None or fallbacks is not None or n6_1se_m is not None
89:                                 or handoff_sha256 is not None or h5_sha256 is not None):
90:         raise ReceiptTypeError()
91:     if status == 'SUCCESS' and (fold_counts is None or fallbacks is None or n6_1se_m is None or handoff_sha256 is None
92:                                 or nonfinite_flag != 0):
93:         raise ReceiptTypeError()
94:     if status != 'SUCCESS' and nonfinite_flag == 0:
95:         raise ReceiptTypeError()
96:     inputs = ','.join('"%s":%s' % (k, _hex(v, True)) for k, v in zip(INPUT_KEYS, input_sha256))
97:     text = ('{"schema":"%s",' % SCHEMA
98:             + '"entry_version":"%s",' % ENTRY_VERSION
99:             + '"launch_id":"%s",' % launch_id
100:             + '"system":%s,' % _int(system, False, 10000000, 99999999)
101:             + '"status":"%s",' % status
102:             + '"exit_status":%d,' % STATUS[status]
103:             + '"code_manifest_sha256":%s,' % _hex(code_manifest_sha256, status == 'REFUSED')
104:             + '"binding_sha256":%s,' % _hex(binding_sha256, True)
105:             + '"input_sha256":{%s},' % inputs
106:             + '"h5_sha256":%s,' % _hex(h5_sha256, True)
107:             + '"fold_counts_days_recordings_windows_replaceable":%s,' % _counts(fold_counts)
108:             + '"p10_to_p3_fallbacks":%s,' % _int(fallbacks, True)
109:             + '"nonfinite_flag":%s,' % _flag(nonfinite_flag)
110:             + '"n6_1se_m":%s,' % _int(n6_1se_m, True)
111:             + '"handoff_sha256":%s,' % _hex(handoff_sha256, True)
112:             + '"receipt_utc":%s}\n' % _utc(receipt_utc))
113:     return text.encode('ascii')

======== FILE T5\cl449_heldout_blind_fit_entry\code\cl449\pdiff.py | sha256 c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957 | lines 1-96 of 96 | code: frozen entry v5, P_diff ========
1: """CL449 blind final fit, spec v0.2 section 5: the single P_diff fit of one system.
2: 
3: Reuses from the deployed CL224 v1.2 CL162 core (PC) only: Standardizer, setup_torch, make_net, derived_seed, stream_seeds,
4: weighted_draw, Config, BATCH.  No call to train / fit_and_score / nested / final_policy / predict and no fit log.
5: The loop below is the MSE branch of PC.train (core.py 500-517) with TrainTable replaced by the window-only table, a
6: single budget of 3000 updates, no snapshot dictionary, no loss record and no evaluation call.
7: """
8: import math
9: 
10: import numpy as np
11: 
12: N_UPDATES = 3000
13: A_FINAL, B_FINAL = 5, 5          # derived_seed(s, 5, 5) = 100 s + 55
14: N_COLS = 20
15: TARGET_SCALE = 100.0
16: LR, BETAS, EPS, WD = 1e-3, (0.9, 0.999), 1e-8, 1e-4
17: STATE_KEYS = ('net.0.bias', 'net.0.weight', 'net.1.bias', 'net.1.weight', 'net.3.bias', 'net.3.weight',
18:               'net.5.bias', 'net.5.weight')
19: STATE_SHAPES = {'net.0.weight': (20,), 'net.0.bias': (20,), 'net.1.weight': (64, 20), 'net.1.bias': (64,),
20:                 'net.3.weight': (32, 64), 'net.3.bias': (32,), 'net.5.weight': (1, 32), 'net.5.bias': (1,)}
21: 
22: 
23: class NonFiniteStop(Exception):
24:     pass
25: 
26: 
27: class FitStop(Exception):
28:     pass
29: 
30: 
31: def shares(dev, r_idx):
32:     """Unnormalized window shares 1 / (evaluation recordings of the day x evaluation windows of the recording), the
33:     denominators taken on the full evaluated population (PC.Dev.win_share), then normalized once by their fsum."""
34:     s = np.asarray(dev.win_share[r_idx], dtype=np.float64)
35:     tot = math.fsum(s.tolist()) if len(s) else 0.0
36:     if not tot > 0.0:
37:         raise FitStop('zero weight total')
38:     return s / tot
39: 
40: 
41: def fit(PC, X20, J_mm, p, system, device, threads, hooks=None):
42:     """X20 (n_rows, 20) float64 in UTF-8 window-ID order; J_mm (n_rows,) native S0 Top-1 J (mm); p normalized shares.
43:     Returns the private record of the single fit (standardizer, seeds, final FP32 state after update 3000)."""
44:     X20 = np.asarray(X20, dtype=np.float64)
45:     if X20.ndim != 2 or X20.shape[1] != N_COLS or len(J_mm) != len(X20) or len(p) != len(X20):
46:         raise FitStop('table shape')
47:     for a in (X20, J_mm, p):
48:         if not np.all(np.isfinite(a)):
49:             raise NonFiniteStop()
50:     std = PC.Standardizer.fit(X20, p)
51:     if not (np.all(np.isfinite(std.mean)) and np.all(np.isfinite(std.sd))):
52:         raise NonFiniteStop()
53:     Zs = std.transform(X20)
54:     cfg = PC.Config(device=device, threads=threads)
55:     torch = PC.setup_torch(cfg)
56:     dev_t = torch.device(device)
57:     Zt = torch.from_numpy(Zs).to(dev_t)
58:     seed = PC.derived_seed(system, A_FINAL, B_FINAL)
59:     init_seed, samp_ss = PC.stream_seeds(seed)
60:     rng = np.random.Generator(np.random.PCG64(samp_ss))
61:     net = PC.make_net(Zs.shape[1], init_seed).to(dev_t)
62:     if hooks and hooks.get('pdiff_input'):                  # test observation: the exact input tensor and initial state
63:         hooks['pdiff_input'](Zs.copy(), {k: v.detach().cpu().clone().numpy() for k, v in net.state_dict().items()})
64:     opt = torch.optim.AdamW(net.parameters(), lr=LR, betas=BETAS, eps=EPS, weight_decay=WD)
65:     yt = torch.from_numpy((np.asarray(J_mm, dtype=np.float64) / TARGET_SCALE).astype(np.float32)).to(dev_t)
66:     cdf = np.cumsum(p)
67:     n_steps = 0
68:     for step in range(1, N_UPDATES + 1):
69:         draw = PC.weighted_draw(rng, cdf, cfg.batch)
70:         if hooks and hooks.get('pdiff_draw'):
71:             hooks['pdiff_draw'](step, draw)
72:         idx = torch.from_numpy(draw).to(dev_t)
73:         pred = net(Zt[idx])
74:         loss = torch.mean((pred - yt[idx]) ** 2)
75:         opt.zero_grad(set_to_none=True)
76:         loss.backward()
77:         opt.step()
78:         n_steps += 1
79:         if not math.isfinite(float(loss.detach())):
80:             raise NonFiniteStop()
81:         if hooks and hooks.get('pdiff_step'):
82:             hooks['pdiff_step'](step)
83:     if n_steps != N_UPDATES:
84:         raise FitStop('update count')
85:     state = {k: v.detach().cpu().clone().numpy() for k, v in net.state_dict().items()}
86:     if tuple(sorted(state)) != STATE_KEYS:
87:         raise FitStop('state keys')
88:     for k, v in state.items():
89:         if v.dtype != np.float32 or tuple(v.shape) != STATE_SHAPES[k]:
90:             raise FitStop('state shape')
91:         if not np.all(np.isfinite(v)):
92:             raise NonFiniteStop()
93:     return {'seed': int(seed), 'init_seed': int(init_seed), 'sampling_seedsequence': (int(seed), 2),
94:             'std_mean': np.asarray(std.mean, dtype=np.float64), 'std_sd': np.asarray(std.sd, dtype=np.float64),
95:             'std_mask': np.asarray(std.mask, dtype=bool), 'state': state, 'n_updates': n_steps,
96:             'batch': int(cfg.batch), 'device': str(device), 'threads': int(threads)}

======== FILE T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | sha256 bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317 | lines 1-1 of 1 | receipt, system 20261006 ========
1: {"schema":"cl449-blindfit-receipt-v1","entry_version":"cl449-blindfit-1.0","launch_id":"CL984_s20261006_a1","system":20261006,"status":"SUCCESS","exit_status":0,"code_manifest_sha256":"8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2","binding_sha256":"531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41","input_sha256":{"features_manifest":"9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed","folds_csv":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_header":"7feb17bc2fbf09d03a0a77ce4717327d49748d2297806adffff52392e159a491","ledger_index":"f7d35ca19767129c46a9214f163b44383daf40dd15b0e0c96e54683130196b14","cache_header":"b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002","cache_windows":"0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57"},"h5_sha256":"ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa","fold_counts_days_recordings_windows_replaceable":[[10,47,940,685],[9,34,680,592],[9,27,540,475],[7,23,455,441],[5,15,300,262]],"p10_to_p3_fallbacks":0,"nonfinite_flag":0,"n6_1se_m":40,"handoff_sha256":"22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269","receipt_utc":"2026-12-06T06:01:53Z"}

======== FILE T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | sha256 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7 | lines 1-1 of 1 | receipt, system 20261007 ========
1: {"schema":"cl449-blindfit-receipt-v1","entry_version":"cl449-blindfit-1.0","launch_id":"CL984_s20261007_a1","system":20261007,"status":"SUCCESS","exit_status":0,"code_manifest_sha256":"8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2","binding_sha256":"491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0","input_sha256":{"features_manifest":"9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed","folds_csv":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_header":"26583fe3d872db747cfec75e6160f8425368aad8641c2e1b19f713a80b71192e","ledger_index":"c872e38861939093cd8cd47ce296bf305d6b0d84220ed40b95647da21486ca2d","cache_header":"b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002","cache_windows":"0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57"},"h5_sha256":"ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa","fold_counts_days_recordings_windows_replaceable":[[10,47,940,685],[9,34,680,592],[9,27,540,475],[7,23,455,441],[5,15,300,262]],"p10_to_p3_fallbacks":0,"nonfinite_flag":0,"n6_1se_m":40,"handoff_sha256":"49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0","receipt_utc":"2026-12-06T09:04:08Z"}

======== FILE T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | sha256 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4 | lines 1-1 of 1 | receipt, system 20261008 ========
1: {"schema":"cl449-blindfit-receipt-v1","entry_version":"cl449-blindfit-1.0","launch_id":"CL984_s20261008_a1","system":20261008,"status":"SUCCESS","exit_status":0,"code_manifest_sha256":"8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2","binding_sha256":"1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca","input_sha256":{"features_manifest":"9b52932d28b9e91b52e9ea0ad1be20cfcef16d40008aef328adff6a3e3de4fed","folds_csv":"7eba2e8a4e2194c5466bf705a67aa6136ca9b0cd99287e9b9577280cdff39ddf","ledger_header":"9657d50f7184b4249dd61033c9d5291c97b763e5c871591448b06ffb868f6f42","ledger_index":"be8b9ed2244d82e9284d888c8d67a50c1d2c0a72658f07a8f668ca8b21765da2","cache_header":"b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002","cache_windows":"0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57"},"h5_sha256":"ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa","fold_counts_days_recordings_windows_replaceable":[[10,47,940,685],[9,34,680,592],[9,27,540,475],[7,23,455,441],[5,15,300,262]],"p10_to_p3_fallbacks":0,"nonfinite_flag":0,"n6_1se_m":40,"handoff_sha256":"90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212","receipt_utc":"2026-12-06T12:06:02Z"}

======== FILE T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | sha256 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc | lines 1-59 of 59 | gate: blind-fit real run ========
1: # 把关记录 CL984：盲终拟合真实运行（三个系统）
2: 
3: Tier 3 - 写错的代价是 7b 第 3、4 项绑错封存物或读取次数；恢复途径：按本表所列回执、记账链与绑定原件重核。本件不放行推送以外的任何东西。
4: Action: none
5: 写于 2026-12-06 20:48，会话「留出线7b」。对象：报告 [C01]，回执 PASS [C02]；派发 [C03]；负责人签署存档 [C04]。数值由 Claude Science 在云端从回执、绑定、放行文件与状态文件重算。[N01]
6: 
7: ## 1 核对表
8: 
9: | 项 | 来源 | 结果 |
10: |---|---|---|
11: | 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
12: | 三张回执的状态 | 回执原件 [C05][C06][C07] | 三张都是 SUCCESS、退出码 0、非有限标志 0、回退 0、N6-1se 的 m 为 40 |
13: | 回执绑定的是签署的绑定 | 回执的绑定摘要对三份绑定文件重算 [C08][C09][C10] | 三系统相同 |
14: | 代码与 H5 身份 | 回执的可执行清单摘要、H5 摘要 | 等于冻结清单 8bc12a07… [C11] 与固定 H5 摘要 ab698b23… [C12] |
15: | 输入身份 | 回执的六个输入摘要 | 三系统的账本头与索引摘要等于固定身份表 [C13]，其余四项等于绑定值 |
16: | 折计数 | 回执 | 等于登记的五折计数 [C14] |
17: | 发布槽 | 回执时刻减启动时刻 | 三系统都是 10,801 秒（启动时刻取整到秒），即启动后第一个槽，没有重启 |
18: | 放行文件 | 三份放行文件 [C15][C16][C17] | 五个字段与 worker 的核对一致 [C18] |
19: | 记账在启动之前 | 状态文件里意向条时刻与启动时刻 [C19] | 三系统意向条都早于启动 |
20: | 访问日志只追加 | 状态文件的六个事件 | 第 70、71、72 条各有意向与关闭；六次追加首尾相接，第一次追加前为 8160a339…，等于 Wayformer 06 对账值 [C20]；最后一次追加后为 023464df… |
21: | 签署 | 执行方存档的签署文本 [C21] | 三个绑定摘要各出现一次；文本同我存的签署存档第 3 行 [C04] |
22: | 封存目录 | 收尾时远端输出 [C22] | SEAL READY；执行方没有读封存内容（执行方自述，未核于服务器） |
23: | 第 72 条关闭前 SSH 超时 | 原始错误输出 [C23]；之后收到回执的输出 [C24] | 回执发布于原槽，只是收取晚了；不影响读取次数 |
24: | W5 | 逐次读数 [C25] | 三次剩余显存 21,766、14,304、23,761 MiB，都高于 7,449 MiB，无 MPS |
25: 
26: ## 2 结论
27: 
28: 接受。三个系统各用一次开发集读取生命期，第一次启动即封存，没有重启，所以论文可写“每系统拟合一次”，不需要 00:49 裁定的披露句 [C26]。三份交接物摘要：20261006 为 22650936…，20261007 为 49459486…，20261008 为 90ef12f6… [C05][C06][C07]。下一步是把封存摘要随外部时间戳推送（11-21 00:08 的 O2 裁定）[C27]。[N01]
29: 
30: ```claims
31: C01 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\REPORT_CL984.md | fcf809ab432c148d9e7b8a165d58a166e72da7ba99c09bf805d56cbdb3dbead3
32: C02 | output | T5\cl984_heldout7b_blindfit_real_run\exec\CLAIMS_REPORT_CL984.txt | regex ^RESULT: PASS$ | exactly 1
33: C03 | sha | T5\cl984_heldout7b_blindfit_real_run\DISPATCH_CL984_BLINDFIT_REAL_RUN.md | 66b523d285f64acf540882938648ebebafcc18030188b02dcef7b213119f170d
34: C04 | sha | T5\cl984_heldout7b_blindfit_real_run\OWNER_SIGNATURE_2026-12-06_1053.txt | a2b1b257bdae33577f56377a09b5f81eafb59d5606da4d5022fd0bf93972fde7
35: C05 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
36: C06 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
37: C07 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
38: C08 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 531d979e3bd1db1237e79e8848a20e32d92047a7c80892a423b2a2e5f0c0cf41
39: C09 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 491c64b7bec57b2ee2738d686bdc6ece71544fa0b3d58ebfc06f43b1735c1bc0
40: C10 | sha | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 1dba6297a08bbdf20d8c292bb363e640a3a8b6359c2a8e8c7f01dcd960a145ca
41: C11 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
42: C12 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 18 | contains "ab698b23ecddc4420488e6f5a345eb6dde27cabe2aa3814a0feb6765df0134fa"
43: C13 | sha | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | f1a19dae52fc1de39ba1ae9d789bf1ed446cb6590cfb5148fbc5938c8812b9d9
44: C14 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 19 | contains "EXPECTED_FOLD_COUNTS = [[10, 47, 940, 685], [9, 34, 680, 592], [9, 27, 540, 475], [7, 23, 455, 441], [5, 15, 300, 262]]"
45: C15 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261006.json | 19ae3f7705041be4467a58b2e162efbf32d7a4ddfcf31408b026ae60895472bd
46: C16 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261007.json | e577427ab782c4d721408b13506e353823037427591ebb2277a78c2509893336
47: C17 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\release_s20261008.json | 079966cde7a0ca8d969e08d2b66fa9ad6d9eead2f6b2c682414c908a1f1d1ee2
48: C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 197 | contains "rel.get('phrase') == 'RELEASE-CL449-BLIND-FIT:%d:%s' % (system, bsha)"
49: C19 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\state.json | adcde8e60862e45346ff1b98d946e578f7e5e0fd7a4ad21256ae94328ed7735f
50: C20 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\final_review_s06_20261205\records\real_score_06_01\RECONCILED.json | 72 | contains "8160a3394748eb3955e454d1d6f75db289c970a01025d1f148ebe0c772a64224"
51: C21 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\OWNER_SIGNATURE.txt | d7a7b5e64d71ac9087b1ce2224922cd445d087902ccb23c084e22beb9744a9df
52: C22 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6143_10.4.42.241\stdout.txt | regex ^SEAL READY$ | exactly 1
53: C23 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6137_10.4.42.241\stderr.txt | 1 | contains "Connection timed out"
54: C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6142_10.4.42.241\stdout.txt | c4fef6b110d48c183f759ef024077e3425f4de4dc5105d225d9c89b2e819a021
55: C25 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\w5.jsonl | efc631b9d204ad1f3eb00c66631f30c2b1cbc97a07cb3f81911a4a5aca641a9b
56: C26 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 17 | contains "论文不得无条件写“每系统拟合一次”，须附披露"
57: C27 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "摘要推送时间戳"
58: N01 | nocode | 把关的范围与结论；重算在云端 Claude Science 运行中
59: ```

======== FILE T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | sha256 9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257 | lines 1-10 of 10 | push report (seal digests) ========
1: # REPORT CL995 push
2: 
3: - tree ok: D:\Codex\2026-10-23\task-5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06 (14 rows + sums)
4: - start commit ef4f62c882336940ce882d6e88769179bebed58b (0 files added since ef4f62c8)
5: - tree ok: D:\Codex\2026-10-23\task-5\cl141_timestamp_repo\repo\push_cl995_2026-12-06 (14 rows + sums)
6: - commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00
7: - push exit 0: To https://github.com/YatmingLuk/agent-selection-audit-registrations.git
8:    ef4f62c..e552bae  HEAD -> main
9: - tree ok: D:\Codex\2026-10-23\task-5\cl995_push_blindfit_seals\verify\push_cl995_2026-12-06 (14 rows + sums)
10: - DONE: pushed and verified from a fresh clone

======== FILE T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | sha256 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9 | lines 1-37 of 37 | gate: push ========
1: # 把关记录 CL995：盲终拟合封存摘要推送
2: 
3: Tier 3 - 写错的代价是 7b 第 3、4 项引用的外部时间戳与封存物不符；恢复途径：远端历史与新克隆随时可再取，本表各行可重核。
4: Action: none
5: 写于 2026-12-06 21:24，会话「留出线7b」。对象：执行方报告 [C01]，派发 [C02]，推送脚本 [C03]。本件只核交付，不放行任何东西。[N01]
6: 
7: ## 1 核对表
8: 
9: | 项 | 来源 | 结果 |
10: |---|---|---|
11: | 脚本未改 | 本机重算 [C03] | 等于派发绑定的摘要 |
12: | 起点 | 报告第 4 行 [C04] | 从 ef4f62c8 开始，其后无新增，没有走快进分支 |
13: | 提交 | 报告第 6 行 [C05]；新克隆里的提交记录 [C06] | e552bae0…，21:20:48（UTC+08:00），父提交 ef4f62c8，15 个文件全部是新增 |
14: | 推送 | 报告第 8 行 [C07] | 远端 main 由 ef4f62c 前进到 e552bae，退出码 0 |
15: | 新克隆 | 新克隆的 HEAD 引用 [C08] | 等于 e552bae0…，即克隆时远端 main 已是新提交 |
16: | 推上去的字节 | 新克隆里的清单 [C09]；我在本机对新克隆逐行重算 | 清单摘要等于 dcb5ddcf…；14 行全部一致；文件 15 个，没有多余 |
17: | 绑定字节 | 清单所列回执、绑定与签署 | 与 CL984 把关记录接受的字节相同 [C10] |
18: | 先后 | 提交时刻与留出集状态 | 推送在 7b 批准与任何留出集读取之前；提交时刻是本机时钟，GitHub 收到时刻未由脚本记录，7b 包里我从远端读一次 [C11] |
19: 
20: ## 2 结论
21: 
22: 接受。O2 裁定要求的封存摘要外部时间戳已落地，提交 e552bae0… [C05]。三份交接物的 SHA-256 写在推上去的回执里 [C09]。7b 第 3、4 项从此引用这个提交。[N01]
23: 
24: ```claims
25: C01 | sha | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257
26: C02 | sha | T5\cl995_push_blindfit_seals\DISPATCH_CL995_PUSH_BLINDFIT_SEALS.md | 177a45f1398da2570ae6a005fd79d9d6f1b7fc03a8482c7c14838dfa7453f082
27: C03 | sha | T5\cl995_push_blindfit_seals\push_cl995.py | 92b3f0dfba277fcd3a6845326db07d1f296136dd61811db2b823bf1b97acbdf3
28: C04 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 4 | contains "start commit ef4f62c882336940ce882d6e88769179bebed58b (0 files added since ef4f62c8)"
29: C05 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
30: C06 | line | T5\cl995_push_blindfit_seals\verify\.git\refs\heads\main | 1 | contains "e552bae008d7974fd07dac318ab85fe31464300f"
31: C07 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 8 | contains "ef4f62c..e552bae  HEAD -> main"
32: C08 | line | T5\cl995_push_blindfit_seals\verify\.git\HEAD | 1 | contains "ref: refs/heads/main"
33: C09 | sha | T5\cl995_push_blindfit_seals\verify\push_cl995_2026-12-06\SHA256SUMS_push_cl995.txt | dcb5ddcff30bc4a7cc41bc73caf374fbe3d96be40918315e12a3824750c70553
34: C10 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
35: C11 | sha | T5\cl995_push_blindfit_seals\EVIDENCE_CL995_PUSH_20261206.md | aa13c1537a1968feaf78d33f56c7141a8f5aaf8572dc984ef00e05025c72952d
36: N01 | nocode | gate scope and conclusion of a push delivery; checks run with sha256sum and git log on the fresh clone
37: ```

======== FILE T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | sha256 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4 | lines 1-54 of 54 | gate: item 8 measurements ========
1: # 把关记录 CL996：7b 第 8 项实测
2: 
3: Tier 0 - 写错的代价是第 8 项预算用错数；恢复途径：按所列 SSH 记录重核，或再读一次。
4: Action: none
5: 写于 2026-12-06 22:05，会话「留出线7b」。对象：报告 [C01]，回执 PASS [C02]；派发 [C03]。[N01]
6: 
7: ## 1 核对表
8: 
9: | 项 | 来源 | 结果 |
10: |---|---|---|
11: | 报告摘要与回执 | 本机重算 [C01]；回执末行 [C02] | 相符，PASS |
12: | 执行会话 | 报告第 0 节 [C04] | 收件方写的是做 CL995 的会话，实际由「留出H5前提」执行；本件只读元数据，不依赖 CL995 的状态，接受 |
13: | dev H5、缓存、特征、三个账本的字节数 | SSH #6155 原始输出第 19–24 行 [C05][C06][C07][C08] | 与报告表相同；三个账本各 12,452,154,388 字节 |
14: | dev 场景与演练输出 | SSH #6156 原始输出第 18、21 行 [C09][C10] | 11,124,966,117 字节；演练 224,799,773 字节，与 CL968 记录相同 |
15: | 可用空间 | #6155 第 45、48 行 [C11][C12]；#6156 第 31 行 [C13] | 241 `/home` 可用 2,432,196,042,752 字节，`/mnt/evo` 54,508,478,464 字节；243 `/mnt/disk1` 3,505,644,904,448 字节 |
16: | 只读 | 报告第 1 节 [C14] | 服务器上没写文件（执行方自述）；三次 SSH 的请求摘要等于所发脚本 [C15][C16] |
17: | 账本动作行数：未得 | 头文件里没有行数字段 [C17] | 我从本机原件补上：CL165 验收记 dev 动作总数 1,688,922，逐窗公式不符 0 [C18][C19]。公式只用缓存元数据，三个系统共用同一缓存 [C20][C24][C25]，三个账本字节数也相同 [C05]，所以三个系统的 dev 行数都按 1,688,922 取 |
18: | GitHub 收到时刻：未得 | 本机没有 gh [C21] | 负责人 22:02 裁定不需要，记提交时刻 2026-12-06T21:20:48+08:00 [C22] |
19: | 多一次 SSH | 241 第二次只读头文件结构 [C14] | 在派发允许的补读之内 [C23] |
20: 
21: SUPERSEDED-OK q241.sh 同目录较新的 q241b.sh 是第二次连接只读头文件结构的另一个脚本，不是取代关系
22: 
23: ## 2 结论
24: 
25: 接受。第 8 项按这些读数定稿，另见定稿文件。[N01]
26: 
27: ```claims
28: C01 | sha | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | 7ec7e12c170237960c378fd599650ba7b4a5b343c1468d9848ef5c346c8e4492
29: C02 | output | T5\cl996_heldout7b_item08_sizes\exec\CLAIMS_REPORT_CL996.txt | regex ^RESULT: PASS$ | exactly 1
30: C03 | sha | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 7e28a8e2f3f1f75eb1f10546b70903566bda65da70723bb09a6aac61b23bda6c
31: C04 | output | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | regex 收件方不是本会话 | exactly 1
32: C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 22 | contains "formal_s20261006/ledger; du -sb bytes 12452154388; files 2917"
33: C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 19 | contains "dev_cl133/h5_b1; du -sb bytes 23079347573; files 6"
34: C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 20 | contains "cache_v2; du -sb bytes 2357324640"
35: C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 21 | contains "features; du -sb bytes 1503751696"
36: C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 18 | contains "task_D_dev_anchors_2026-10-23_v1; du -sb bytes 11124966117; files 2919"
37: C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 21 | contains "out_h0_a; du -sb bytes 224799773; files 59"
38: C11 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 45 | contains "7937302376448 5425073938432 2432196042752"
39: C12 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\stdout.txt | 48 | contains "1967846068224 1893316837376 54508478464"
40: C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6156_10.4.42.243\stdout.txt | 31 | contains "15873632428032 12207961751552 3505644904448"
41: C14 | output | T5\cl996_heldout7b_item08_sizes\exec\REPORT_CL996.md | regex 服务器上没有写任何文件 | exactly 1
42: C15 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6155_10.4.42.241\meta.json | 5 | contains "ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558"
43: C16 | sha | T5\cl996_heldout7b_item08_sizes\exec\scripts\q241.sh | ad135bc9f8743b2f909f6ffe127ddd18704aa186e0fafa338419a20707854558
44: C17 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6157_10.4.42.241\stdout.txt | 19 | contains "<top>: dict, 7 keys"
45: C18 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 93 | contains "**1,688,922**"
46: C19 | line | T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | 94 | contains "n_actions = 1 + n_occ + 14·L_w"
47: C20 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261006.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
48: C21 | output | T5\cl996_heldout7b_item08_sizes\exec\records\gh_check_01.txt | regex gh in PATH: not found | exactly 1
49: C22 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2202.txt | 2 | contains "反正就记`2026-12-06T21:20:48+08:00`就行"
50: C23 | line | T5\cl996_heldout7b_item08_sizes\DISPATCH_CL996_ITEM08_SIZES.md | 50 | contains "可以再连一次补读缺的量"
51: C24 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261007.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
52: C25 | line | T5\cl977_heldout7b_blindfit_w0_w2\exec\cl977_s20261008.json | 76 | contains "/home/thsxw/cl131/formal_s20261007/cache_v2"
53: N01 | nocode | gate scope and conclusion; values bound by the claims listed
54: ```

======== FILE T5\cl165_seed3_formal_labelfree\REPORT_CL165.md | sha256 0969b912ecdc1455b16a81024e07fbffac5948eba27c252abe45c5c52c6440cc | lines 80-96 of 147 | dev ledger acceptance (windows and action count) ========
80: - 第 6 步 03:50:20–03:51:01 在 GPU0 并行运行（本任务自己的进程，GPU1 上只有账本进程 4,404 MiB）。
81: - 体积检查（工具写入前）：估计 12,435,532,686 B，上限 548,949,993,881 B（/home 剩余 5,489,499,938,816 B 的 10%），通过。实际 12,452,154,388 B（与种子 2 相同字节数）。
82: 
83: | 遍 | 结果 | 用时 | 内存峰值 | 退出 | 种子 2 |
84: |---|---|---|---|---|---|
85: | 第 1 遍 | 写入 2,915，动作 1,688,922，`not_cached` 0 | 25:15.6 | 1.84 GB | rc=0 | 35:47，同量级 |
86: | 第 2 遍（同一命令） | **2,915 全部校验后跳过**，写入 0 | 0:23.2 | 1.11 GB | rc=0 | 5:27 |
87: 
88: 验收（#123，`s5_accept.json` `e67cb2f3…`）：
89: 
90: | 项 | 结果 |
91: |---|---|
92: | 窗口数 / 不同窗口 | 2,915 / 2,915 |
93: | 动作总数 | **1,688,922** |
94: | 逐窗 `n_actions = 1 + n_occ + 14·L_w`（n_occ、L_w 取自 cache_v2 meta） | 不符 **0** |
95: | 分片 SHA（241 上重算 2,915 个，`s5_ledger_shard_sha.txt` `51e1c7ef…`）与 `LEDGER.jsonl` | 不符 **0** |
96: | 每行 `cache_npz_sha256` 与 `cache_v2/WINDOWS.jsonl` | 不符 **0** |

