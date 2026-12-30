# P12 NDPNet 三件软件专用安装单 [C7014]
Tier 1 - 独立软件只装一次，异常保留 [C7815]。[C7012]
Action: run
台北 2026-12-29 23:15。统筹批准原保管人按本号和实际当班受理，按第七版双技能和 v4 先核原令、相邻回执、真实身份、专用附件、无撤回无在途及未占用，时间仅限受理，按下行 Unix 秒左闭右开 [C7815]。[C7013][C7012][C7015][C7296][C7297][C7712][C7713][C7660][C7661][C7737][C7744]
NDP_INSTALL_ONCE | ND29Q5-SW01 | ND29Q5-local | 1 | 241 | 180 | 1798557000 | 1798560600 | [C7714] | [C8102]

1. 现实名只交 NDPNet、side3 的原保管人独享口，不占公共通道。按原保护原账户的持柄和单独完整访问附件，与本单 T5 原件和审批摘要核实。本机独立新开受托 PowerShell，核实后仅点载 C8102，执行 Invoke-NdSide3 -OrderName 本文文件名 -OrderSha 填时后全文摘要 -ReceiptSha 本文相邻回执摘要 -Issue 一次 [C7815]。[C8102][C7590][C8103][C7738][C7739][C7744][C7716][C7189]
2. 只用专属原包装器 python -I -B -X utf8 原独享包装器 10.4.42.241 --script side_only.sh专属绝对路径 --timeout 180，原字节不改，原帮助丢弃，禁卡和转储，仅原根新建 side_q4 及三件，程序量 28869 字节，另留四 MiB 三十二节点，含本段管理件，其他已落不二扣 [C7815]。[C7714][C7715][C7718][C7716][C7737][C7701][C7700]
3. 实核原请求、唯一索引、元记录、已核双流、内外真退零、空错、正时点、整帧 SIDE_READ_BACK 和三件逐一对应 [C7815]。既有件和旧账不改，不启业务或私人五件，不碰研究输入、模型、评分、真值或封存。先报行政实退与交还，再交前提、命令底单、交接和回执。失败即停并保留现场，原号不重发 [C7815]。[C8103][C7739][C7715][C7716][C7712][C7713]
SUPERSEDED-OK ssh_log.py 仅核原字节与固定字串，不调用共享实例 [C7815]。保持真实独享保护、审计同号和完整流。原 support8 及旧版点载程序不适用 [C7815]。[C7189][C7296][C7297][C8102][C8103]

首稿四处漏标计划留拒，另版仅补引用，访问行只增注释引证 [C7815]。
```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/ # local guard only [C7714][C7815]
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/ # local guard only [C7714][C7815]
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\dispatch5.ps1
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\dispatch5.ps1
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\side_bind.py
RUN | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\side_bind.py
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side_only.sh
READ | pc | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side_expected.json
READ | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
READ | 241 | /home
NOWRITE | 241 | /home # original chain [C7714]
READ | 241 | /home/thsxw
NOWRITE | 241 | /home/thsxw # original chain [C7714]
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
NOWRITE | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python # original chain [C7714]
READ | 241 | /dev/null
NOWRITE | 241 | /dev/null # original chain [C7714]
READ | 241 | /home/thsxw/P12_ND_29O01
WRITE | 241 | /home/thsxw/P12_ND_29O01/side_q4
```

```claims
C7815 | plan | ND29Q5.P1-P3
C7014 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C7012 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C7013 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C7015 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C7296 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AUDIT_29O.md | a50a4ce6db4d5acfd6ac6085fae9cdbdc2e576f13bd6addf68499d784da97c13
C7297 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AUDIT_29O.txt | 51ea966ba9ade49caf17ea45ff9b575d5aa2e80dec7b607bcddaf11b9723524a
C7712 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\HANDOFF_ND_Q4.md | b7e53f7dc26beaf278abb91629add016a30ea8d5aacff247f38f72795f7d0995
C7713 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\CLAIMS_HANDOFF_ND_Q4.txt | 3133608b1ad10634913777cff750715a250e01ca228a57ded5f49a7d826326b4
C7660 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\sw01_r2\RECEIPT_SUPPORT8_R2.md | 20c9f3f953f8ca0591b7b9f5cc9bd56eb923a2b09f97e18de0dfb1fade5837de
C7661 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\sw01_r2\CLAIMS_RECEIPT_SUPPORT8_R2.txt | 78a0a126df23fd780a37cc259fdae5fe78270667043945992be7c093dfb10e83
C7737 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\ACCESS5.txt | 81c14fe8415d0b95a378deb75684ef1986c856d2a0b261a4dedf11661a363eef
C7744 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\records\stage5.txt | 63bedf458ded70ba5bf13f9c470b28b50a1aef41211a0f76e99b81f13a425a0b
C8102 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\dispatch5.ps1 | 9de64724d982fe38e00fbd4648dd7cf91e5a9a043e2aea14dddda28bd6898b8d
C7590 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\preflight\hold.ps1 | 86af900254369e16782c251ab5a24c9e625129f81040656ff477fe22d5a717ce
C8103 | exec | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\side_bind.py | 6a8c70e276bfe18ead2a28b1540955f3807f52100875f0de626003c8ff4b42ba
C7738 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\records\parse5.txt | 9dd8f9f466027b12726fd84e5f35a1377f22f290d08dce3e8d65bdc93f1803aa
C7739 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\step_q5\records\test5.txt | 321a0c2f0131c6dca3214954f72dc48278e65e6f00bacae38730d1840bcd71dd
C7716 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\CALL4.txt | 55e9a374ff07549a43e6fa533566e462166bc8d072d433767ad3221297fef04e
C7189 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C7714 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side_only.sh | db94c0e288b9758b755ab072780fad53713abe91292a3c221024fef05378e6df
C7715 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side_expected.json | 5040b42390b47d08f9a3c2918ca1d9a41c7f92acc9fa48be38a3077092b2cb7c
C7718 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\p12_29m\29n\next_n\step_o\ready2\issuance_o\step_p\step_q\step_q2\r2\step_q3\step_q4\side4.py | dc8a082a9c0922644c4edc8015a4a992529720dff50248c3eb20aa4435e923c0
C7701 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\stdout.txt | be7c35174facfe6a54e97608905f3082b322e3460e0ba165bb55cfd84808710b
C7700 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12866_10.4.42.241\meta.json | 711cc31c1fa8b436c18d10f28eb623b0cdabfdb29de94145ce8b77947e9c822e
```
