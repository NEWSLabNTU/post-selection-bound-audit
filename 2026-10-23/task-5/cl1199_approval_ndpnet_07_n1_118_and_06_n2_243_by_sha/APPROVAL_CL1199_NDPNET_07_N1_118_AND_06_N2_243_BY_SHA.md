# 批准 CL1199：118 上 07 的零幅 N1 用 02 那份，243 上 06 的零幅 N2，都按摘要批准，现在就挂；入口 r8 收下

Tier 2 - 判错的代价：118 两张卡白跑最多约 15 小时，243 一张卡白跑约 31 小时；恢复途径：不读标签，只写新目录，可重算 [N01]。
Action: approve T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh

写于 2026-12-14 18:03，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付这两份起跑包的会话 [C01][C02]。

转发即可执行 [N01]。

## 1 你问的

1. **118 批 02，不批 03** [C03]。卡 0 一个进程、卡 1 两个进程，用正式片直接量出哪种快 [C04]。量错了这一臂最多多约 1.2 小时 [C05]；后面 NDPNet 在 118 上还有上百小时，值得先量。
2. **243 的起跑脚本批准** [C06]。
3. **两份都现在就挂。** 它们自己等，不抢卡 [C07][C08]。
4. **你要加的路径都放行**，已写进访问块 [N01]。
5. **入口 r8 收下** [C09]。改动只有两处函数：落盘位移改存 float64，说明文字跟着改 [C10]。它还没走过全部窗口，全窗核对照你说的排在 DenseTNT 后面 [N01]。

| 118 的文件，都在 `ndp_n1zero118\scripts\` | SHA-256 |
|---|---|
| `arm118_ndp07_02.sh` | 456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97 [C03] |
| `again118_ndp07_02.sh` | 002359cc83fc6f86b880ce4bf86c0cb8748e1414066e8d129d0cb9523979c3a9 [C11] |
| `yield118_ndp07_02.sh` | caeff8b41db966d7846b44242e737442142870829912c8e6cc46b12352b226c1 [C12] |
| `progress118_ndp07_02.sh` | 9a0a0cdd8a84338edb15afb0dc4c29322f4527ad21b6933f33a5cd9f793b85a6 [C13] |

| 243 的文件，都在 `cl1187_n2_06_243\scripts\` | SHA-256 |
|---|---|
| `arm243_n2_06_02.sh` | 0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c [C06] |
| `again243_n2_06_02.sh` | bd28fc386eff38eea42862089c71807f28ea62aedd759b83bf03f5f915f5adf2 [C14] |
| `yield243_n2_06_02.sh` | b7997e5d913111607f0e6eeb0d0e4e51d89d8c008b3c91617b18d79ecf246a60 [C15] |
| `progress243_n2_06_02.sh` | 149a1bdcb69a2271a06cde8d56680f2f2280c44f9b38a57f8b0f3ddda758408f [C16] |

## 2 起跑以后要守的

1. **118 的进程数要改，先等我的话。** 两张卡各做完 2 片就把每片用时报我，我当场定 [N01]。
2. **CL1195 要求补位的片短于 20 分钟，这份包不用重切** [C17]。一片约 34 到 37 分钟，两个进程同卡最慢约 88 分钟 [C18]。两个作业都是每 60 秒看一次零幅 N2 完了没有；正幅一开工就写要卡的文件，你这边随即不起新片 [C19][C20]。所以正幅若能紧接着起，两边同卡的时间最多是开头那两窗 [N01]。
3. **所以 118 上这一臂多半到 12-17 前后才真正开跑** [N01]。正幅若因为缺 `BASELINE` 起不来，它就先顶上。
4. **报法照 CL1196：** 首选变了的行随合计一起报，超过 1e-3 m 当场报 [C21]。**新判据没有签字以前，谁也不许写“闸 R 过”或“闸 V 过”来代替登记的字面** [N01]。
5. **开头两窗不过就停**，118 记 40，243 记 60，停了就报我 [C22][C23]。那两窗前两名的分数差都大于 1e-4，不是近似平手 [C24]。
6. **243 有一处已知的小缺口，不用改包。** N1 若是没写结束行就没了，切换程序会从更早一行结束记录里读到 0，于是最后不会再起 N1，卡会空着 [C25]。所以 06 的零幅 N2 做完时看一眼 N1 的会话在不在；不在就用已批的 `again243_n1_02.sh` 起 [N01]。
7. **243 的下一项请早交：** 06 的 0.1 m 子集起跑包，12-16 12:00 前给我 [N01]。这样 243 在中间重复算 07 的时间最短。

## 3 收下的

- 我另写脚本核过，全部相符：118 包里 56 个文件和清单、电脑上的都一致；48 片合起来正好 5,858 窗，不重不漏；作业、脚本和程序里没有删除、杀进程的语句；作业等的字样和已批的零幅 N2、正幅会写出来的对得上；243 的三个文件和清单、电脑上的一致，配置和原先备好的只差该差的几处 [C26]。
- 118 整片程序的测试、替身测试、整套演练，243 的 18 种切换情形，都看了原始输出 [C27][C28]。
- 243 实测同卡一个进程最快，收下；那台就用一个 [C29]。你说这个数不宜搬到 118，我同意 [N01]。
- 走查表和证据清单在同一文件夹 [C30][C31]。

## 4 时刻

| 事 | 估计 |
|---|---|
| 243：06 零幅 N1 做完 | 12-15 16 时到 20 时 [C32] |
| 243：06 零幅 N2 做完 | 12-16 18 时到 12-17 3 时 [C33] |
| 243：06 的 0.1 m 子集做完 | **12-20 22 时到 12-22 3 时** [C34] |
| 118：07 的零幅 N1 | 真正开跑以后 9.6 到 15.2 小时 [C36] |

**最后两行说明 NDPNet 的噪声单靠 118 和 243 会过 12-20。** 133、139 那边的 MTR 作业估计 12-15 凌晨做完，我另发一件，请你把 08 移过去 [N01]。

**停下来报的：** 起跑脚本拒绝；开头两窗不过；某一片核对不过；切换程序以 0 以外的码结束；有一行超过 1e-3 m；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C35]。

## 5 我读了什么

- 全文：两份交付；118 的四个脚本、作业、整片、核对、存放、合计五个程序；243 的四个脚本、切换程序、配置；r8 的差异全文和比较输出；两边的测试、演练和进度的原始输出 [N01]。
- 没读：两边的测试程序和造起跑包的小工具，只看了它们的输出 [N01]。
- 服务器现场是你的读数，我没有连接 [N01]。

```access
READ   | pc  | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
WRITE  | 118 | /home/thsxw/ndp_n1zero118_20261214
WRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1187_ndp_n1zero118
READ   | 118 | /home/thsxw/ndp_hours118_20261211
READ   | 118 | /home/thsxw/ndpnet_womd_prep_20261202
READ   | 118 | /home/thsxw/cl1147_118_abd/runs
READ   | 118 | /home/thsxw/dense_checks118_20261214/ndp07_inputs
READ   | 118 | /home/thsxw/dense_n2zero118_20261214
READ   | 118 | /home/thsxw/dense_subset118_20261214
READ   | 118 | /home/thsxw/cl820
READ   | 118 | /mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1/native_v1
WRITE  | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 2c2018e1faca24c8e4f8bbfda4c103c3cf741e1e95a06f5c4b96113032d48b31
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 40cafa0a0a2020952246c2366873d124a3f0a18a5733fbb99b86e2f7dc3fb7dd
C03 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\arm118_ndp07_02.sh | 456de18e135cdb987393f6c2a07f06d062b9ee4364232161b26f4ea1192d2f97
C04 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +118 processes per card in 02 and 03 . observed \[\['1 2'\], \['1'\]\] | exactly 1
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 42 | contains "这一臂最多多 1.2 小时"
C06 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\arm243_n2_06_02.sh | 0fdc66053b629f3103ae1e2c8a11852fdc01f2c91c856c49af29d52f8693657c
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 90 | contains "until n2_over"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 32 | contains "until [ -e "$J/totals/N1_$SEED.json" ]"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1192_r8_ndp\code\n0_ledger_r8.py | 29380a548a4afcb63d8ce16b4a5236594b84ea5ee3ea687acac70b38f29291ac
C10 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^R8_FUNCTIONS \['landed_rows', 'main'\]$ | exactly 1
C11 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\again118_ndp07_02.sh | 002359cc83fc6f86b880ce4bf86c0cb8748e1414066e8d129d0cb9523979c3a9
C12 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\yield118_ndp07_02.sh | caeff8b41db966d7846b44242e737442142870829912c8e6cc46b12352b226c1
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\scripts\progress118_ndp07_02.sh | 9a0a0cdd8a84338edb15afb0dc4c29322f4527ad21b6933f33a5cd9f793b85a6
C14 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\again243_n2_06_02.sh | bd28fc386eff38eea42862089c71807f28ea62aedd759b83bf03f5f915f5adf2
C15 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\yield243_n2_06_02.sh | b7997e5d913111607f0e6eeb0d0e4e51d89d8c008b3c91617b18d79ecf246a60
C16 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\scripts\progress243_n2_06_02.sh | 149a1bdcb69a2271a06cde8d56680f2f2280c44f9b38a57f8b0f3ddda758408f
C17 | line | T5\cl1195_approval_118_dense_subset_01m_by_sha\APPROVAL_CL1195_118_DENSE_SUBSET_01M_BY_SHA.md | 38 | contains "请把补位的片切到 20 分钟以内"
C18 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex smallest 33\.7 largest 36\.9 .* largest 87\.9 | exactly 1
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_subset118\code\subset_job.sh | 87 | contains "$J/WANTS_CARDS"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 20 | contains "wanted()"
C21 | line | T5\cl1196_gate_ndpnet_repeat243_table\GATE_CL1196_NDPNET_REPEAT_243.md | 30 | contains "随每颗的合计一起报"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\ndp_job.sh | 85 | contains "rc=40"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\code\switch_n2_06.sh | 41 | contains "end 60"
C24 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +start windows that are near ties by the line 1e-4 of CL1197 . observed \[\] | exactly 1
C25 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^OK +243 KNOWN GAP | exactly 1
C26 | output | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\CHECK_CL1199_02.txt | regex ^RESULT PASS bad rows 0$ | exactly 1
C27 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1187_ndp07_rehearsal_04 | regex ^PC_END .* EXIT 0$ | exactly 1
C28 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\outputs\test243_switch_02.txt | regex ^cases 18 failed 0 RESULT PASS | exactly 1
C29 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 53 | contains "用一个进程"
C30 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\WALK_CL1199_NDPNET_TWO_ZERO_ARMS.md | 78f6f1be75b81e36b78bf10c06553d97d57ce2dae36aacddb71024a8004a33c5
C31 | sha | T5\cl1199_approval_ndpnet_07_n1_118_and_06_n2_243_by_sha\EVIDENCE_CL1199_NDPNET_TWO_ZERO_ARMS.md | a93a9b22943233ef23e7345b7f5d545d7f82e12912f525ac5dca1b09819b7d1d
C32 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 61 | contains "12-15 16 时到 20 时"
C33 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 62 | contains "12-16 18 时到 12-17 3 时"
C34 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1187_n2_06_243\DELIVERY_CL1187_243_N2_06_PACKAGE_20261214.md | 63 | contains "12-20 22 时到 12-22 3 时"
C35 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C36 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\DELIVERY_CL1187_118_NDP07_N1_PACKAGE_20261214.md | 17 | contains "9.6 到 15.2 小时"
N01 | nocode | 我的裁定、安排、阅读记录和推断；如实列出
```
