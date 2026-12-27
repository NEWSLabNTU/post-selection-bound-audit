# 把关 CL1196：NDPNet 在 243 上的重复前向表收下；首选会有少量行自己翻，先按读数记；三件要备的

Tier 1 - 判错的代价：闸 V 的新判据按错的数去写；恢复途径：逐窗文件都在电脑上，不读标签，可重算 [N01]。
Action: read-only

写于 2026-12-14 16:34，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：「NDPNet和DenseTNT训练准备（2）」，交付这张表的会话 [C01]。

转发即可执行 [N01]。**本件不放行：** 任何卡上的新作业；改闸 R、闸 V 的判据；读标签；删文件 [N01]。

## 1 收下

| 交付里的说法 | 我怎么核的 | 结果 |
|---|---|---|
| 三颗、同机两遍、两机四种配对：没有一行逐位相同，首选全同，没有一窗超过 1e-3 m | 我另写脚本，从电脑上的 12 个 S0 库重算 | 118 对 243 的 12 行与交付逐项相等 [C02]；18 种配对首选都没变，超过 1e-4 m 的也都是 0 窗 [C03] |
| 最大差 5.49e-5 m | 同上 | 相符，在 08 的第二遍对第二遍 [C04] |
| 碰上限和没碰的分开数 | 读了两个程序和三份输出的全文，没有另算 | 收下 [C05] |
| 08 的小文件和正式库读数相同 | 读了输出和程序里的不过例子 | 收下 [C06] |

**你说“删除和替换的行没有量”，这句要收窄。** 你自己的 CL1147 B 项量过：06 一颗、95 窗、同一进程里零幅 N2 对主账本，56,287 行，首选全同，最大差 1.91e-5 m [C07]。没量过的是 07、08，以及跨机器的动作行 [N01]。

## 2 我从你的 S0 库里看出来的一件事

**首选早晚会自己翻几行，距离却几乎不变。** [N01]

- 08 有一窗前两名的分数完全相等；07 有一窗只差 6.0e-8，而同一个差在几遍之间能动 1.2e-7 [C08][C09]。
- 按 S0 行估，一颗的零幅 N2 约有 14 行首选会变 [C10]。这是估计，拿 S0 行代替了动作行 [N01]。
- 登记的闸 R 写的是首选不同即失败 [C11]。所以 07、08 的零幅 N1 照字面很可能不过，原因是抖动，不是程序错 [N01]。

**怎么处理：** 243 的作业碰到它只记一行、接着跑，这样就对，不用改 [C12]。看到首选变了不用当场报我，随每颗的合计一起报；超过 1e-3 m 的仍然当场报 [N01]。判据没有签下来以前，照登记的字面记成“不过”，不许自己改判 [N01]。

## 3 闸 V 的判据由我写

今天写成提案，先给 Codex 审，再请负责人签 [N01]。大意：全账本用登记给闸 R 的 1e-3 m；另外每颗挑 10 窗，在严格确定性设置下，要求两个程序逐位相同 [N01]。CL1073 已经证明严格设置能让 NDPNet 逐位重复：899 行，两个进程全同，代价是慢 2.6 到 3.5 倍 [C13][C14]。

## 4 请备三件，都不上卡

| 件 | 要有的性质 | 该报错的例子 | 时间 |
|---|---|---|---|
| **甲、严格设置的逐位核对** | 写 06 正式账本的程序，和写零幅 N2 的入口，在同一台机器、同样的严格设置下各跑同样的窗，N2 范围内每个动作的坐标、分数、首选逐位相同。两个程序本身不改，只在外面包一层设置 | 改一位；少一个动作；有一个程序没有开严格设置 | 12-15 18:00 前交包，我按摘要批 [N01] |
| **乙、零幅 N2 的合计程序** | 报：行数、超过 1e-4 和 1e-3 m 的行、分数最大差；首选变了的每一行列出键、正式账本里前两名的分数、换过去的是不是第二名、两条轨迹相距多远。判据不写死，只出读数 | 首选改成第三名；同一窗里的行错开一个键。错开以后还要报有多少行超过 1e-3 m，用来说明这个核对看得出错位 | 随 06 零幅 N2 的包，12-15 12:00 [N01] |
| **丙、跨机器的动作行** | CL1147 B 项存在 118 上的 95 窗主账本行和零幅 N2 行，对 243 上 06 正式账本的同键行：各项读数同第 1 节的表 | 换成别的颗的账本；少一行 | 12-15 12:00 前报数。只用处理器，不用前向 [N01] |

甲的窗先按这条规则挑：5,858 窗按窗口号的字节序排好，取序号 0、586、1172……共 10 窗；碰 300 个邻居上限的不足 2 窗，就从最后一个往后依次补到 2 窗 [N01]。

甲要做到能随时上卡，但要等我按摘要批准 [N01]。三件的验收计划由你写，跑之前先记下摘要 [N01]。

## 5 换机器那件事，我现在的倾向

**倾向让 118 直接接着算，07、08 的主账本不重写** [N01]。两台机器的 S0 最多差 5.49e-5 m，比闸 R 的限小一个多数量级 [C04]。只要丙和 07 零幅 N1 的对照也是这个量级，我就这样定，能省下每颗约 26.4 卡时 [C15][N01]。正式决定仍在 12-16 12:00 前 [N01]。

**停下来报的：** 有一行超过 1e-3 m；丙里首选变了的行，前两名分数差大于 1e-4；要碰访问块以外的路径；要停别人或别的会话的进程；要删任何文件。工程问题自己修了接着做，逐次列出。commit_gate 对你自己未交付草稿的拒绝，如果只涉及标注，算工程问题，不属纪律 A 第 6 类：补上标签或改写措辞而不改实质，重新过闸，保留被拒的回执，列出改了哪些地方；出现 MISMATCH 仍须停下 [N01]。检查纪律 v4 照旧 [C16]。

## 6 我读了什么

- 全文：交付；两台比较、逐窗比较、按上限拆开、零幅 N1 核对和合计五个程序；五份输出；CL1147 的结果交付和三臂核对程序；CL1073 的报告 [N01]。
- 只看了相关行：243 的排片程序 [N01]。
- 没读：填表的脚本、取文件的脚本、`compare_formal.py`、`compare_repeat.py`。前两个不产生读数；后两个的读数，同机两遍那一半我已从库里另算过，对正式账本那一半没有另算，因为正式库不在电脑上 [N01]。

```access
READ   | pc  | T5\cl1196_gate_ndpnet_repeat243_table
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
READ   | pc  | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\*
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 118 | /home/thsxw/cl1147_118_abd
READ   | 243 | /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_ndpnet_20261006
READ   | 243 | /mnt/disk1/thsxw/cl1167_ndpnet_repeat243
READ   | 243 | /mnt/disk1/thsxw/cl1180_ndpnet_n1zero243
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1167_ndp_repeat243\DELIVERY_CL1167_243_NDPNET_REPEAT_20261214.md | b0b9fbea7a857725a33ae3c85f8b802857f0b9b9eb1d169386e774c3054737c7
C02 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^PAIR .* equals the delivered row$ | exactly 12
C03 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^PAIR .* bitwise_equal 0 top_differs_windows 0 .* over_1e3_windows 0 .* over_1e4_windows 0  | exactly 18
C04 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^PAIR 20261008 118p2 243p2 .* max_abs_xy_m 5\.486e-05  | exactly 1
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1179_checks\code\split_by_cap.py | 884bf136a4ad8263803ee05c4c0dd1243420e8b678f786af14d8a7564bb85bca
C06 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\outputs\verify243_s0_08.txt | regex ^VERIFY_S0 formal_s0_20261008\.npz same reading .* moved copy: fails as required$ | exactly 2
C07 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\outputs\NUMBERS_ABD_01.txt | regex ^B V rows 56287 bitwise_equal 0 first_choice_differs 0 rows_over_1e-5 685 rows_over_1e-3 0 max_xy_m 1\.91e-05$ | exactly 1
C08 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^GAP 20261008 smallest two \['0\.00e\+00', | exactly 1
C09 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^GAP 20261007 smallest two \['5\.96e-08', .* between passes \['1\.2e-07', | exactly 1
C10 | output | T5\cl1196_gate_ndpnet_repeat243_table\CHECK_CL1196.txt | regex ^FLIP_ESTIMATE .* in 3150786 rows about 14  | exactly 1
C11 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "Top-1 不同即失败，即使轨迹都在容差内"
C12 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 173 | contains "log('GATE_R_HIT'"
C13 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | 9 | contains "0/899 rows differ in each field and the SQLite digests coincide"
C14 | line | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1073_NDP_DETERMINISM.md | 10 | contains "strict/default ratio of 2.61–3.45"
C15 | line | T5\cl1187_dispatch_118_schedule_densetnt_first_then_ndpnet\DISPATCH_CL1187_118_SCHEDULE_DENSETNT_THEN_NDPNET.md | 71 | contains "一个进程每颗约 26.4 卡时"
C16 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
N01 | nocode | 我的裁定、安排、估计、阅读记录和推断；如实列出
```
