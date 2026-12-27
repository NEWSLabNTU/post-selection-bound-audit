# CL1322 · 02:44 交接依据及后续入口差异 [C001][C002]
Tier 3 - Unverified evidence could invalidate a one-time comparison. Preserve originals and hold the affected stage.
Action: none

科研（10） · 2026-12-18 00:15 台北 · CL635 research-core 与 research-analysis · v6 [C003][C004]

无新论文读数。沿总报 00:00:39 的实载证据。本补充没有再次接触服务器，没有核新产量。[C005][C006][C007][C008]
1. 原端按交接时刻和真实状态核 07。终收脚本第一轮独审已通过。先比对摘要，按原入口运行 terminal07.sh，不带参数。只认 07 LINKED CLOSE 及相应字段和真实外层退出。PENDING no admission 也可能返回 0。未齐不签发，异常保留原号。[C009][C010][C011][C012][C013]
2. 08 先验未用号、同卡、同环境、真实额度和争用。能整颗本地就用原独审入口，优先第二盘。无法独放时重算两盘整窗。容量未明不能预记，不能先读索引再改走另一分支。[C012][C014][C015][C016][C017][C013]
3. 只在乙适用时核分批候选。暂存按两张卡合计 3 GB，封包再留 3.1 GB，算入保留、竞争和辅助量，部署后第二盘至少 24.124 GB。开索引前私人 Lab Drive 侧按最多 13 批预留，含同期预算至少 1,093.72 GB，其他承诺另计。两侧都须用当时有效实余。60 帧解密权只留 118。这一入口未部署，现场无实测。[C018][C019][C020][C021][C022][C023][C011][C024][C025][C013]
4. 本地来源路径的 33 项中 23 项沿用。两端认同一份来源摘要。第二版本外部输入第 108 行仍要求 07、08 用原批身份，停用。第三版外部输入及调用端改成逐颗验证，实际旧批外层退出保留 1，06 独立收货退出 0，07 和 08 各自须有新收货。分批存储不套用这套本地来源。没有收到最终 07、08 回执或假设已经通过。[C026][C027][C028][C029][C030][C031][C032][C011][C024][C013]
5. 本地 B3、B4 的调用与接收改动已通过静态独审。采用 r2 的 33 项清单、r3 的两件外部调用程序。不得用旧版调用方。尚缺真实收货、双方现场绑定和未用号核准。这里没有批准分批封包的 B3 读取入口。[C033][C027][C028][C029][C031][C013][C025]
6. 分批首版回验后没有把远端文件身份保留到释放本地件的那一刻。首版停用。batch22_r2 将该身份纳入签名回执，释放意图和逐件释放前均再比对。只改保管和释放两件源文件，同时更新清单和部署正文。新版差异独审通过。复核只涉及静态程序，不能排除文件系统元数据视图迟滞，也不能替代现场读回。[C033][C023][C022][C034][C035][C036][C037][C038][C039][C040]
## 现在需要负责人决定的事项 [C013][C025]
没有。第二盘独放、双盘分配与私人备选沿原裁定执行。B3 只对实际采用的来源复核，绝不恢复旧任务。[C013][C025][C041][C008]


```claims
C001 | sha | T5\cl1322_keyan10\OWNER_CL1322.txt | cd9951e4eeaf36916890d410d660411272f1e61f43a55ddd65e9731912045566
C002 | sha | T5\cl_mainline_next_after1320_20261217\NEXT_KEYAN10_AFTER_CL1320.md | 28662f469929ba47fc1938f5de26fb1745323492c7fb5f93879f24895b894d67
C003 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C004 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
C005 | sha | T5\cl1322_keyan10\SUMMARY_CL1322.md | 085591c47758221bb9a7812bc0affd02e3f6b4aea09f52c51c5df4bf4278efd4
C006 | sha | T5\cl1322_keyan10\CLAIMS_SUMMARY_CL1322.txt | 5f815484167974ce4863d7966c492385f4b3d68b56e2d13985401343301e02b5
C007 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_ack07 | d081e3c475f53269493209d97c6cb83b1bc52b64b342442084f5301aa27ab253
C008 | sha | T5\cl1322_keyan10\work\start22.txt | bb5a38c4528ed786c0c5d042c11f36c815334664462bd2cbd581a0e616f7be52
C009 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\terminal07.sh | 3c6fdd84f10e125c02397a3c15e264365127612196df78ed1a8fe353c51b682e
C010 | sha | T5\cl1322_keyan10\work\rvclose22.txt | 23ba75ad0ef7ed8f9459b57c32b3131a4ef475f3ab9859966b0a7e69af72a69c
C011 | sha | T5\cl1322_keyan10\work\next22.txt | b6daae2b50aa5b17005fcc4e6219858dc9555364bd27144cfa92d8c231215f7d
C012 | sha | T5\cl1322_keyan10\ISSUE_LOCAL_CL1322.md | fe625f9992ae4da555b2156a1ba4adfe433805e38a2e2bbf501a6bd32c6fd619
C013 | sha | T5\cl1322_keyan10\REQUEST_CL1322_r3.md | 62ffa66cb62323a4c1b61ae774c1c41bf997ae8ff26a8852a59a8376979a9deb
C014 | sha | T5\cl1322_keyan10\work\independent22.txt | 149ee6ed09ac055693d0dd181f573bc8337b85312f1767956d1aaa13424b7891
C015 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\linked22\package\admit22.py | 1700ab1a041673144f0abeac60f85ef0dcf5eb30e4f89443405d68c9cd3ee7f9
C016 | sha | T5\cl1322_keyan10\work\split22.txt | 25e13bf9b6d028053f82e602b9b0048fcee43b16d515c391c52d653dff598ff3
C017 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1308_dense_receive\B1_r2\package\cl1306_keyan10\dense\storage.py | 6e2fa831e03899bc2ac5ee53cb49c222f12d961cf3cc83685a300a9f6cd536c8
C018 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\REVIEW_INPUTS.json | 153b966dce17082e7d70ada8f86ab30d4a6ebac45ca7d3b218288fd653678343
C019 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\package\MANIFEST.B1 | c4a7c88e7dd69a49de54104a7cddfdf5644c17ac7d360f727a21ed6b446cafa9
C020 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\package\admit22.py | ddc5a3bf60fc02d80a9272ac90c14e830d9d95f060f40a4b6cd8207543eb5736
C021 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\package\full60.py | 6895e029935ce56c10524dfcc773e1be5dd676c3d3451603ceca7f91f4c69d8f
C022 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\package\barrier22.py | c927d6d495173610cb11d97731c0e3afb0441eba5ba74a2e3afc4e45e9bcc398
C023 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22\package\keeper22.py | ff8ca08cad0c1b9da6c532ad7d14585d8314a923fb8c4bee0fd4dd6ae505e6db
C024 | sha | T5\cl1322_keyan10\work\next22.py | b466d720618e3317fb4027aab4c9a3822d0535d0b6ffb6fd00ab61fcdb7c4c87
C025 | sha | T5\cl1322_keyan10\OWNER_EXECUTE.txt | 59f44d8f23029c5a1b7e4dc876127e7541fbab480593bdd1fedf51b8371403cf
C026 | sha | T5\cl1322_keyan10\b3\r2\AB_inputs22.py | b65cdc48292ecd945442bb78d9dbe452098d2367f832f772ac27a35745c2b427
C027 | sha | T5\cl1322_keyan10\b3\r3\AB_inputs22.py | 8c50af56bb7b4ef90b0685140c86e40b7310dc59d1be979d75a4ebdbfe2d7a99
C028 | sha | T5\cl1322_keyan10\b3\r3\site22.py | b189fa7e1eebf823dcaebbf2d8f920cc4d936ac75a0f888b361cb4cf81528e86
C029 | sha | T5\cl1322_keyan10\b3\r2\AB.sha256 | f36d6200672dea6c369fcc493baed503be8736dc4339086b93d833029c8944d6
C030 | sha | T5\cl1322_keyan10\b3\anchors22.py | 803fab301b4e02f028c3b3ab79df5a954ce003ce6e63bcee8114a2cc25b9fde6
C031 | sha | T5\cl1322_keyan10\b3\open22.py | b54a2a4419d9be23d29b3cecc85f0a7d40b04437dcd68cf7f6b6a141871d3380
C032 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1322_terminal01 | e57ed9be102358169cb26442527e25d64992ee6f640544ff54577f345e430cee
C033 | sha | T5\cl1322_keyan10\work\abFinal22.txt | 52efdd2a3b207b2aa0734242a8ef0c4ef99202ab1917cce6942997e3ffd2e42d
C034 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\package\keeper22.py | 6c35256cd3729083fc57fa547b57c8876abeddef81d11ee2ebc1395a5302d3c2
C035 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\package\barrier22.py | 4b68e7b60cb289657f15d5bb582f8c555b5b9f584e07e6595852a8cecabb34ae
C036 | sha | T5\cl1322_keyan10\work\batch_r2.txt | 2603b6bb6916802c79dd2de30dd56a5d3a9c14f131a250e80a3798ced1f218a4
C037 | sha | T5\cl1322_keyan10\work\verify_batch_r2.py | b3043c5cd15801745aba903b360aef7f2877195ce93951222d5874bc4364fe2d
C038 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\package\MANIFEST.B1 | 1f27e9626f6ec97b43a90ad90ccb8b763c67ad8541c4cdf43fdecb2f36940c66
C039 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1322_dense\batch22_r2\REVIEW_INPUTS.json | ada6a88c13fd0668d9d31b2c8624afec7bff266c7f396370bb5c46fda035445e
C040 | sha | T5\cl1322_keyan10\work\rvnas22.txt | 3653e2f210f6adcba0ce17cc72121101108866deca737eee1b3e825f35dcb843
C041 | sha | T5\cl1322_keyan10\OWNER_BREAK07.txt | fcf16a25fe924ee1960b4fcee0bd0cf400ac5003379d36f53496f15351de9527
```
