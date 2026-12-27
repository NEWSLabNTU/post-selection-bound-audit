# 派发 CL1201：NDPNet 08 的噪声改放 133 和 139；先测数值，测过就接着跑

Tier 2 - 判错的代价：133 一张卡白跑一到两天；恢复途径：不读标签，只写新目录，可重算 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py

写于 2026-12-14 18:06，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付两份 NDPNet 起跑包的会话 [C01]。

转发即可执行：只读查看、处理器上的测试、数值测试 [N01]。**零幅和正幅的正式作业仍要我按摘要批准** [N01]。

## 1 为什么

这一段支撑论文里“三个模型、三颗种子上加噪结果一致”那句 [N01]。

你的估时是：243 单独做完 06 的 0.1 m 子集要到 12-20 22 时至 12-22 3 时 [C02]。07、08 若都压在 118，也要到 12-21 以后 [C03]。负责人要求主要实验 12-20 前结束 [N01]。

MTR 在 133、139 上的队列估计 12-15 凌晨 3 点到 4 点多做完 [C04]，后面没有任务。133 上已有同一份输入 `native_v1` [C05]，DenseTNT 08 的主账本也是在那台写的 [C06]。

**所以改成：243 做 06，118 做 07，133 做 08，139 帮 133** [N01]。CL1187 第 1 节表里第 4 行按这条改 [C03]。

## 2 今晚：只读查看，23:30 前报

对 133 和 139 各报一份 [N01]：

| 项 | 为什么要 |
|---|---|
| 显卡型号、显存总量和此刻空闲、别人的进程 | 11:03 读到 133 是 RTX 5090，32,607 MiB，别人占了约 18 GB [C07] |
| 能不能直接用 DenseTNT 在 133 上的环境跑 NDPNet；139 有没有现成环境 | 决定要搬什么 |
| 输入 `native_v1` 在不在、摘要对不对；08 的权重要从哪里搬 | 139 可能都没有 [N01] |
| 各盘可用字节、空闲内存、网盘挂没挂上 | 12-13 晚 133 系统盘只剩 19.8 GB，`/mnt/p5plus` 剩 61.2 GB [C08] |
| MTR 队列结束时在日志里写哪一行 | 你的作业靠它接上 [N01] |

- **133 的工具沿用 `n0_133.py`** [C17]。它在电脑上运行，往 133 放文件时只认 `n0_` 开头的文件夹 [C18]，访问块里的 133 写目录就是照它起的名。
- **139：** 只读查看可以做，先试从电脑直接连。连不上就写明，不要用 MTR 那条线的密钥绕过去 [N01]。
- **MTR 队列做完以前，这两台的卡一律不碰。** 它每一步开始前要看到 12,288 MiB 空闲才走 [C09]；别人已占约 18 GB，你再占一块，它就会停在那里等 [N01]。

## 3 数值测试：写好就挂上，不用再等我批

负责人的规矩：一步要分给另一台机器，先测数值 [N01]。没有标签、几分钟的量，可重做，所以直接放行 [N01]。

**做什么：** 08 的 S0，5,858 窗全部，同一台做两遍；再加开头那两窗的零幅 N1、N2 和 S0 [N01]。入口用 r5 [C10]。等 MTR 队列正常结束自己起 [N01]。

| 要有的性质 | 该报错的例子 |
|---|---|
| 两遍都对 243 的 08 正式账本：60 帧坐标最大差不超过 1e-3 m [N01] | 换成 07 的账本；把一个点挪 2e-3 m |
| 首选不同的窗，前两名的分数差都不大于 1e-4。这是 CL1196 给近似平手用的线 [C11] | 把首选改成第三名 |
| 同机两遍的差和 118、243 那张表放在一起看，只报数 | 少一窗；重复一窗 |
| 窗口、身份、权重、输入摘要全对 | 换种子；换权重 |

两条线都过，就算这台机器可以用；有一条不过就停下报我，不许放宽 [N01]。139 若环境不齐，先只做 133 [N01]。

## 4 起跑包：08 的零幅 N1、零幅 N2，12-15 09:00 前交

- 沿用 118 那一套：内存里核对，写网盘，读回逐行比，才算一片做完 [C12]。只改主机、路径、卡号、种子和权重 [N01]。
- 两条臂接着做，N1 在前。每片写明是哪台算的 [N01]。
- **等三样齐就自己起**：MTR 队列正常结束；第 3 节在这台过了；你收到我的摘要批准 [N01]。
- 进程数先用 1 个。MTR 没了以后显存够，可以在正式片上试 2 个，快了再报我改 [N01]。
- 系统盘只剩约 20 GB，所以 118 那条“`/` 留 30 GB”照搬会一直等。临时文件和日志放 `/mnt/p5plus`，写前门用那块盘的余量，数由你按实测的一片大小写出来 [N01]。
- 别人随时可能多占显存。显存不够只等，不杀别人的进程 [N01]。
- 08 的 0.1 m 子集包：12-16 12:00 前，和 06 的一起交。入口用 r8 [C13]。

## 5 两台一起做同一颗时怎么分

原来的规矩是“同一颗的零幅和正幅在同一台机器上做” [C14]。两台分一颗时收紧成：**同一片的零幅和正幅，必须在同一台机器上做** [N01]。片和机器的对应先写死成一张表，起跑后不改 [N01]。

139 比 133 慢：MTR 的读数是每秒 255 对 639 [C15]。所以表按实测速度分片，别对半分 [N01]。139 来不及就不用它，不要为它拖 133 [N01]。

同样的办法能让 118 在 12-17 以后帮 243 做 06 的片。这件事我和主账本那件一起，12-16 12:00 前定 [N01]。

## 6 交什么，先后

| 时刻 | 交 |
|---|---|
| 今晚 23:30 前 | 第 2 节两台的查看；数值测试有没有挂上 |
| 12-15 09:00 前 | 数值测试的表；零幅起跑包 |
| 12-15 18:00 前 | 重估：06、07、08 各在哪天做完 |

**急的次序：** DenseTNT 06 的 118 对 133 对比表在最前，它今晚要给负责人看 [N01]；然后挂 CL1199 的两份；再做本件 [N01]。赶不上就提前说，别等到点 [N01]。

**停下来报的：** 数值测试有一条不过；读不出 MTR 队列有没有正常结束；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件；要从别的主机搬超过 5 GB [N01]。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C16]。

## 7 我读了什么

- 全文：你的两份 NDPNet 交付；118 的作业和整片程序；`n0_133.py` [N01]。
- 只看了相关行：133 今天 11:03 和昨晚 22:05 的读数；MTR 的估时和等待条件；CL1118、CL1153、CL1187 的相关几行 [N01]。
- 没读：139 的任何磁盘和显存读数，电脑上我没有找到，所以放进第 2 节 [N01]。
- 服务器现场我没有连接 [N01]。

```access
READ   | pc  | T5\cl1201_dispatch_ndpnet_08_noise_on_133_139
READ   | pc  | T5\cl1200_ruling_mtr_womd_241_gpu0_no_s08_rows
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 133 | /var/tmp/thsxw_dense08_root_20261211
READ   | 133 | /var/tmp/thsxw_mtr_womd_share_pkg_20261212
READ   | 133 | /home/thsxw/labdrive_home/mtr_formal/womd_241_20261205/s06_noise_zero_20261214/pkg
WRITE  | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/n0_ndp08_133
WRITE  | 133 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1201_ndp08
READ   | 139 | /mnt/wd/thsxw
WRITE  | 139 | /mnt/wd/thsxw/n0_ndp08_139
WRITE  | 139 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1201_ndp08
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 63 | contains "12-20 22 时到 12-22 3 时"
C03 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 24 | contains "12-21 到 12-24"
C04 | output | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | regex no move .* 133 and 139 through 12-15 04:14 | exactly 3
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | 53 | contains "5,860 个文件"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\DELIVERY_CL1118_A_DENSETNT_INPUTS_20261213.md | 26 | contains "/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008/"
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1166_status_133_20261214_1104.txt | regex ^0, NVIDIA GeForce RTX 5090, 18345 MiB, 32607 MiB | exactly 1
C08 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1118_space133_01.txt | regex 912123158528 61207379968 +94% /mnt/p5plus$ | exactly 2
C09 | line | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\wait_241_s08_r2.py | 30 | contains "12,288 is the line of the MTR queues"
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C11 | line | T5\cl1196_gate_ndpnet_repeat243_table\GATE_CL1196_NDPNET_REPEAT_243.md | 52 | contains "前两名分数差大于 1e-4"
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 8aaf073c857a0acedb5569e14529bdce30b3bd45376566fa763833f31005ebea
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\code\n0_ledger_r8.py | 29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac
C14 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 77 | contains "同一颗的零幅和正幅应在同一台机器上"
C15 | output | T5\cl829_mtr_formal_training_entry\exec\cl1191_run\records\ESTIMATE_GPU0_01.txt | regex ^EST speeds: 133 mean 639, .* 139 mean 255 | exactly 1
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C17 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C18 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 34 | contains "remote_dir.startswith(W + 'n0_')"
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
