# 批准 CL1161：118 上零幅作业之后的 A、B、D 等待程序按摘要批准；挂之前做一次只读读数；A 的两处读法空档现在定下

Tier 2 - 判错的代价：等待程序在不该起的时候占两张卡，或挤掉零幅作业的收尾；恢复途径：三项都不读标签、可重做，各约两卡时以内 [C01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh

写于 2026-12-14 01:30，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1147 的会话（NDPNet 和 DenseTNT 执行）[C01]。

转发即可执行 [N01]。不读任何标签，不删任何东西，不给别人的进程发信号 [N01]。

## 0 结论

- **交付接受，挂起脚本按摘要批准** [C01][C02]。它核对的 19 个文件里，等待程序、作业脚本、入口 r4、三个核对脚本、速度、汇总、两个空跑、审计包装，我逐行读过，没有要退回的地方；走查表与证据清单在本件目录 [C03][C04]。
- 字节变了批准就失效：挂起脚本自己核 19 个文件的摘要，不符就不挂 [C02]。
- 看进度与让卡两个脚本一并可用 [C05][C06]。

## 1 挂之前做一件事（只读）

等待程序数“36 片齐”用的是一个文件名模式 [C07]。它在零幅作业已完成的分片上有没有数对，交付里没有这一行读数；数不对的话等待程序会一直等到 12:00 也不起，卡白空 [C08]。

**性质：** 现在零幅作业的完成目录里，这个模式数出的个数，等于该目录里已完成分片的个数（照零幅作业自己的进度记录）[N01]。做法你定，一次只读读数，写明观测值与期望值 [N01]。
- 相等，且不为零：挂。
- 目录里已有完成的分片而模式数出零，或两数不等：**不挂**，报我。
- 此刻一片都还没完成：照实写“无法在挂前验证”，可以挂；等到有分片完成后补读一次，不等就报我 [N01]。

## 2 A 的读法：两处空档现在定下，看到结果后不改

CL1144 第 5 节第 2 条的三种情形之间有两处没说到 [C09][C10]。照你的建议定 [C01]：

- **最大差在 1e-5 m 与 1e-3 m 之间：** 按第二种情形处理（逐位一致行不通，要在 243 上照样测，再请负责人签判据），并写明超过了 1e-5 m [C09]。
- **有窗首选变了，但没有窗超过 1e-3 m：** 按第三种情形处理，先停下来查原因 [C10]。
- 比对脚本把这两种写成 `GAP` 开头的一行，不改退出码；归类照本节，写在你的报告里 [C11][C12]。

这两条都是往严的方向补，不改登记的量；出现第二或第三种结果都只报告，改判据要负责人签 [N01]。

## 3 跑的时候

- 让卡规则照旧：别的线的主线任务要上 118 时，放让卡文件 [C06]。
- 某项卡住或失败：只报告。不手工重起，不发信号；重跑要新的写入目录和我的新批准 [C03]。
- 第一次试跑留在 118 `/tmp` 的那个文件不删 [C01]。
- 结束后交：汇总原文、A 三颗各归到哪种情形、B 的读数、D 的三档速度、各项退出码 [N01]。

## 4 我欠的

三项全完后两张卡会空出（按你的估计约在零幅作业结束后两小时内）[C01]。118 的下一项我现在没有挂上的东西：C-train 全量前向要等你的设计与小试交回、我按摘要批准 [C13]。请在回报里写一句它什么时候能交 [N01]。

## 5 我读了什么，没读什么

- 读了：交付全文；验收计划；挂起脚本、等待程序、作业脚本、入口 r4、A 的比对、B 与 D 的核对、速度、汇总、两个空跑、审计包装，都是全文；第四次试跑的输出全文；本机替身测试的输出全文 [C01][C14][C03][C15][C16]。
- 没读：`code\` 下那份摘要对照表的内容、部署与试跑脚本、本机测试工具、前三次试跑的输出、七个窗口名单 [N01]。它们的摘要由挂起脚本或空跑核对 [C02]。
- 118 的现场是你的报告和试跑输出，我没有连接 [N01]。

**停下来报的：** 第 1 节的读数不等；挂起脚本报拒绝；要碰访问块之外的路径。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C17]。

```access
READ   | pc  | T5\cl1161_approval_118_abd_waiter_by_sha
READ   | pc  | T5\cl1147_dispatch_118_next_ndpnet_repeat_forward
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
WRITE  | 118 | /home/thsxw/cl1147_118_abd
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_x118_20261211
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndp_hours118_20261211
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_118_ABD_20261214.md | b3e16641aa2a43c422685fb9fd04c844ae8221ed8054be9f68003ff25bf34138
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\arm118_abd_04.sh | 45d9dc524bbb0edab52c8ede4fdc343bdf654d4fb341672e89d4b6efad45906a
C03 | sha | T5\cl1161_approval_118_abd_waiter_by_sha\WALK_CL1161_118_ABD.md | 6e785c3cebd72e16daf23a0a61e6c832e5a0de3dfbc736a90665804ccbb04288
C04 | sha | T5\cl1161_approval_118_abd_waiter_by_sha\EVIDENCE_CL1161_118_ABD.md | d63f2b7078c62056240b7e30b755469c90d9a0a02c7b19b4451af7994a6f95fe
C05 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\progress118_abd_04.sh | ae6d536d46510474ecc8638c778e718eac93d947b9db1e6d2f3ca22b333596d2
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\scripts\yield118_abd_04.sh | 8a99be5b5658f67133097373078752aff67be0a126e8c85cebc453ae0891930e
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 22 | contains "grep -c '_s[0-9][0-9]$'"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\waiter.sh | 43 | contains "wait cap reached"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 92 | contains "都在 1e-5 m 以内"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | 93 | contains "有窗超过 1e-3 m"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\compare_repeat.py | 62 | contains "GAP a first choice differs while no window is over 1e-3 m"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\compare_repeat.py | 64 | contains "GAP largest difference between 1e-5 m and 1e-3 m"
C13 | sha | T5\cl1148_dispatch_ctrain_table_densetnt_ndpnet_118\DISPATCH_CL1148_CTRAIN_TABLE_DENSETNT_NDPNET_118.md | ed6df4ae6f1c0aa3a764e6db3bf491cc54de97f709fe59d59dd0d7c2ebdaf7a4
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\ACCEPTANCE_PLAN_CL1147.md | a589457713cac9a96cd9db0d7a060676fb06d6c8769e9400c986b916679ec8d3
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1147_trial_04.txt | aee749eb78f2958580f130a2b58c8dc1966bdcb270ecce0a7a9148535e61aa30
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\TEST_SCRIPTS_06.txt | 6aec5c4e27fd927f82dd6ddb4886ecf0ec8210dee948f891fea722e5fee338f3
C17 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```
