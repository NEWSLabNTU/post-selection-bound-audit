# P12 逐格请批与首两格接线单 [C4038][C4557]
Tier 1 - 先交科学侧走查依据，分别备齐原岗进件。现场单另立 [C13][C4550]。
Action: none
台北 {{NOW}}。我批本机工程接续。四格方法和判据在首格真读前一次定齐，此后不因结果变更。按负责人对审批单的修订，首读绑定的账本摘要一致即可用，不为缺历史签收单独等待。碰到标签或越出名单立即停报。原域工程失败修复后可同范围再跑，保留首错。MTR 另案 [C13][C27][C1800][C3875][C4038][C4550][C4557]。

## 同步给走查与易逝证据清单的边界 [C4556][C4550]
- 首两格为 Wayformer 和 AutoBot，各自独立。外监督 C4513 的 supervise(cell,worker_entry) 用本解释器启动唯一隔离子进程，实际参数模板为 <本解释器> -I -B <该岗核定的绝对入口> --p12-meter-worker Wayformer 或末参数 AutoBot。禁卡。未填实路径和逐件登记前不得发站。待实退一次后才由 after_wait 定终态 [C4513][C4526][C4532][C4533][C4560][C4572]。
- Wayformer 从 C4534 的 worker(take_verified,retain_in_memory) 进入。本轮四世界由同进程内确认，科学结果不落地。AutoBot 从 C4565 的 bind_supervisor 和 make_owner 接 common.worker；只在本号独占处写 START.json 与 OWNER_RETURN.json 两个行政标记。第三颗旧 S0 不开，在获准原账缓冲重建并核整件摘要。两格行政流仅有终态、退出码、分段时长与树峰值及漏样、未测、失败阶段，不出研究行或指纹 [C4513][C4532][C4534][C4535][C4560][C4561][C4565][C4572][C4573]。
- 两原岗各补可核的受托入口、实际命令和写出白名单，列清原域内逐件身份、首读绑定、无标签来源、锚点与隔离依据及未齐项。落实可做的接头与核验，沿原物料，当前只办本机，不开实件，不假代授权。原岗先回阻断实际命令的最小缺口。首个实演完整格单报墙钟和峰值内存。科研（11）并行交补充 02、03 含签页的程序验收逐项依据和真缺口，可补普通工程接线，已验不重跑。其余两格沿原分工并行备件，不挡首两格 [C4038][C3875][C4513][C4532][C4550][C4560][C4562][C4563][C4564][C4572]。

## 逐格决策 [C4550][C4556][C4557]
每格单独齐验原域造数演练、补充 02 与 03 程序验收、科学侧走查和易逝证据清单及拟放行句。第一格齐即单独报本人决定该格机制真读，不等另外三格。届时若独立模块补充 04 尚未齐验，同时报是否等它，其他工程照走。本件不授权真实读取、评分、推送或额外留存 [C3875][C4038][C4550][C4556][C4557][C4558][C4559]。
SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 按已签主件和全部生效补充合用，首稿缺本版本说明，保留首份拒件 [C4556][C4557][C4568]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3875 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_WOMD_29A_EVIDENCE.md | 7934849f84ef09d9559d1dd019a184446aac8ed7f40762765597c0f86d8ccf2e
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4513 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C4526 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\records\runtime_open.tsv | bf3f4c1e7d95d035240cabd4998026e9c778f14c0bf745070f7510ca14e5af33
C4532 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\HANDOFF_SUP_OPEN.md | 9a5c8e4998f2eaf6c33c9c48241c20c6a5525538bfaaf92ffd5b957a7ba2a473
C4533 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\CLAIMS_HANDOFF_SUP_OPEN.txt | 9aef29a6b9d10b82ff2fd806b15212c6e284f00ee84b3902a04a8c5dfc710428
C4534 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\owner_c4513.py | 5000dfed05edad06883e5eff1b743b1b02624d8e900136ad22900451886467c5
C4535 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\records\c4513.txt | ebdf971935b87d2fee00a29c6d35dcbca1cccba97af5fc9c2e5f10a35d1f7d4f
C4550 | sha | T5\cl_mainline_second_use_20261226\NOTE_TO_COORDINATOR_SUPP04_AND_SPEED_20261229.md | 3f21254d7968936abd2bb0611b8641bc3346ac274bf3483f3e1fa179ba43f43d
C4556 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md | 437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e
C4557 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29j.json | b8102c2b05939e8f2653d6db2542d852df6c44804cb83ab60ed0a309c6e142f8
C4558 | sha | T5\cl_mainline_coord_resume_20261226\takeover\SIGNED_AND_DISPATCH_SUPP04_29J.md | c9edde327972d67b5f479399d332366f293476e56cd49ce18125847917548658
C4559 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_SIGNED_AND_DISPATCH_SUPP04_29J.txt | b230c8ad3ab3653148a37384c6a087b62b5b05bf74408ff0f78bd19aecde7b62
C4560 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\HANDOFF_AB_C436_OWNER_OPEN_29I_R2.md | 4f0e8fcc4c9801ee4abd223330aebcb901a524a569be83bc6d0190ef11f277b8
C4561 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\CLAIMS_HANDOFF_AB_C436_OWNER_OPEN_29I_R2.txt | 3d9ea29f39f9c2bd20873493f9071c5e33b6a2709dd14e4c59ba663230af3050
C4562 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r9_MERGED_FINAL.md | f999b832ea3dc0e5b8d2e737be3fb065ad46001a0da3b0e88b0cc69d5e9d7519
C4563 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md | 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752
C4564 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md | 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9
C4565 | sha | T5\cl436_womd_reader_implementation\s12\records\p12_29h\fit_h\29i\next\autobot_c436_owner_r2.py | 3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3
C4568 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_PER_CELL_29J.md | c0de02f1d78cde93f9d10d01743dfe9fd6a2890d3225a74940d66774e0c6d2b0
C4572 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\HANDOFF_OWNER_NEXT_29I.md | 1a9dba707ed1b0ed9704da62574f10450d6e56c8686102b59bdf15604c6f3bf9
C4573 | sha | T5\cl1328_wf_origin\p12_29h\fit_h\29i\next\CLAIMS_HANDOFF_OWNER_NEXT_29I.txt | 1286ae801a46bcb2783ad51b7204c4fb156a500d9fa56bfe792aad80912ebfaf
```
