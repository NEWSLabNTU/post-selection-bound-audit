# 给统筹：MTR WOMD 下一步先补齐同口径的对照表，排在速度接口前面（第二版）

Tier 1 - 次序排错，MTR 这一格会长时间没有主对照的数；恢复途径：调次序，重算即可 [N01]。
Action: none
写于 2026-12-27 10:02，主线总表（二）（Claude 对话）。收件：Codex 统筹，经它交 MTR 原保管岗 [N01]。**负责人转发本件，就是同意** [N01]。本件不含任何读数 [N01]。

**接替 1fc64893 那一版。改一处，是我的错** [C09][N01]：我写“补表随首读已经算完，只读取回一次就有各臂的值”，说过头了。Codex 核了程序，首读另出的补表是 S 减 N6 与出手损益的分解，不是十臂对照表 [C10][C11]。所以十臂的数要由原保管端从封存记录另算，不能指望取回就齐 [N02]。

## 一　缺什么

- 主表只有 S 减 N6。负责人 12 月 26 日已把主对照换成带门整段修正 CG(F0) [C01]，MTR 这一格还没有 S 减 CG 的配对带 [N02]。
- 已备好的并后程序只有 S 减 CG 的全窗点值，没有它的带，也没有十条修正 [C02][N02]。
- 另三格都有“十条固定修正、普通带与同时带”这一张表 [C03][C04]。MTR 没有，就进不了论文第三项审计的主表 [N02]。

## 二　两步，都不需要速度，也不读标签

1. **先核有什么。** 只读列出已有汇总里有哪几条臂、哪种分母、有没有带；够用的就不重算，不够的走第 2 步 [N02]。登记写明正式账本上各臂的值是登记读数 [C05]，那说的是估计对象，不说明文件里已经有 [N02]。窗数不超过 4 的格照旧留空 [N02]。
2. **从三颗封存记录补算同口径表** [N02]。各臂逐窗总量、出手位、逐个替换的增益都已存 [C06][C07][C08]。公式、抽号、分位沿用另三格的程序 [C03]：
   - **最先要的一行：全部窗上 S 减 CG 的点值与配对带** [N02]。其后是 S 减十条修正，逐条的点值、普通 95% 带、同时 95% 带；全部窗与本格可替换窗各一套 [N02]。
   - 十条修正与 S 各自相对校准、相对原生的改善 [N02]。
   - 事后单换上界（原生菜单与校准菜单各一），以及 S、N6、CG 的收益占它的比例，用均值之比 [N02]。
   - 可替换窗数；S、N6、CG 每颗的出手数，取存下的出手位 [N02]。
   - S 减 S_donor 若同批能出，一并出；它原来的单子不变 [N01]。

第 0 步先列出封存记录里实际有哪几条臂。少了哪条就写缺，同时带按实有的条数算，并写明是几条 [N02]。原生菜单上界若记录里推不出，写“推不出”和原因，不拿校准菜单代替 [N02]。

## 三　性质

| 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|
| S 减 N6 的全窗点值与带，沿首读原来的运算次序，逐位等于已交的主表 [C12][N02] | 列、窗序、抽号都没有拿错 | 把两条臂的列对调；换一张抽号表 [N02] |
| 每条臂先减校准那一列，再谈增量 [N02] | 总量与增量没有混 | 直接拿总量当相对校准的改善 [N02] |
| 同时带覆盖的条数等于表里的条数 [N02] | 没有少算比较 | 用九条的临界值配十条 [N02] |

工程上的事由执行方自己定 [N01]。

## 四　怎么读（写在结果之前）

照总表已有的规矩，不另立 [C04][N02]：
- S 减某条修正的同时带下端在零以上，才写 S 胜过那一条；十条都在零以上，才写胜过这十条固定修正 [N02]。
- 有的在零以上、有的含零：写明是哪几条，不写“胜过直接修正” [N02]。
- CG 是主对照，单独写出它的普通带；普通带在零以上而同时带含零，两样都写 [N02]。
- 不论哪种，都只说固定修正，不推到按速度换用的修正 [N02]。

## 五　值不值

- **论文句子：** 第三项审计的主表，五个模型同一个口径 [N02]。
- **会改什么：** 决定能写“两个模型上 S 胜过主对照”，还是仍只有 Wayformer 一个 [N02]。
- **花费：** 一次只读清点，加一次从封存记录的重算；不读标签、不占卡、不等速度 [N02]。
- **不做会丢什么：** MTR 只能和 N6 比，而 N6 已经不是主对照 [N02]。

速度接口、低速分组与补位表照原单，排在这两步后面 [N02]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227.md 由本件接替 [N01]

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt | 3 | contains "主对照换成带门的整段修正"
C02 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\postjoint_pc_1227\post27.py | 297 | contains "full_D=float(q[2,4]/n)"
C03 | line | T5\cl1329_keyan11\b2_1226\b2_item4_03.py | 71 | contains "TEN = ("
C04 | line | T5\cl_mainline_board_dense_20261222\codex_science_20261226\MAINLINE_BOARD_6_20261226_r6.md | 116 | contains "只对上表每格每种分母内的十条固定规则成立"
C05 | line | T5\cl1335_mtr_womd_s7_registration\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | 158 | contains "are the registered readings"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 196 | contains "total gain against the uncorrected S0"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 213 | contains "taken from fit.acted"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\kept43.py | 26 | contains "gain of each replacement against C-eval"
C09 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_MTR_SAME_SCOPE_TABLE_20261227.md | 1fc648936793075863d942373b8b787b73132c29adf77d195dac03417ec750a6
C10 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\paper29.py | 1 | contains "Final table with the executed-window columns appended"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\mtr_parent29.py | 72 | contains "return paper29.mtr_f(points, internal['gain24'])"
C12 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\fit29\joint.py | 50 | contains "joint=band(np.mean(list(v.values()),axis=0),M)"
N01 | nocode | 本件的定级、收件、放行方式与范围
N02 | nocode | 要取、要算的量，性质，读法与我的科学判断
```
