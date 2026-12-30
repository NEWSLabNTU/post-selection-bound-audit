# CARD27｜243 第 12752 号设备与工作卷清点已退出，时段已交还 [C01][C12][C16][C22]

Tier 1 - 现场只反映采样时点。按原证核收，不能据此派计算。[C01][C13]
Action: none

2026-12-27 22:59 台北。第 07 版。仅交原统筹在本会话核收。[C24][C25]

## 一　实测与退出 [C12][C13][C14][C15][C16][C20]

原口记录台北时间 2026-12-27 22:57:24 至 22:57:25。包装器退出码 0，远端命令退出码 0，错误流为空。仅一次，已交还共用槽。时间取本机包装器记录，未查询主机时钟。[C09][C12][C14][C16][C20][C23]

- 第 1 行报告 GPU 0，NVIDIA GeForce RTX 5090，已用显存 14,491 MiB，总量 32,607 MiB，利用率（百分数）94 [C30]。采样时有负载，未查归属。[C10][C13][C20]
- 第 2–4 行报告 06 与 08 共用的 disk1 卷可用 2,735,482,793,984 字节，可用 inode 471,807,906。按原工作卷归属只计一次。[C10][C13][C20]
- 第 5–7 行报告 07 的 home 卷可用 247,365,255,168 字节，可用 inode 225,335,608。[C10][C13][C20]

## 二　第 0 步与权限 [C01][C02][C03][C06][C08][C22]

本人第一答和统筹本单给原岗独立一次权限。派发、回执及 25 项绑定已核，未发现与本单理由矛盾的依据。前次标题漏标的拒件保留，第二版已通过并回读。统筹在会话第 3171 行明确通知 241 第 12751 号退出交槽，发前只为编号核目录名，末号与通知相符，未见撤回、同笔已用或在途冲突。未打开其他编号。[C01][C02][C03][C04][C05][C06][C07][C08][C22][C23][C28][C29]

仅按本单原设备请求取卡和卷余量。未查询进程或账户，未占卡、启动实验、读取研究件或改动站端文件。118 和 241 原预留不动。BYTE27、S5 和原 06 源码未合均维持原处置。[C01][C04][C10][C13][C22][C23][C27]

## 三　验收、原证和命令底单 [C09][C10][C11][C12][C17][C18][C19][C20][C26]

- 统筹已核固定请求。包装器把原文件字节作为标准输入。原件 435 字节，meta 的请求摘要与 C2160 相同。本机 request.txt 经 Windows 文本模式保存为 442 字节，仅七处 LF 写成 CRLF。两份原件分别绑定，不改写任一原件。[C09][C10][C11][C12][C20][C26]
- [本机验收计划](PLAN12752.txt)和[核收输出](records/audit12752.txt)列出原始流摘要、前台一致性、两级退出、七行及缺末项 inode 的单字段反例。原例通过，内存反例被拒。只核已存行政记录。[C13][C14][C15][C16][C17][C18][C19][C20]
- 前提按上述引用定位。[命令底单](records/commands12752.jsonl)与[扫描](records/scan12752.txt)续本会话第 3069 至 3222 行。第 1–4 次为初稿与拒件背景，5–11 次为修订及第零步，12 次为工具，13–15 次为清点前提与原口，16–19 次为核收工具和原证。第 3186 行为唯一现场调用，对应 C10、C11 第 1–7 行、C12 全件、C13 第 1–7 行与 C14 空流。第 3202 行词面命中扫描器自身规则。截点后仅在本机整理引用、制文、过闸和回读。无新增现场操作。[C08][C09][C10][C11][C12][C13][C14][C21][C22][C23][C24]

修订与处置（2026-12-27 23:01 台北）　首次文证因 C30 的 value 类型未获原程序识别而被拒。按本次处置单仅将 C30 改为 line，逐字绑定同一 stdout 第 1 行，正文单列百分数单位。C13 仍绑定整份输出，原读数和判断不变。原稿与拒件原样保留，未再接站。[C10][C13][C30][C31][C32][C33][C34]

```claims
C01 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_243_NDP_20261227.md | 7521fc1e11b070922f6acfb8cecfe58c1eb2e0c2825a102b9ed1f433f9f5ee3d
C02 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_243_NDP_20261227.txt | ca66f36aa6480f463134a2aec38d99bd0fa8628d33797ad836bfbbcf998de144
C03 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_cards_bytes27.json | cf03f1734c296e9f5b86554185a0319675f26ae47e2fd8540b90dcf6bef6614f
C04 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_243_ORIGIN27_r2.md | 95f490c04424787fc28f23a2592035d191017c04b3f3a1c483650c71701924a2
C05 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_243_ORIGIN27_r2.txt | a2640f4a929c463eae54d86d6ab36ff7512c9a4d6f38f06a9fa9971f6a9a61e1
C06 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\pre243_r2.txt | 8accbbf5a0c7e47765cb167488f99f171058851d1b5010ba3cde42673a3c7307
C07 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\handover_r2.txt | bef395edec1a5a2456a735e46b7edd7c9e22c4bb19fe195736cba725b45dc724
C08 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\slot27.txt | d0e69dc6e310dba52853fbebef7877e958b14eccdb5f9c36bdc8b3c90c3d515e
C09 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C10 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CARD27_243.request.txt | e65a6b410b1440cb96a8c3ccf15588754633a4ea12c707e405e96b036e30419a
C11 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\request.txt | 8f8af1dd7f0315524dece306661ba5d4bec0e6528e659895bfd4c58b7aa3b26b
C12 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\meta.json | a98338b41057cf6b646c5a31f2b67fb2cf9b11e18ae7cb5de8003f1d9fe452ba
C13 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stdout.txt | d20f599a894cf39598fb2c629de6848929028bd7cd12fe72e15b502408a5871e
C14 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\foreground27.txt | a65dceccdd8229d0fded218766fcab23849c2f8c8cd03e6f27b46be140fb56ac
C16 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\wrapper27.txt | 41d5c519bf80e22e0b3117fc822c89ef6081b16c9202cd76e6ae601f2abdc161
C17 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\PLAN12752.txt | 9447f9b0fe90e526c626ff9205ccf90abe476d5c12117954973a148360bb8f6e
C18 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\before12752.txt | ce93a61bea0fc544880e0e90f59d1454bdbdced4853a4c63bfa3b4f569adddde
C19 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\audit12752.py | d4c319737d5135474935088a6d765f901f7e97c1577719e70fc3acb80b281b84
C20 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\audit12752.txt | 53a34f49c348ce8e8bd1e968c6eab2cc9322512a09a1d3ddf2bd9d7607495b7b
C21 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\scan12752.py | 651b65fd49a38b3685f1b9b77a694c666ce3210c2ae924a6b16fc51a008bcde6
C22 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\scan12752.txt | 6e4cd1ef1d0d2e59a19bee50003566765bb71110845a50b5518685d79c424230
C23 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\commands12752.jsonl | b65d9493e7518b34a4192a51e488b636b796d292e01fc75cd8d9cdde1534de42
C24 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C25 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C26 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card243_pre_27.txt | c99290ffcafe3763695ee6872e6b0813a3843484f91b5e5ed26102e00a12dd7a
C27 | sha | T5\cl_mainline_coord_resume_20261226\takeover\PREP_CARDS_AND_NONLABEL_ID_20261227.md | 7e05ea3646a9518fa8a9a0c4fb29733841a26c70e7a9f3dc796464945fc0e3f2
C28 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\pre243_r2.py | 2933f563812109743c13d628ec717792c6043ad72a8d89af5f4cc69f8a6280e1
C29 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\records\before_pre243_r2.txt | 691cffe597c3f9bf65188bf624156145a828e26a62e717088456beb0e2d4a7e6
C30 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\12752_10.4.42.243\stdout.txt | 1 | contains "0, NVIDIA GeForce RTX 5090, 14491, 32607, 94"
C31 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\RECEIPT_CARD27_243_12752.md | ee25aedc6fd59b624df656a313054de570e166429376917398da80ebde57fabc
C32 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\card27_byte27_origin_20261227\CLAIMS_RECEIPT_CARD27_243_12752.txt | 80449f2fa74ea12e4229f6d5da7e39a78f1a808bcaadb9a37e093479facb72f3
C33 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESOLVE_CARD27_243_LOCAL_RESULT_20261227.md | 60979b84b5b4af98861e8e12dde86a49ecd0e40efe56880f17c23a383ae1129a
C34 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESOLVE_CARD27_243_LOCAL_RESULT_20261227.txt | 9ff802255cc134dab8d251b8d52a2f8a14b11e510bd3f0d9057acc9e6eb458f3
```
