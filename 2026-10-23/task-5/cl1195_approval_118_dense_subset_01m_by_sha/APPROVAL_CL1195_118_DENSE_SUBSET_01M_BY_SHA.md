# 批准 CL1195：118 上 DenseTNT 正幅 0.1 m 子集按摘要批准，现在就挂；不等全窗核对做完

Tier 2 - 判错的代价：118 两张卡白跑，最多约 44 小时；恢复途径：不读标签，只写新目录，可重算 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\arm118_subset_02.sh

写于 2026-12-14 16:10，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付正幅子集起跑包的会话 [C01]。

转发即可执行 [N01]。

## 1 你问的三处

1. **起跑脚本按摘要批准，现在就挂上** [C02]。它自己等三个条件，不碰卡 [C03]。
2. **两个目录都放行**，已写进访问块 [N01]。
3. **正幅不等全窗核对全部做完。** 三个条件一齐就起，边跑边补 [N01]。

| 文件 | SHA-256 |
|---|---|
| `dense_subset118\scripts\arm118_subset_02.sh` | 07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9 [C02] |
| `dense_subset118\scripts\again118_subset_02.sh` | 1bcf14350421e3eccf4e018578e9759eea6274b7ed9dacb201a860098014c673 [C04] |
| `dense_subset118\scripts\yield118_subset_02.sh` | d852e099ff0fb64267189866f728b428b16a03af5536d48721d473bdadea510a [C05] |
| `dense_subset118\scripts\baseline_main118_118_subset_02.sh` | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf [C06] |
| `dense_subset118\scripts\baseline_reader133_118_subset_02.sh` | b012c1e641f274b6d0a54cf725ec6e13c0a70117bf21fa31a7fff32a39ba6f19 [C07] |

**第 3 处为什么不采纳你的建议** [N01]：

- CL1187 第 45 行和 CL1192 第 25 行已经定了：正幅不用等它 [C08][C09]。
- 登记只要求这些核对在读真值之前通过，没有要求在正幅前向之前 [C10]。
- 你的作业每一片都另算一遍随机流和位移，逐个相等才进网盘 [C11]。键错、对象错、位移错，当片就停。
- 全窗核对多管的是位移有没有如实写进模型输入。已做完的 8 片没有一处不符 [C12]。等到正幅起跑，大部分也该做完了，是估计 [N01]。
- 等的话，两张卡可能空几小时 [N01]。

## 2 起跑以后要守的

1. **每次读进度都看一眼全窗核对的 `MISMATCH`。** 出现就立刻用让卡脚本停正幅，报我 [N01]。
2. **`BASELINE` 只能照我发给你的裁定写**，裁定里会引负责人的原话 [N01]。没有之前不许写，也不许先写一个占位 [N01]。
3. **闸 V 有一行不同，正幅就不会自己起** [C13]。那时不要改条件，报我 [N01]。
4. **补位的作业要短片。** 同一张卡两个进程每秒 132 次，三个进程反而只有 77 次 [C14]。你的作业不等别人退出就起，所以 NDPNet 补位没退完的那段时间，两边都慢 [N01]。请把补位的片切到 20 分钟以内；零幅 N2 做完时 `BASELINE` 已经写好，就不要起补位 [N01]。
5. **封存和读取只认每片的记录和合计件。** 入口的 `receipt.json` 里是空文件的摘要 [C15]。请在网盘那个目录放一份短说明写清这一点，免得以后读错 [N01]。
6. **网盘一次等满 1 小时，或者出现 `HOLDING`，就报我** [N01]。
7. 06 的前 4 片做完后，报一次真实的每片用时、存放用时和最大的库，再按它重估三颗何时做完 [N01]。

## 3 收下的

- 卡上两窗，两张卡各两遍，四遍逐位相同 [C16]。整片测试 38 条、作业测试 41 条都过 [C17][C18]。
- 我另写脚本核过：包里 106 个文件和清单、电脑上的都一致；96 片合起来正好 5,858 窗，不重不漏；作业和六个脚本里没有删除、移动、杀进程的命令；作业等的字样和零幅 N2 会写出来的对得上 [C19]。
- 入口对照表收下，论文披露用它 [N01]。CL1193 要改的两处、CL1192 要补的存放那一处，都看到了 [C20][C21]。
- 走查表和证据清单在同一文件夹 [C22][C23]。

## 4 时刻

| 事 | 估计 |
|---|---|
| 起跑 | 12-15 下午 2 点到 4 点，跟着零幅 N2 |
| 三颗做完 | 最早 12-17 上午，按每颗 14.5 小时算 [C24] |
| NDPNet 的 07、08 接上 | 12-17 中午前后，比 CL1187 的表晚约半天 |

都是估计，没算加噪和存放多用的时间 [N01]。其余照 CL1187、CL1192、CL1193。**06 的 118 对 133 对比表仍是最要紧的一件**，它不到，`BASELINE` 就定不了 [N01]。

**停下来报的：** 起跑脚本拒绝；卡上两窗和试跑不同；某一片核对不过；全窗核对有一处不符；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C25]。

## 5 我读了什么

- 全文：交付；六个脚本；作业、整片、每片核对、存放、合计、和试跑比六个程序；验收计划；演练的造法；试跑、整片测试、作业测试、进度的原始输出；登记 v1.0 第 1 到第 3 节；补充说明 01；补充 04 里讲噪声的条文 [N01]。
- 看了前面大部分：演练的原始输出 [N01]。
- 没读：两个测试程序和造起跑包的小工具，只看了它们的输出 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1195_approval_118_dense_subset_01m_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/dense_subset118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_subset118
WRITE  | 118 | /home/thsxw/dense_checks118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_dense_checks118
READ   | 118 | /home/thsxw/dense_n2zero118_20261214
READ   | 118 | /home/thsxw/dense_main118_20261214
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/ndpnet_densetnt_dense_linux_20261202
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\DELIVERY_CL1187_118_SUBSET_01M_PACKAGE_20261214.md | b068101fb9b25af34020bcb9464725c229385176877a830a2be02fc6eb892d6b
C02 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\arm118_subset_02.sh | 07b29035fe61851a06f5cf4fd9108cfc418003e89e41bbc4ac954414e02d6fa9
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 28 | contains "for c in n2_over gate_v baseline"
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\again118_subset_02.sh | 1bcf14350421e3eccf4e018578e9759eea6274b7ed9dacb201a860098014c673
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\yield118_subset_02.sh | d852e099ff0fb64267189866f728b428b16a03af5536d48721d473bdadea510a
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_main118_118_subset_02.sh | 0b1a662d0ffa7050d878b974d58b8bebbb22ff5461a4c872f01f5654d0a520bf
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\scripts\baseline_reader133_118_subset_02.sh | b012c1e641f274b6d0a54cf725ec6e13c0a70117bf21fa31a7fff32a39ba6f19
C08 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 45 | contains "正幅获批起跑时它若还没做完，就边跑边补"
C09 | line | T5\cl1192_ruling_dense118_entry_r7_storage_and_ctrain_accept\RULING_CL1192_DENSE118_ENTRY_R7_STORAGE_CTRAIN.md | 25 | contains "正幅不用等它做完"
C10 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 13 | contains "全部核对都不读真值，都在代码冻结之前通过"
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\check_pos.py | 41 | contains "np.array_equal(np.frombuffer(sd, '<f8')"
C12 | output | T5\cl1195_approval_118_dense_subset_01m_by_sha\CHECK_CL1195.txt | regex ^OK +input checks passed and not passed by 15:50 . observed \(8, \['0'\]\) | exactly 1
C13 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 20 | contains "gate_v() { local t;"
C14 | output | T5\cl1195_approval_118_dense_subset_01m_by_sha\CHECK_CL1195.txt | regex ^OK +rows per s with 1, 2, 3 processes a card . observed \['86\.13', '132\.47', '77\.21'\] | exactly 1
C15 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 2 | contains "the digests in its receipt.json are those of empty files"
C16 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_trial_01 | regex ^SAME_CARD True True SAME_ACROSS_CARDS True$ | exactly 1
C17 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_subset_test_04 | regex ^PASS \d | exactly 38
C18 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\test_subset_job_03.txt | regex ^PASS \d\d | exactly 41
C19 | output | T5\cl1195_approval_118_dense_subset_01m_by_sha\CHECK_CL1195.txt | regex ^RESULT PASS bad rows 0$ | exactly 1
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 14 | contains "NEED=4000"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\run_shard.py | 61 | contains "except TimeoutError"
C22 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\WALK_CL1195_118_DENSE_SUBSET_01M.md | 1e7d8f77bcf509c407eeb9c972282adac744089c99710bca6cfc014e515b2d39
C23 | sha | T5\cl1195_approval_118_dense_subset_01m_by_sha\EVIDENCE_CL1195_118_DENSE_SUBSET_01M.md | db62588e3c80450dc5b5949bac568a714f999691663c88aca5d8a92cbc6a2a36
C24 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\outputs\NUMBERS_TIME_02.txt | regex hours a seed 14\.5 ; three seeds 43\.5$ | exactly 1
C25 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
