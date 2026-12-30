# 科研（11）两格行政补证　一次受理和核退的合成计划 [C3200]

Tier 1 - 正确区分已核、缺项与拒绝，不能从核销成功推断原证或退出成功 [C3200][C3210]。
Action: none

## 第 0 步 [C3203]

有效旁证存在，原字节、填时正文摘要及末行 RESULT: PASS 核符。本人两条原答各第 7 行分别同意限缺项各一次、暂不实算。已比前单相同的 13 个行政引用，未见与本岗段理由矛盾的证据。只准备本机候选。两格各自的签收保管人及独立物件身份还未在本岗证实，不能据这份计划签发 [C3079][C3080][C3200][C3201][C3203][C3205][C3206]。

## 新增验收计划 [C3211]

本目录唯一检查脚本 check_holder28.py，SHA-256 c72fdc765b4ad1e41ae26bb3f491a4fdd6269fde88d323e1c1f9f462055ab984。新候选 holder_once28.py，SHA-256 975368cba0bb4d1d2f8d4666f9e83d74709de268f5ed02eb7aa157963932dc01。复用 link28.py 的版本常量及编码。试验前核两件固定摘要。各行用同一检查脚本，预期及单改例据下表与脚本，计划文证通过才首次运行 [C3142][C3210][C3211]。

| 接口及入口 [C3210] | 独立正确例与预期 [C3211] | 单处错误例及预期 [C3211] |
|---|---|---|
| T1 三颗及限列 ndp [C2828][C2827][C14] | 正例模拟一次取九个行政对象，三颗各验签收、关闭、同号部署与终态。只缺中颗关闭时只取一件，不报签收已核 [C3200] | 加混存阶段、换保管人应在核销前拒。换颗、错标记类型、前驱错、配置错、终段错、原退出错均在指定件停止，无状态流 [C3211] |
| AutoBot 三颗 ab [C3029][C13152] | 正例只取三件行政签收，按原编码接口核产品和成员，第二颗没有部署日序时该项留缺 [C3200] | 缺纯行政证明或换编码在核销前拒。另各改一处颗、成员、写出版本、日序，读到该件后即停，无状态流 [C3211] |
| 两格受理与核退 run、finish [C3200][C3210] | 逐格单次，退码均正常，无停报，收件须为精确三颗状态，限定成员不外发 [C3211] | 分别核销丢回信与中断，原例再受理不得再读。退码、子退出、错误流、停报、报文摘要、原命令、签发号、状态尾部逐项单改，两格分别拒绝 [C3211] |

核销与真实进程只用替身。验收不检验历史出处真实性、身份签发、站端环境、网络或实物。替身出口有额外字节也须拒。没有批准读取研究件 [C3200][C3210][C3211][N01]。

## 前提文件、运行与扫描 [C1800]

- 授权前提为派发、有效旁证及两条答复 [C3200][C3201][C3079][C3080]，第零步工具与输出 [C3202][C3203]，原单对照工具与输出 [C3204][C3205]。直接沿前单两格结论、回执、文证输出和合成原件 [C3206][C3207][C3208][C3148]，前单自用索引错误及另版保留在该交接的前提节，不在此单复跑 [C3206]。
- 两格对象与用途前提 [C2817][C2819][C2826][C2827][C2828][C2829][C14][C2824][C3029][C13152][C1922][C1996][C2310]。背景为前单 [C3100][C3101]、分工与并行规则 [C13][C27][C1800][C2591][C2592][C3000]、原停点及用途边界 [C1816][C2707][C2717]。仅引用本机已核原证，不补查旧停点，不推断对象不存在，无查缺目录或站端观察 [N01]。
- 程序底稿 once28.py 仅作起草记录，未运行。验收前另存 holder_once28.py，核销必须收到本号与本摘要，签收和关闭可独立选择，避免再取已核项。仅后者与原 link28.py 为候选，检查脚本只载两者，余用自造材料 [C3209][C3210][C3142][C3211]。
- 工具命令为 python -IB -X utf8 加对应脚本，原样输出在同目录 records。原 v6 入口另传正文名、核前摘要，按绑定设计读取 [C3144][C1944][C1945][C1946]。本会话扫描工具和原样快照 [C3212][C3213]。同一时段前单收尾另记，脚本间接读写按上列补足 [N01]。

快照 L102552–102692 共 17 次调用，词表无命中。之后整理计划、核摘要及文证，后续增加收尾快照 [C3213][N01]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C14 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_outer.py | 6606e5bc1412be38597699aca1f451be346485fd6963727d6aadafe546572602
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C1816 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLOSE_CUSTODY_PC_20261227.md | b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc
C1922 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FOUR_FIELDS_PC_20261227.md | 7cafeb8f3f482e7512023d9fbb2fd59216c3f5cbf84438187e42350af17cadce
C1944 | sha | T5\cl958_reviewer_tools_v6\r3\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C1945 | sha | T5\cl958_reviewer_tools_v6\r3\review_rules.py | 1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505
C1946 | sha | T5\cl958_reviewer_tools_v6\r3\README_v6.md | 71b8b0878a4a115a1ce4c154fb06b509adb45f06811c5de56345ac809829d2d9
C1996 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WOMD_FIRST_ID_241_20261227.md | b4344e450048d7c8b57ed836ce0a34e6b49f3d53d32abcd71d7380703b752b9d
C2310 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_CARD27_BYTE27_20261227.md | aaa531f2e4174e28fa8ca34839b57fc44141f12959be55ec71c5b3c3b223207b
C2591 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOURCE_RULE_PARALLEL_20261228.md | ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d
C2592 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt | 643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3
C2707 | sha | T5\cl_mainline_coord_resume_20261226\takeover\QUEUE_FALLBACK_SUPP02_20261226.md | 97e10e9848e224470c104097d1074736e6dae9c766bf7435ede5942959a9cb72
C2717 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_B3_SPEED_SYNTH_20261226.md | 38c833e980213ece4a8ef783e06728029cef102e0da01f1c1d8d736374aec03d
C2817 | sha | T5\cl1329_keyan11\REPORT_T1_START_20261224.md | 0ee000518075ba4186baa5ff3424458a56fd3753eaee41fface6b5cfb3f0c5d9
C2819 | sha | T5\cl1329_keyan11\ndp_t1_prelaunch\RELEASE_NDP_T1_FINAL03_20261224.md | 2714a4112753e47b8cb43ab0582bbaf670ba1fb8d1e104a8903cbd6c9addfcb0
C2824 | sha | T5\cl1329_keyan11\b2_1226\pc_receipt_trace_1228\TRACE_AB_NDP_PC_20261228_r2.md | ec9e2fde07443b2be38908622d83e579b766c04a852ea18117ec399c92a00900
C2826 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\entry37.py | 280a2ccec76f71aad25d3ca86fccba68759261c29819193a5221246d283f3ce1
C2827 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_run.py | f7dc4997500222aeab05f7dd12fa00f9a0d4e3e4b4fac815f02d54ae7e462806
C2828 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\t1_site.py | 5e1ee5e0fc25201fdeb60917b8c156e11014ab1186b57c624ff1f51522390b0b
C2829 | sha | T5\cl1329_keyan11\ndp_t1\r5\kit05\t1\accept30.py | dceb60852eff04090313f82cbc21ce4b03e1e8c0246a77d2e8f2f115f630f65d
C3000 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\authorize_evidence_28.json | 4fd158c7c6be032810b2cc9f4ce79ba95c10dd793ec14845d76a2bdc661a0fa4
C3029 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_custody_1227\records\assembly_and_admin01.json | 1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1
C3079 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_oldfour28.json | 9b64fad55d3b78f57c985f11c4c62bcf8244a422444e26fe84ea91c1ace876cb
C3080 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_twohold28.json | 30d0dbf900e0f47b3f2fefd47029fb0fc0ed38f0aeb62e4da7af2c901a8d2db4
C3100 | sha | T5\cl_mainline_coord_resume_20261226\takeover\BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.md | 71a439fd4bed85a77d4841698cd7910e713f797a294a9c2c43ddb247041142b4
C3101 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_BUILD_EXISTING_EVIDENCE_LINKS_PC_20261228.txt | 786e1c44490fe71e298521f1540691671c1c9fe8fcc484b1c661911e43ab2032
C3142 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\link28.py | 70b829e3adb3e2cd43f79063810e7dd93027a2c04e30064f2d06a07f05d085ac
C3144 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\gate_links28.py | 8c13955463b14040c06239823f84c2dbfbed3c1a97a3d83eff93f7c35debe604
C3148 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\check_links28.txt | f8ab2b60d5097b76bdc5a4af62e98dd050b5e0ae0dafbb43f799ef73f218c1be
C3200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.md | 31ebce6867bc4f73ef89571a3591c3727e8ed34294de83bbb947fb6f3b436dfd
C3201 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_OLD_FOUR_ONCE_AND_WAYFORMER_SUMMARY_20261228.txt | 1fc6862dd1b6852c0cb9561023542144d5ceb00f218df8aa804e5e5f9c9cb5c4
C3202 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\zero_once28.py | e1ee6f522a7bd9ebc6f733b360755646d0c55274d375518234e4712bafec2118
C3203 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\zero_once28.txt | 4e61e609ae4271c01d1e7ee2008f4233f033f035f5e64a06e36943ea7ccb642c
C3204 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\authority_once28.py | 2cf407267a797004f23a5c9dfbeae8624510526bed230013dd494d7eaac2a4e7
C3205 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\authority_once28.txt | ed8cf2b3cb3a71cb1e0c9e1a3be427d1c40bccf06b4fdba00fe2f9f3cafa1b07
C3206 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\LINKS_AB_NDP_PC_20261228.md | 8987b645a2be6b9e53f352d3ceaf21db1504398d755c3480376839613bae81cb
C3207 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\CLAIMS_LINKS_AB_NDP_PC_20261228.txt | 61e492de51aeadeecbea75258818ae243e08be933dda911d15d1d4fb1a24d5e7
C3208 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\delivery_links_gate.txt | 181535ae94762c688ca4bc57a4b10efeb2524c1c203e170c8f74e512859fc29a
C3209 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\once28.py | c2f8ef1125ea1b20e863bd5db791182311d38872512dfbd3905af7795324956c
C3210 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\holder_once28.py | 975368cba0bb4d1d2f8d4666f9e83d74709de268f5ed02eb7aa157963932dc01
C3211 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\check_holder28.py | c72fdc765b4ad1e41ae26bb3f491a4fdd6269fde88d323e1c1f9f462055ab984
C3212 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\scan_holder28.py | 1449990c1a96d3ed9fc7c5f1ae73514740a355b78a706534435914b2f427903c
C3213 | sha | T5\cl1329_keyan11\b2_1226\evidence_link_pc_1228\records\scan_holder28.txt | 835f671ff040a41dee313b6ccd9d386ec0d6a69e86d472d8ae590a782d25e6d7
C13152 | sha | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\columns.py | c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976
N01 | nocode | 本岗操作说明、核对范围、未见反证或未核边界与快照后手工补记，限本次本机任务，不推断站点和其他岗位状态。
```
