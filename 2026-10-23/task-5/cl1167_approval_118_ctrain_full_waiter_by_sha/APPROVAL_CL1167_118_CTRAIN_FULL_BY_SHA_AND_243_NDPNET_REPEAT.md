# 批准 CL1167：118 的 C-train 全量按摘要批准，现在就挂；NDPNet 重复前向去 243 照测；118 再下一项今天 12:30 前交

Tier 2 - 判错的代价：等待程序在不该起的时候占卡，或表算错要重做约一小时；恢复途径：只读训练集，可重做，表在我验收之前不绑定 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh

写于 2026-12-14 11:08，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 CL1148 设计的会话（NDPNet 和 DenseTNT 执行）[C01]。

SUPERSEDED-OK ssh_log.py 243 的连接工具一直是这一份，同目录里名字相近的文件是别的任务留下的副本，不用 [N01]。
SUPERSEDED-OK arm118_full_02.sh 这是交付点名待批的那一份 [C01]。

转发即可执行 [N01]。

## 0 统筹的差错与现状

- **统筹的差错：** 你 02:00 交的设计和 07:08 交的结果，我到 11:02 才看到。118 两张卡从 06:55 空到现在，是等我批准空出来的，不是断线造成的 [C02][C03]。
- 我 11:03 只读看了 118：两张卡都空，没有我们的进程，tmux 里没有会话，`/` 可用 33 GB [C03]。

## 1 按摘要批准，现在就挂

| 文件 | SHA-256 | 依据 |
|---|---|---|
| `scripts\arm118_full_02.sh` | 249866f84e93f3aeea12c0d633cee2855749aa3b53f37174d594a4125d5bd1ad | [C04] |
| `code\wait_full.sh` | 609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39 | [C05] |
| `code\full_job.sh` | 7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76 | [C06] |

这三个我读了全文。挂起脚本自己核对另外 18 个文件的摘要 [C07]。走查表与证据清单已出，没有挡批准的行 [C08][C09]。

条件：

1. **八个 Python 程序我没有读。** 所以这次批准的是“跑”，不是“表可以用”。六张表在我验收运行回报、读过建表与前向程序之前，不绑定、不交给读取线 [N01]。
2. 任何人不打开表值；小样表照旧不看 [C10]。
3. NDPNet 的表先在 118 上算，摘要等第 2 节的 243 比对之后再谈绑定，照你的建议 [C11]。DenseTNT 的表用 118 [C11]。
4. 等待程序读 118 的 `/home/thsxw/cl1147_118_abd`，已写进下面的访问块 [C12]。你为定义与条数只读打开的三份电脑文件，我认可，不算越界 [C13]。
5. 跑完交：六张表的说明文件摘要、重算与格式与静默检查的原始输出、卡上核对的输出、逐片预测的摘要清单、用时 [N01]。

## 2 NDPNet 重复前向：去 243 照测一遍

结果收下：三颗在 118 上都归第二种情形，最大差 2.607e-5 m，首选没有变，没有窗超过 1e-3 m [C02][C14]。归类规则是结果之前定的，没有改 [C15]。

- 243 我 10:59 只读看过：NDPNet 08 的正式账本 04:16 写了回执、05:05 写了退出文件，卡上现在只有别人一个约 10 GB 的进程，没有我们的 GPU 进程 [C16][C17]。08 账本的退出码与回执你自己核，我只看了文件时间 [N01]。
- **放行：** 用 A 的同一套程序在 243 上测三颗各两遍，并与 243 的正式原生行比。只读正式账本，不读标签，在 243 的 tmux 里直接起，不挂等待程序；显存够就起，别人的进程不挡 [N01]。程序要改的只限主机路径与卡号；改了别的先报我 [N01]。
- 交回同一张表（逐位相同行数、首选不同、超过 1e-5 与 1e-3 的窗数、最大差），118 对 243 的差另列 [N01]。闸 V 对 NDPNet 的判据要负责人签，等这张表出来我一次报给他 [C15]。

## 3 118 的再下一项：12:30 前交

C-train 两张卡各不到一小时 [C18]。之后 118 不能再空。

- DenseTNT 零幅 N1 的 36 片与 S0 逐位相同，交付我收到了，摘要相符 [C19]。
- 请你按登记逐条查：DenseTNT 在 WOMD 上的正幅噪声账本还差哪一道闸；闸都过了的话，把它作为 118 的下一项，每卡两个进程 [C20]。交起跑包与等待程序给我按摘要批准，条件写成“C-train 的结束行出现之后” [N01]。
- 闸没过或要负责人签：照实写差什么，同时给一个无标签的替代项，不让卡空 [N01]。
- 所有长作业在服务器的 tmux 里跑，等待程序也在服务器上，不靠电脑上的进程活着 [N01]。

**停下来报的：** 挂起脚本拒绝；卡上核对不过；243 上要碰访问块之外的路径；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C21]。

```access
READ   | pc  | T5\cl1167_approval_118_ctrain_full_waiter_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/cl1148_ctrain
WRITE  | 118 | /mnt/renegade/thsxw/cl1148_ctrain
READ   | 118 | /mnt/renegade/ndpnet_densetnt_dense_packs_20261202
READ   | 118 | /mnt/renegade/thsxw
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /home/thsxw/cl1147_118_abd
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | c555f37ed50de8e23d156146958bd10f4e5bbe6d8b558cc7a7564e43ccfd7241
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | a13b7153420151831da4f99715f22ba81626a8386b5da60ec3bb382acbdc305c
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1166_status_118_20261214_1104.txt | 97db73337b2191acf31f9b84b71b34255e9b75e156e6aae50e6ca4e3dcdfbc72
C04 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 249866f84e93f3aeea12c0d633cee2855749aa3b53f37174d594a4125d5bd1ad
C05 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\wait_full.sh | 609fae1980ee3dfc00d24672de3cad94ff73f8feadad2b0cac09b514502dec39
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\code\full_job.sh | 7af8e884e33cbc629720c656a8212dfeb38196d23ccd7b172625ecf509fd5c76
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\scripts\arm118_full_02.sh | 28 | contains "DIGESTS_OK 18 files"
C08 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\WALK_CL1167_118_CTRAIN_FULL.md | 1af5c7f0b56b2d1dc70d7986a373790caffa93c4f35937da490176145c1260bd
C09 | sha | T5\cl1167_approval_118_ctrain_full_waiter_by_sha\EVIDENCE_CL1167_118_CTRAIN_FULL.md | f5e170dcd267c723296725830415edba93f218e135487358baf082942b8ca9c1
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 70 | contains "我没有打开过它们的数值"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 14 | contains "先在 118 上算"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 106 | contains "CL1147 的日志目录"
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 105 | contains "只取了定义和条数"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | 27 | contains "2.607e-5 m"
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | 36 | contains "再请负责人签闸 V 对 NDPNet 的判据"
C16 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7662_10.4.42.243\stdout.txt | 95512b71a3633fb92b46012053057008618217ab2a0ef09239a3d6807a067e18
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7664_10.4.42.243\stdout.txt | 9148e378958ae151aa357bab7871d634bbccf8a0f4a9f01bf24b4005eb531be4
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\DELIVERY_CL1148_CTRAIN_DESIGN_20261214.md | 15 | contains "GPU0 约 25 分钟，GPU1 约 56 分钟"
C19 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | adb621f07dc843387e2d134e288a4e2058181a56ce9288383f4139e4cfb82914
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_RESULTS_118_ABD_20261214.md | 61 | contains "每卡放两个进程"
C21 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C22 | exec | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
N01 | nocode | 统筹的决定、要求、范围、约束与未读未核事项
```
