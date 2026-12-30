# P12 AutoBot AB29K01 原演练值守 [C4038][C4642][C4752]
Tier 1 - 限本号受托监督记录 [C4752][C4753]。
Action: read-only
台北 2026-12-29 11:07。我批准原口串行，在收到启动回执后按已核原状态程序 C4738 用 C3895 向 10.4.42.241 以 --script 与 --timeout 90 取本次行政回执。首查及时，长作业按进度错开续查至终态，不重复启动。仅看本号行政回执及受监督进程与唯一工作子的本次时间、活动及峰值，终态核同号绑定、退出、阶段和漏采。失败留原证，不改件、不重启、不试探其他进程、不开输入和研究件。无新增读取、交付或评分权限 [C13][C27][C1800][C3895][C4038][C4642][C4513][C4667][C4730][C4737][C4738][C4752][C4753]。
SUPERSEDED-OK ssh_log.py 原站既定渠道，第 12 行两处路径是命令检查字串，只可读本机原程序中的两个常量。两处实目录禁止访问。第 36–58 行写出仅在本机审计目录 [C4752]。其他专项版本不适用 [C3895][C4201]。
首稿漏写原日志口版本依据，仅补依据，保留原拒 [C4752][C3895]。

```claims
C13 | sha | T5\cl_mainline_coord_resume_20261226\takeover\OWNER_1308_20261226.txt | e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4513 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\link_h\29i\next\supervisor\supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C4642 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_29k.json | d71214c20a86139a0b73eda26b78e827433fad3a6558225b796c2f2967587d9f
C4667 | sha | T5\cl1329_keyan11\primary_29a\p12_29h\meter_h.py | d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce
C4730 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r4\meter.in | 565cdb36866b1b346f117edaa0a18f44995f5becdc20b66354de746023570406
C4737 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r4\AB29K01\start.sh | 2b589c55cb1e0bc67568bb216bea6ff041595289fc15b8f3d3f9805a2e30f939
C4738 | sha | T5\cl_mainline_coord_resume_20261226\takeover\abmeter29k\r4\AB29K01\status.sh | 25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e
C4752 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P12_AB_START_29K.md | 8b4a74bae37a6b664d1c0d48aee56c1fa3baa197b113af3ee7a58a51319cdce9
C4753 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_P12_AB_START_29K.txt | 74bdbf47c076780095ddd79281936f5be7fc6dc513e271010de3cdc7d42e4501
```
