# P06 现行五件软件勘验 29Q 首次异常交接 [C9400][C9410][C9450]
Tier 1 - 本件记录原令一次实际退出及停点。五件静态证据未收，不能据此认定装载或放行业务 [C9430][C9450][C9440]。
Action: none
台北 2026-12-29 22:43。118 环境原岗已回号及交还共用短口，原 MTR 241 版本岗可独核本次留存 [C9431][C9459][C9419]。

## 第 0 步 [C9400][C9401][C7012][C7013]
- 按第七版 research-core、research-analysis 及核对纪律 v4，先核派单与相邻回执存在、填时后两件摘要、回执末行及所记正文摘要。四组前件回执和十五份绑定按原范围复核 [C9402][C9403][C9433][C9434][C9404][C9405][C9435][C7534][C7535][C7169][C7170][C7020][C7038][C7175][C7176]。
- 权限与理由逐项核对。原岗负责环境勘验，原交班限未另批前禁发，本单只核固定五件。原 A 版清单作独立预期，未用其他副本替换，未把发布依据当作实装。原签发、分工、脚本及验收条件之间未见具体反证 [C7014][C7015][C7300][C9400][C9431][C9432][C9439][C7169][C5820][C9406][C9407][C9436][C9440]。
- 本会话台北 22:36:29 交口。发前只列编号见到 12860，未见同单已用、在途、撤回或冲突。原请求首句为显卡工具帮助。经系统批准后，窗内按原口发一次，未干预长时作业 [C9458][C9431][C9407][C9437][C9438][C9408][C9457][C9419][C7533]。

## 1　退出和停点 [C9410][C9450]
- 第 12861 号，台北 2026-12-29 22:38:16 至 22:38:19。包装器退出 0，SSH 实退 73，元记录与终端相符。两流均为 0 字节。22:38:23 在本会话交还。按原令保留首次输出并停在此号，未重发 [C9408][C9411][C9413][C9414][C9442][C9443][C9444][C9445][C9446][C9461][C9462][C9459][C9430][C9417]。
- 原件在 T5/cl131_post_seed2_tools/phase_b/ssh_log/12861_10.4.42.241。meta.json 第 1 至 10 行，request.txt 第 1 至 73 行，stdout.txt、stderr.txt 均为空文件。提交原件 INSPECT_CL131_29Q.sh 为 LF，包装器留存 CRLF，两种字节各按原用途核符。完整命令在 records/issued_five.json，包装器按设计追加本机索引 [C9411][C9412][C9413][C9414][C9466][C9467][C9410][C7533][C7189][C9408][C9460]。
- 原程序第 41、48、51、53 行分别检查长度、预期长度内未提前读空、到尾后无余字节、摘要相符，均可报 73。第 69 行待整组返回才写出。可逐件确认 0/5，无法分辨触发文件、分支、已核次序进度或差异总数。不得把空输出写成五件全错或某一件错 [C7533][C9451][C9452][C9453][C9454][C9455][C9440][C9447][C9450]。
- 原号留证器逐项打印观察与预期，重叠检查 24 项中 14 项相符。未符十项为真实退出、行数、首尾和五个明细行、整帧。静态证据拒收。留证器末行仅指归档完成。本机预期行不得转作现场回传 [C9409][C9410][C9445][C9447][C9448][C9449][C9450][C9468][C9415]。

## 2　验收计划与复用 [C623][C624][C628][C9441]
原计划、脚本摘要、首次手例依原件，检查程序及记录以文末逐件路径和完整摘要为准。原十正二十一反不重跑，本次只核既定五件与接收要求 [C7534][C9441][C623][C624][C628][C9406][C9407][C9410]。
- 固定文件身份。原请求和原 A 表对应五名及有序字节，合计预期 45856 字节。原正例完整返回，单改一字节预期退出 73 且无输出。该手例只证明拒收规则，不能反推现场原因 [C7533][C5820][C9436][C9463][C628][C9440]。
- 原号接收。按原令双退零、空错、首尾和五行逐字吻合才可收。原正确帧通过，仅改真实退出即拒。本次真实退出和空帧分别不符，不生成成功凭据 [C9430][C9464][C628][C9409][C9410][C9445][C9447][C9448]。

## 3　前提文件与破坏性命令扫描 [C7012][C9416][C9417]
- 原样附 records/scan_five.txt 逐行角色、支撑节次、命令及日志行段。自用 Codex 扫描只取本会话第 30900 至 31166 行，工具调用 33、命令事件 38、编辑事件 13，有交叠，未解析行为空。上单修引记录只作背景。无应有却未找到的具名本机文件，缺失的是原回传内容 [C9416][C9417][C9456][C9457][C9460][C9461][C9462][C9447]。
- 词命中原文见 records/lex_five.txt。第 30938、30950 行为上份引证和文字，31042、31045 行是本次同一受理和退出，31103 行是本机退出字段，31159、31165 行是扫描说明与匹配。未见执行删除。绑定程序按设计读入其既定依据。扫描不覆盖系统内部行为，截止后手补扫描读回、词命中脚本和原输出、本文、填时副本、相邻回执及文证工具读回，均为本机工具 [C9416][C9417][C9418][C9419][C9457][C9465][C9408]。

SUPERSEDED-OK DISPATCH_CHECK_DISCIPLINE_v4.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7012]。
SUPERSEDED-OK REVIEW_RELEASE_07.tsv 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7013]。
SUPERSEDED-OK HANDOFF_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7534]。
SUPERSEDED-OK CLAIMS_HANDOFF_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7535]。
SUPERSEDED-OK MTR_CL131_A_RELEASE_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7169]。
SUPERSEDED-OK CLAIMS_MTR_CL131_A_RELEASE_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7170]。
SUPERSEDED-OK P06_CURRENT_BASE_AND_P12_MEASURE_29O.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7020]。
SUPERSEDED-OK CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7038]。
SUPERSEDED-OK HANDOFF_29P.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7175]。
SUPERSEDED-OK CLAIMS_HANDOFF_29P.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7176]。
SUPERSEDED-OK OWNER_1308_20261226.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7014]。
SUPERSEDED-OK owner_primary29h.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7015]。
SUPERSEDED-OK owner_primary_29n.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7300]。
SUPERSEDED-OK SHA256SUMS_CL131_A.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C5820]。
SUPERSEDED-OK INSPECT_CL131_29Q.sh 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7533]。
SUPERSEDED-OK meta.json 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9411]。
SUPERSEDED-OK stdout.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9413]。
SUPERSEDED-OK stderr.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9414]。
SUPERSEDED-OK request.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C9412]。
SUPERSEDED-OK ssh_log.py 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C7189]。
SUPERSEDED-OK PLAN_29Q.md 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C623]。
SUPERSEDED-OK CLAIMS_PLAN_29Q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C624]。
SUPERSEDED-OK check_q.txt 本段只绑定派单点名的原版与其对应角色，旧许可不沿用 [C628]。

```claims
C9400 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 148b51f4bd0eb383ed001efb0b350171173c2e49cf533aea53fb255eb915b70e
C9410 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | f9c48370b7bf3cb4e71df3d079db253b755c8e968c7ef56afffe908e5a3d4ccd
C9450 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 51 | contains "STATIC EVIDENCE REJECT"
C9430 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 7 | contains "异常立即按原号留证不重发"
C9440 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 25 | contains "73 为长度、尾部或版本不符"
C9431 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 5 | contains "六十分钟内受理"
C9459 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\lex_five.txt | 26 | contains "14:38:23.695Z"
C9419 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\lex_five.txt | cf771aa484d912a57dbea6dcfaff624264ddf86c20805154c68f4488eda8cfce
C9401 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CL131_FIVE_29Q.txt | c031869ac03e1a8d6bc09a5fed3e16c444857f788b2029febf7f79391e067049
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C9402 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\zero_five.py | 4fb45128c1102dfe89911d6507f3e8505003aaf33a5fef1f7227555604968b8d
C9403 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\zero_five.txt | dae12032755ba98a3558d324515fe8d495b3212ff3923a3f8070fe5a033b0afd
C9433 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\zero_five.txt | 4 | contains "last observed= RESULT: PASS"
C9434 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\zero_five.txt | 6 | contains "recorded SHA observed= True"
C9404 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\scope_five.py | e05955dab7711cd4dbe02110e6ee36c4d825977a33cd744bb1a94726f88832b1
C9405 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scope_five.txt | 8f020b384b9064acb5af45d6c9005262fdfb8bc493866699862e79925b57bee6
C9435 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scope_five.txt | 499 | contains "bound files observed= 15 expected= 15"
C7534 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4
C7535 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_HANDOFF_29Q.txt | 3775250d0c5f2e3654967f713c78b3b7d54b8756c597d9c78b1f7b84d15701b7
C7169 | sha | T5\cl_mainline_coord_resume_20261226\takeover\MTR_CL131_A_RELEASE_29P.md | de0f4911799e67446ac6143d9c76421b49ca302d44b14e7ec6ae56d6fb00aa1e
C7170 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_MTR_CL131_A_RELEASE_29P.txt | 625485d96521c56289be37b3c9da9803e1c02f33dc2dde5bc73bc55d710d0313
C7020 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md | 6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec
C7038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt | 0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318
C7175 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\HANDOFF_29P.md | b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f
C7176 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\CLAIMS_HANDOFF_29P.txt | a7f598247c876870d5589dcf3bd2065377c3a8920caa5c63d36bfc0b502724b3
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7300 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary_29n.json | 4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b
C9432 | line | T5\cl_mainline_coord_resume_20261226\takeover\P06_CL131_FIVE_29Q.md | 6 | contains "--timeout 90"
C9439 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 22 | contains "若另批"
C5820 | sha | T5\cl131_post_seed2_tools\SHA256SUMS_CL131_A.txt | ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd
C9406 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\check_five.py | 90c8a918e483e057a2c8cfad55288926f8e460d82c5f557ed9b7afc6737d8f8c
C9407 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 06e873f783525624ff3dbe80dcc89ac8743425231a16110b47622f19b511c37b
C9436 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 185 | contains "fixed five sizes observed= 45856 expected= 45856"
C9458 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\lex_five.txt | 19 | contains "14:36:29.405Z"
C9437 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 189 | contains "next by number 12861"
C9438 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 168 | contains "nvidia-smi --help"
C9408 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\issued_five.json | f8f21814338078a0974e7d8839030f204ba0a365c522d0e3ba0487c24bcc48c5
C9457 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scan_five.txt | 50 | contains "shell 31045"
C7533 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373
C9411 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\meta.json | 36f480183eb258f355ef54d3b46426b7690af6070d121e0055f347a573ff3b23
C9413 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stdout.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9414 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C9442 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 15 | contains "2026-12-29T22:38:16+08:00"
C9443 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 15 | contains "2026-12-29T22:38:19+08:00"
C9444 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 24 | contains "wrapper exit observed= 0 expected= 0"
C9445 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 25 | contains "actual ssh exit observed= 73 expected= 0"
C9446 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 27 | contains "rc=73"
C9461 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 13 | contains "lines 0 bytes 0"
C9462 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 14 | contains "lines 0 bytes 0"
C9417 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scan_five.txt | b97beaef22f6cf60ef2bc84939c6304e28e85f0d10ecee8907f0290925f4bbf8
C9412 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12861_10.4.42.241\request.txt | 37b14849dfb11322c35f6650de48598df0fd9da5c65508f778e1f0b63e416de7
C9466 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 12 | contains "lines 73 bytes 3054"
C9467 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 11 | contains "lines 10 bytes 394"
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C9460 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scan_five.txt | 91 | contains "SSH MANUAL 1"
C9451 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | 41 | contains "need(before.st_size == length, 73)"
C9452 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | 48 | contains "need(bool(b), 73)"
C9453 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | 51 | contains "need(not os.read(fd, 1), 73)"
C9454 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | 53 | contains "need(found == expected, 73)"
C9455 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\INSPECT_CL131_29Q.sh | 69 | contains "sys.stdout.write(inspect())"
C9447 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 33 | contains "lines of output observed= 0 expected= 7"
C9409 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\receipt_five.py | 579b9e4117f21148665414f88d4543c316e362ece2b0fdf7b1a8f8829562753a
C9448 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 41 | contains "exact frame observed= False"
C9449 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 50 | contains "matched/expected 14 24"
C9468 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\receipt_five.txt | 52 | contains "RESULT below concerns archival only"
C9415 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\terminal_five.txt | 5b45a4c8be6874565bc57dc53bb9ba42a88f17eb198a9640d8ca362c48c1e89e
C623 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\PLAN_29Q.md | 2d60c8eb0cb87640eda82c013f485709b193c27ffc483f6ead11fb8c19ab148f
C624 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\CLAIMS_PLAN_29Q.txt | 2ad2e21ec27c4c00c574d8edaa78a5927918be852f61e8dd9505f79efef7c576
C628 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\records\check_q.txt | d8b0b3a8285fd2cabae42a034ca4f2a9d6217e15d2167c3705b021d6e18bbd63
C9441 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\HANDOFF_29Q.md | 39 | contains "10 项正例和 21 个单改反例均符合计划"
C9463 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 112 | contains "NEG Q4 byte observed= (73, 0)"
C9464 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\check_five.txt | 117 | contains "NEG Q5 exit observed= exit"
C9416 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\scan_five.py | 334c277556609729de24bffc4e592ae8560fed4ec7f0b452bf7b4fa8961d93dd
C9456 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\scan_five.txt | 88 | contains "SUMMARY 30900 31166"
C9418 | sha | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\lex_five.py | be794d968fa755423c90ecbc68c55d6fc5ac9a4c4583ac52dc34dea0123070af
C9465 | line | T5\cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\step_p\ports\step_q\five06\records\lex_five.txt | 9 | contains "Never erase"
```
