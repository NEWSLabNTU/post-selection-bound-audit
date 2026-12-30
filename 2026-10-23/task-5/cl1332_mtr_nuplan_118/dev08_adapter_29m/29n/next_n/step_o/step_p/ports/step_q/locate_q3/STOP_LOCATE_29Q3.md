# P06 五件软件首个不符项交接 29Q3 [C9700][C9716][C9757]
Tier 1 - 仅报告工程定位。五件静态核验失败，不作装载证明或启动依据 [C9730][C9739][C9757]。
Action: none
台北 2026-12-29 23:02。118 环境岗已回号并交还短口，原 MTR 241 版本岗可据本号独核 [C9731][C9743][C9714]。

## 第 0 步与受理 [C9700][C9701][C7012][C7013]
- 按第 07 版 research-core、research-analysis 与核对纪律 v4，先核派发相邻回执存在、末行、所记填时后正文摘要及两件实算摘要，均相符。再核派单绑定的 24 件，含七组正文与相邻回执 [C9734][C9705]。前后摘要及逐条观察与预期见原始记录 [C9702][C9703][C9733][C9704][C9705][C9734]。
- 旧号 12861 退 73 且双流空，原件无法区分四种原因。正式入口仍依赖原位置。新旧稿差异仅给原拒绝分支加文件名与类别，原五件、顺序和判据不动 [C7602][C9738]。原准备单的未发限制与本次独立新令时序一致，未见与派发理由相矛盾的记录 [C7574][C7575][C9735][C9736][C9737][C9773][C7568][C7569][C7533][C7534][C7535][C7607][C7608][C7602][C9738]。
- 统筹交 118 环境原岗限一次只读，沿用原 A 版独立参照。台北 22:57:11 收到交口，发前仅列包装器日志编号，末号 12861。就本会话、授权和原编号记录，未见同一新令已用、在途、撤回或冲突。脚本首句仅调用设备工具帮助并将输出丢弃，按系统审批走原口，受理在六十分钟内 [C7014][C7015][C7300][C7169][C7170][C7020][C7038][C7175][C7176][C9731][C9732][C9742][C9706][C9707][C9740][C9741][C9744][C9745][C7598]。

## 1　原号、实退与可证范围 [C9713][C9714][C9750]
- 本次第 12862 号，台北 2026-12-29 23:00:11 至 23:00:14，包装器退出 0，SSH 实退 73。终端与元记录一致，23:00:19 本会话报号并交还。按令停在本号，未重发 [C9708][C9714][C9745][C9746][C9747][C9748][C9749][C9743][C9721][C9730]。
- 原行 `MT241-Q3 STOP cache_build.py LENGTH` 加 LF。标准输出仅此一行，共 36 字节，错误流空。符合本次首错定位格式。静态核验要求 SSH 退出零并给出完整七行，实收一行，成功凭据拒收。留证脚本末行通过只指本机归档和分类 [C9716][C9717][C9750][C9751][C9752][C9755][C9756][C9757][C9775][C9709][C9713]。
- 首件 cache_build.py 的文件状态长度与原稿登记值不等。程序在第 44 行检查失败，未到第 45 行打开首件。现场只触及首件的文件状态，五件内容摘要均未核，后四件未到。原行没有现场长度、差值方向或内容，不能据此判别换行、截断、扩充或具体版本，不能倒推第 12861 号 [C9758][C9759][C9760][C9761][C9762][C9774][C9763][C9750][C9730]。
- 本机原件位于 T5/cl131_post_seed2_tools/phase_b/ssh_log/12862_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 76 行，stdout.txt 第 1 行，stderr.txt 为零字节。完整命令见 records/issued_locate.json。原请求 LF 摘要按元记录比对，包装器留存 CRLF 副本按原脚本转换后逐字比对，双流分别核原摘要。此行尾差异仅涉及本机请求存档 [C7189][C9708][C9714][C9715][C9716][C9717][C9771][C9772][C9751][C9752][C9753][C9754][C9713]。

## 2　验收计划与依据 [C9710][C9711][C9712][C7601]
复用 PLAN_Q3.md 第 14 至 18 行原计划、相邻回执与 check_q3.py 首次原始输出。脚本、计划及记录完整路径和 SHA-256 逐件列在文末。发前按发行清单核五件预期与原测试记录，未重跑合成。以下正反例均属本机原验收 [C9710][C9711][C9712][C5820][C7601][C7602][C9764][C9707]。

|性质与脚本 [C9710]|预期来源 [C9711]|原正例 [C9766]|单改反例 [C9764]|
|---|---|---|---|
|范围 check_q3.py [C9710]|保留原五件与成功帧 [C7533][C7598]|原件返回完整帧 [C9766]|仅改长度比较关系被拒 [C9765]|
|长度 check_q3.py [C9710]|打开前长度相等 [C9759]|原长正常 [C9766]|仅报长多一字节，退 73 和 LENGTH [C9767][C9711]|
|提前读空 check_q3.py [C9710]|余量未尽不得读空 [C7598][C9711]|分次正常读完 [C9766]|仅分段后返回空，退 73 和 EARLY_EOF [C7601][C9707]|
|尾部 check_q3.py [C9710]|读满后无余字节 [C7598][C9711]|末尾读空 [C9766]|仅探尾多一字节，退 73 和 TRAILING [C7601][C9707]|
|摘要 check_q3.py [C9710]|同名原 A 版字节 [C5820][C7598]|五件均符 [C9766]|只翻首字节最低位，退 73 和 SHA256 [C7601][C9707]|

## 3　前提文件与破坏性命令扫描 [C7012][C9720][C9721]
- 原样附 records/scan_locate.txt，逐行列前提与支撑节次、背景、工具、原命令及日志行段。本岗自用 Codex 扫描取本会话第 31550 至 31730 行。调用事件 23、命令事件 30、编辑事件 9，类别有交叠，无未解析行。前单文证为背景。本次所需的具名本机原证齐备，缺口为现场成功帧及未进行的后续核对 [C9720][C9721][C9768][C9770][C9713][C9755]。
- 命中原文附 records/lex_locate.txt。第 31663 行为预检命令文本，第 31678 与 31681 行为同次请求和实退，第 31700 行为本机留证脚本，第 31723、31729 行为扫描文字。未见删除或第二次发送。交口以第 31610 行派发和第 31685 行实际回复为据，排除第 31647 行摘要内的引述 [C9722][C9723][C9769][C9744][C9742][C9743]。
- 扫描不覆盖系统内部动作。原包装器依设计在本机保存日志并追加索引。截止后手补扫描读回、词命中脚本与原输出、本交接、填时副本、文证工具按绑定读取、相邻回执及摘要读回，均为本机工具 [C7189][C9720][C9721][C9770][C9722][C9723]。

SUPERSEDED-OK stdout.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9716]。
SUPERSEDED-OK meta.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9714]。
SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK STOP_CL131_FIVE_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7574]。
SUPERSEDED-OK CLAIMS_STOP_CL131_FIVE_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7575]。
SUPERSEDED-OK PRIMARY_ASSEMBLY_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7568]。
SUPERSEDED-OK CLAIMS_PRIMARY_ASSEMBLY_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7569]。
SUPERSEDED-OK INSPECT_CL131_29Q.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7533]。
SUPERSEDED-OK HANDOFF_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7534]。
SUPERSEDED-OK CLAIMS_HANDOFF_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7535]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK owner_primary_29n.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7300]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7169]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7170]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7020]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7038]。
SUPERSEDED-OK HANDOFF_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7176]。
SUPERSEDED-OK LOCATE_CL131_29Q3.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7598]。
SUPERSEDED-OK stderr.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9717]。
SUPERSEDED-OK ssh_log.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK request.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9715]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5820]。

```claims
C9700 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | f94e8f28f7d412b3a8555f1d1dc8cec491fd67869b59f6ee0130b304ce01881c
C9716 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stdout.txt | 0abc0c5e1e9b4b38024cc85b3de6fc2a02cd99dd35d24121a7fcd1ec801f98ce
C9757 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 47 | contains "FIRST STOP cache_build.py LENGTH STATIC REJECTED"
C9730 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | 8 | contains "不把新信息倒推给旧号"
C9739 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 27 | contains "仍保持失败"
C9731 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | 6 | contains "实名交共用短口后六十分钟内受理"
C9743 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\lex_locate.txt | 15 | contains "31685 2026-12-29T15:00:19.926Z assistant message 短口交还统筹"
C9714 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\meta.json | 96d8a09f1f746290cafc6d7dc192dfea75b4cc86c4646ae131b4e1cdf0141ffc
C9701 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_LOCATE_29Q3.txt | 79c187f4975bc31111c7c3d58276b9c6937a872d1fb1748641a38fdec9f6e53c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C9734 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\basis_locate.txt | 543 | contains "bound files observed= 24 expected= 24"
C9705 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\basis_locate.txt | 0c16eccba664d38eb58120a5d4e6ad7d10997d922031d07effbc4b40053c3c63
C9702 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\zero_locate.py | fccaa8e636a0a20f9752c5b075c58eceba155444fbcd8e3bd997f8fbca31f9f9
C9703 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\zero_locate.txt | 46978ba95e1303134489d30786300e410e1780b6f5e874b5728883256509eff8
C9733 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\zero_locate.txt | 4 | contains "last observed= RESULT: PASS"
C9704 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\basis_locate.py | 7a150c15d785b397efbed74638bd778aecd34572c1d6f85f31adf54dc33fb798
C7602 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\locate.diff | 4b99e1af9d32ecb01e3329aa7625065abe5c6bcef8b40c0a77851edec977ecc5
C9738 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 26 | contains "首个 73 输出一行"
C7574 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\STOP_CL131_FIVE_29Q.md | 1eafa3ebf883495be020ce11d91f70fc01e154d793b1e5a41ba4705fb6ce6753
C7575 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\CLAIMS_STOP_CL131_FIVE_29Q.txt | 4d6d60790fa7e32778aa2d347daee21b68c99b1f43b7c1eef8f6e1f4c0ad9eeb
C9735 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\STOP_CL131_FIVE_29Q.md | 12 | contains "两流均为 0 字节"
C9736 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\STOP_CL131_FIVE_29Q.md | 14 | contains "无法分辨触发文件"
C9737 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 30 | contains "现行原件不能直接切到新位置"
C9773 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | 5 | contains "只加首个不合项的名字和类别，不改判据"
C7568 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PRIMARY_ASSEMBLY_29Q.md | dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee
C7569 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_PRIMARY_ASSEMBLY_29Q.txt | e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9
C7533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C7534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4
C7535 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_HANDOFF_29Q.txt | 3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7
C7607 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 178d1aec4fcda2b08bcc2bd80d99afa1cdb4cb22952e666412adede5ec41b6f1
C7608 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_HANDOFF_Q3.txt | cea602fd942dea16548f5cc73970df8660d38ec6b2998c11905ab0dc46b5d51f
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C7169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C7170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C7020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C7038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C9732 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_LOCATE_29Q3.md | 7 | contains "仅原请求，不改命令"
C9742 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\lex_locate.txt | 4 | contains "31610 2026-12-29T14:57:11.606Z"
C9706 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\final_locate.py | e56370e97a7a2c27f1fc4c251927d64c32ee63ea0a53987be9c40e9f7c6fe6c1
C9707 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\final_locate.txt | bd7098bc6a65d823be8c1230fb7e18bc40925885671c4ce65d6f897b0b1d9d34
C9740 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\final_locate.txt | 78 | contains "next by number 12862"
C9741 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\final_locate.txt | 81 | contains "unchanged request observed="
C9744 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\scan_locate.txt | 49 | contains "LOCATE_CL131_29Q3.sh --timeout 90"
C9745 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 19 | contains "2026-12-29T23:00:11+08:00"
C7598 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 6e6fc98aa6c2df14aafb92b50e547db6fdcc6fc2a4bf2f757d0e9feca140916f
C9713 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 67d776610f7c867a0ceb6f710039f77a3e536b81958f34a1c7709d21cce03674
C9750 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stdout.txt | 1 | contains "MT241-Q3 STOP cache_build.py LENGTH"
C9708 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\issued_locate.json | c969ae7ac997fdf1578bc76cd0b2320e674173e89a9866955ec6daf6fbd4da32
C9746 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 19 | contains "2026-12-29T23:00:14+08:00"
C9747 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 27 | contains "wrapper exit observed= 0 expected= 0"
C9748 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 41 | contains "FULL STATIC actual SSH observed= 73 expected= 0"
C9749 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 29 | contains "[ssh_log] #12862 host=10.4.42.241 rc=73"
C9721 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\scan_locate.txt | d45a68ee2fafe878e26897ff9da06e8fefec8498c247d0173f0c18be34d87467
C9717 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9751 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 16 | contains "lines 1 bytes 36"
C9752 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 18 | contains "lines 0 bytes 0"
C9755 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 42 | contains "FULL STATIC row count observed= 1 expected= 7"
C9756 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 46 | contains "exact allowed name and reason with LF observed= True"
C9775 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 48 | contains "The following RESULT concerns archival and classification only."
C9709 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\receipt_locate.py | 41f1239e50251c8c8db737c2a9b442283af944e54fdbaf98a95852923270949c
C9758 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 11 | contains "cache_build.py"
C9759 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 44 | contains "need(before.st_size == length, 73, name,"
C9760 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 45 | contains "fd = os.open(name, READ, dir_fd=root)"
C9761 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 24 | contains "raise SystemExit(n)"
C9762 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 41 | contains "for name, length, expected in FILES:"
C9774 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\LOCATE_CL131_29Q3.sh | 22 | contains "MT241-Q3 STOP %s %s"
C9763 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 17 | contains "无法区分换行、截断、扩充或不同版本"
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9715 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12862_10.4.42.241\request.txt | 232b6b90c76de95b79f81f552bb84e57c261d5cabee239d39b73230dd23a335b
C9771 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 12 | contains "lines 10 bytes 394"
C9772 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 14 | contains "lines 76 bytes 3272"
C9753 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 23 | contains "LF request SHA observed="
C9754 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\receipt_locate.txt | 24 | contains "wrapper CRLF copy bytes equal observed= True"
C9710 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\check_q3.py | f43fceb582bb19a9eed13de010f2cf14a625b853b7914e735506c04a5a9d49e0
C9711 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\PLAN_Q3.md | 70bb4dbf2a30b92365701cb48444fb69b7559079b67ed6f761d72dfeb2b68ae5
C9712 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\CLAIMS_PLAN_Q3.txt | a8392ce7a0df6549cec9bd1fb6f1c3845954c38491de00030b8a0ea6b5cb6b21
C7601 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\check_q3.txt | 13e81fea830447ff40332dc58531bd74aad917796c18cea697cbc2ffa4e75495
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C9764 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\HANDOFF_Q3.md | 46 | contains "第 67–143 行五件各四个单改失败"
C9766 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\check_q3.txt | 60 | contains "POS complete frame observed= (0,"
C9765 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\check_q3.txt | 55 | contains "NEG changed threshold observed= False expected= False"
C9767 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\records\check_q3.txt | 67 | contains "NEG 73 cache_build.py size observed="
C9720 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\scan_locate.py | a3c846bf039e01f005613ae9a4aea166ffeee838679346f3e69f5d60d449c896
C9768 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\scan_locate.txt | 66 | contains "SUMMARY 31550 31730"
C9770 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\scan_locate.txt | 69 | contains "Wrapper #12862"
C9722 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\lex_locate.py | ddbd88c11d8a20a1d72970709568389781c05823ec18d1392b529a79ff6de0a8
C9723 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\lex_locate.txt | 9f8d135ccf9e38ce950872c80de1536ce437e841bc091d892a619c42e56e6f06
C9769 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\locate_q3\records\scan_locate.txt | 67 | contains "FLAG lexical occurrences only"
```
