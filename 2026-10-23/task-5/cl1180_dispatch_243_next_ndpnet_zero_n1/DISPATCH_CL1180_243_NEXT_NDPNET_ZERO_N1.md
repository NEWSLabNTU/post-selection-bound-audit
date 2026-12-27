# 派发 CL1180：243 的下一项是 NDPNet 零幅 N1，三颗全窗；现在备包，14:30 前交我，重复前向一结束就自动接上 [C01]

Tier 1 - 判错的代价：243 的卡多空几小时，或零幅行白算；恢复途径：只写新目录，零幅度，不读标签，可重算。长作业要等我按摘要批准 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh

写于 2026-12-14 12:51，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，即在 243 上跑重复前向的会话 [C01]。

转发即可执行 [N01]。118 照 CL1179 自己跑着 [C02]。

## 0 243 为什么空着，和统筹的差错

- 负责人问：安排在 243 的进程怎么没接上 [C03]。
- 重复前向没有断，也没有跑完 [N01]。06 两遍在 243 时间 12:37:42 跑完 [C04]。作业脚本接着在处理器上拿 06 比正式账本，比完才起 07 的前向 [C05]。到 12:46:03 这一步已经跑了 8 分 20 秒，卡上是空的 [C06][C07]。
- 同一时刻你的逐窗比对也在读那个账本，Wayformer 子集的起跑程序也在载入权重 [C08][C09]。我推断慢在它们同抢一块盘 [N01]。
- Wayformer 子集已经起来，12:44:16 时还没有上卡 [C09][C10]。
- **我的差错**：CL1167 放行时没有要求比对和前向错开，也没有同时排下一项 [N01]。

**正在跑的重复前向不要改** [N01]。它若以 93（等显存超过 120 次）停下，不用等我，同一个脚本按同一摘要再起一次；已完成的遍会保留 [C01][C11]。别的停因照旧报我 [N01]。

## 1 下一项：为什么是它

NDPNet 零幅 N1，06、07、08 依次，每颗 2,996,460 行 [C12]。

- 它是登记的闸 R：用正幅的生产路径，在零幅下把全部抽取前向一遍，和正式账本的 S0 比 [C13]。N1 与 N1b 的零幅输入相同，只做一遍 [C13]。
- 它只和 243 自己的正式账本比，不跨主机，也不等闸 V 的判据 [N01]。
- 按 118 的速度，每颗约 24 卡时 [C14]。243 上没有量过，可能更久 [N01]。
- 243 上那套旧的噪声程序（CL1070 放行、12-13 停下的）不重起 [C15]。这一件由你这边接着做，两边不要同时做 [N01]。

## 2 入口要先补一处

登记要求比 6 个模态的**全部 60 帧** [C13]。入口 r4 写行时只留前 30 帧 [C16]，正式账本里有 60 帧 [C17]。照 r4 直接跑，三颗算完仍然答不了闸 R [N01]。

请从 r4 另出一个新版本：产物要能算出 60 帧的最大差。存 60 帧，或者写行时当场记下差值，由你选 [N01]。除此之外，输入、模型调用、分数、首选序号都不变 [N01]。存 60 帧的话三颗约 55 GB，这是我按字段大小算的估计 [N01]。

DenseTNT 在 118 的零幅 N1 用的也是这个只存 30 帧的入口 [C18]。**那边不重跑**，我另行处理 [N01]。

## 3 现在就做

1. **备包**：拿 118 上 DenseTNT 零幅 N1 那一套改 [C18][C19]，换成 NDPNet、243 的路径和新入口。作业、核对、挂起、让卡、进度都要 [N01]。
2. **处理器上先把全部真输入走一遍**：三颗的分片清单、键数、权重摘要、正式账本的 S0 行 [N01]。正式账本的 S0 行每颗只抽一次，存成小文件，以后都用小文件比 [N01]。抽取等 06 的两个比对读完再起，别再添一个抢盘的 [N01]。
3. **卡上试两窗**，用新入口 [N01]。空闲显存不少于 8,000 MiB 才放，这是重复前向用的同一条线 [C20]。Wayformer 子集的进程在就不放 [N01]。
4. **进程数由作业自己选**：开头三段分别用 1、2、3 个进程，后面用合计最快的一档 [N01]。这三段是正式行，不浪费 [N01]。

14:30 前交包。来不及就先交已经好的部分 [N01]。我收到就审。

## 4 自动接上的条件（写进挂起脚本）

| 条件 | 不满足时 |
|---|---|
| 重复前向以退出码 0 结束 [N01] | 不起，报我 |
| 三颗两遍互比，06、08 比正式账本，都没有窗超过 1e-3 m，首选都没有变 [N01] | 不起，报我：那说明闸 R 本身受影响 |
| Wayformer 子集的起跑程序已退出 [N01] | 等，不退出 |
| 空闲显存够：每个进程按 8,000 MiB 算；`/mnt/disk1` 不少于 100 GB [C20] | 等，不退出 |
| 没有让卡文件 [N01] | 不起 |

07 比正式账本的那份不用等 [N01]。别人的进程不挡，只看显存 [N01]。

## 5 验收的性质

脚本、期望值、该过和该不过的例子由你写进验收计划，先记摘要再跑 [N01]。

| 性质 | 防什么 | 该不过的例子 |
|---|---|---|
| 新入口除了多留的帧，与 r4 同输入同输出 | 补入口时改坏别处 | 前 30 帧改一个字节 |
| 每颗每窗的 N1 键齐，不多不少 | 漏片 | 少一行 |
| 权重、入口、动作表、幅度 0 都对 | 拿错种子 | 换成另一颗的权重 |
| 每行记下对 243 正式账本 S0 的 60 帧最大差、分数最大差、首选是否相同，门限 1e-3 m 不动 [C13] | 闸 R 判错 | 第 45 帧移 2e-3 m |
| 核对不占前向的时间：下一段前向不等上一段的核对 | 今天这种空档 | 核对故意放慢，下一段仍要按时起 |
| 有让卡文件时做完手上的段就停；再起时做完的段跳过 | 主线任务要卡 | 有让卡文件时起跑 |
| 不读标签，不写目录以外，不删文件 | 越界 | 审计里出现目录外的写 |

- NDPNet 在 243 同一张卡上也不逐位重复：06 两遍 5,858 行没有一行逐位相同，最大差 2.3e-5 m，首选都没变 [C21]。所以 118 那套里“与 S0 逐位相同”的核对不能照搬，改成读数，不作停线 [N01]。
- 有窗超过 1e-3 m 或首选变了：照记，当时就报我，作业继续算 [N01]。超过 1e-4 m 的要查明原因，写进报告 [C13]。
- 产物先算候选件，我验收以后才绑定 [N01]。

## 6 再往后

1. **交包时附一张估时表**：243 上零幅 N1、零幅 N2、0.1 m 读数子集，各要多少小时，几月几日完；再算 118 分担一半时的数 [N01]。按 118 的速度，读数子集每颗约 98 卡时，三颗约 295 卡时 [C22]。一张卡赶不上 12-20，这张表我要拿给负责人定 [N01]。
2. 零幅 N2 的起跑脚本一并备好，只备不挂 [N01]。闸 V 的判据要等你今天的表，再由负责人签 [N01]。
3. Wayformer nuPlan 的留出前向以后可能要上 243，它优先，到时用让卡文件在段间让 [N01]。
4. **从现在起，243 和 118 上每个作业估计结束前两小时，下一项的包要已经在我手里** [N01]。

**停下来报的：** 第 4 节前两条不满足；试两窗时有窗超过 1e-3 m；新入口与 r4 对不上；要碰访问块以外的路径；要停别人的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C23]。

```access
READ   | pc  | T5\cl1180_dispatch_243_next_ndpnet_zero_n1
READ   | pc  | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl635_skills_release_active
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
WRITE  | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203_s08_20261211
READ   | 243 | /home/thsxw/ndpnet_densetnt_evalprep_20261203_s07_20261210
```

```claims
C01 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 8ca0d834843d95a7169d55e03e3dfeda98f4409d947ab748f7ccc26c97cfbc1b
C02 | sha | T5\cl1179_approval_118_ctrain_ndp_resume_04_by_sha\APPROVAL_CL1179_118_CTRAIN_NDP_RESUME_04_BY_SHA.md | fe23321163ff5a6f047b495e3c6ba7c1eb778650651e7f9830252037cc97f2e9
C03 | line | T5\cl1180_dispatch_243_next_ndpnet_zero_n1\USER_INSTRUCTION_20261214_1243_243_IDLE.md | 7 | contains "我们安排在243的进程怎么没接上"
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7802_10.4.42.243\stdout.txt | 14 | contains "2026-12-14T12:37:42+08:00 RUN_END a_20261006_p2_t1 rc=0"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 48 | contains "compare_formal.py"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7802_10.4.42.243\stdout.txt | 11 | contains "08:20"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7802_10.4.42.243\stdout.txt | 1 | contains "0, 26 MiB, 0 %"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7802_10.4.42.243\stdout.txt | 12 | contains "after/per_window.py"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7801_10.4.42.243\stdout.txt | 4 | contains "cpu load 20261006"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7801_10.4.42.243\stdout.txt | 5 | contains "comparison60 directory False"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 1 | contains "may be started again: finished passes are kept"
C12 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\FACTS_CL1077_01.txt | regex ^WINDOWS 5858 with N1 draws 3247 without \(nobody outside\) 2611 draws 2996460$ | exactly 1
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\cl1060_clone_transport_probe\push39_2026-11-18\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "6 个模态全部 60 帧"
C14 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\outputs\NUMBERS_CL1144_01.txt | 77 | contains "E NDPNet zero N1, per seed card_h 24.0"
C15 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1068_start_on_free_memory\cl1070_execution\REPORT_CL1070_NOISE_START_AND_STOP_r2.md | c84aed9e0ebe430f2f43b567be5ddeb190d9859d964cbe8574cd046ef5a0a588
C16 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\n0_ledger_r4.py | 493 | contains "[:, :30, :]"
C17 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\compare_formal.py | 3 | contains "Formal rows hold 60 steps"
C18 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\code\n1zero_job_02.sh | 644801e6ef97bd3a61e6157cff41f719ff9fa66e4b5f9dfead1aa6246712440f
C19 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_n1zero118\code\check_n1zero.py | fb3fd819611187fc0ecf43cd77216016a7e8e7fcc58ba55ebbaba6a7b65d7c3f
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\code\job243.sh | 3 | contains "it needs 8,000 MiB free on the card and 100 GB on /mnt/disk1"
C21 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7795_10.4.42.243\stdout.txt | 9 | contains "PER_WINDOW ndpnet 20261006 rows 5858 bitwise_equal 0 first_choice_differs 0 over_1e-5 111 over_1e-3 0 max_m 2.288829136887216e-05"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\outputs\NUMBERS_CL1144_01.txt | 80 | contains "per seed card_h 98.4 three 295.3"
C23 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 统筹的决定、要求、估计、推断与未核事项
```
