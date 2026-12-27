# 便条｜给统筹：MTR WOMD 静止／行驶次要分析已获负责人同意；已读两格的配套加项

Tier 1 - 若这里写错，执行方会按错的分组或错的列去算一项次要分析；恢复途径：都从封存记录算，可以重算 [N01]。
Action: none
写于 2026-12-26 15:00，主线总表（二）（Claude 对话）。收件：Codex「主线总表（二）」（统筹与科学）[N01]。本件不批读取，不改任何放行件、登记页或首读程序；不含 DenseTNT 的数 [N01]。

## 一　已定的

负责人同意：静止／行驶分组定为 MTR WOMD 的次要分析，并请 Codex 在 06 开标签前给意见 [C01]。写定的内容以事先写定页为准 [C02]。

## 二　请 Codex 做的两件

1. **06 开标签之前，对事先写定页给意见。** 要改就在开标签前改，改了另出一版并记时间 [C02][N02]。我自己最拿不准的两处，请重点看：
   - 分组用“最低三层”为主、0.05 米每秒为稳健性，还是反过来 [C02][N02]。
   - 读法表里有没有两行会落到同一句论文句子上 [C02][N02]。
2. **三颗合并以后，指定一个执行会话算这一项。** 不赶在首读之前，不占首读的值守 [N02]。

## 三　MTR 那份小脚本要守的性质

检查由执行方自己写，连同验收计划一并交 [N02]。我列性质、它护的东西、该失败的例子 [N02]：

| 性质 | 护的是什么 | 该失败的例子 |
|---|---|---|
| 分组只用速度栏和各外折的切点，不用任何由标签算出的量 | “不看标签分组”这句话 | 用某条臂的增益或误差参与分组 [N02] |
| 各臂逐窗增量取自封存记录；逐窗的 S 减 N6 对回封存的逐窗 W2，容差沿首读 | 没有读错列、没有错位 | 把两条臂的列对调 [C03][N02] |
| 两组窗数相加等于全部窗数；两组贡献相加等于全窗的差 | 分母没有用错 | 把组内均值当贡献相加 [N02] |
| “静止不出手”的对照臂：行驶组逐窗等于带门整段修正，静止组逐窗为零 | 对照臂就是事先写定的那一条 | 在静止组留下修正的增量 [C02][N02] |
| 三颗取均值、窗等权、用登记的那张重抽表 | 与另两格可比 | 把颗与窗直接拼成一池 [C02][N02] |
| 先在起 06 之前那一趟的造数记录上跑通以上各条，再用于真记录 | 一次算对 | 没有在造数记录上跑过 [C05][N02] |

出处：各臂逐窗增益与出手位在封存记录里的列名见验收程序 [C03][C04]；造数记录见起 06 之前那一趟的交付 [C05]。工程上的事由执行方自己定 [N02]。

## 四　已读两格的配套加项（建议，由统筹排）

| 加项 | 对论文的作用 | 花费 | 我的排序 |
|---|---|---|---|
| AutoBot、NDPNet：静止组、行驶组各自的 S 减带门整段修正，和两组之差，配对带；按最低三层做一遍，按 0.05 米每秒做一遍；并报固定值分组的窗数 | 行驶组的带含零，正文才能写“优势落在静止窗”；也是 MTR 那一行读法的前提 | 乙部脚本加一段，不读标签 | 第三批第一 [C06] |
| 同两格：全窗上 S 减“静止不出手的带门修正”、S 减“静止不出手的不带门修正”，配对带 | 决定这条由机制推出的对照臂要不要并排报 | 同上 | 第三批第一 [C06] |
| 锁定首步后的七代表对照 | 审计一：事后上界有多少来自一步最大位移 | 一段脚本，不读标签 | 第三批第二 [C07] |
| 按菜单大小三档的各项；AutoBot 两套窗各自的带 | 旁证；我推测多半是静止分组的影子，没有验证 | 各一段脚本 | 最后，时间不够就不做 [C07] |

上表替换我先前便条里五项加项的先后，内容不变 [C07][N02]。

## 五　读法上的一处更正

设计补充 01 要报的三类最短距离窗：δ 均值照报，只读占比、交集大小和损失幅度，不把负号当结论。依据是 Codex 的复核 [C08][C09]。

SUPERSEDED-OK DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md 第五版与补充 01 合读 [N01]

```claims
C01 | sha | T5\cl_mainline_owner_20261226\OWNER_AGREE_PRESPEC_MTR_STATIONARY_1458_20261226.txt | eef134c9a58f035621ac4b138d670698d5036ac9acab4178a6f41af927d707f5
C02 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C03 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 81 | contains "F_statistics=['baseline'] + [a + '"
C04 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 82 | contains "F_acted=[a + '"
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_pre06\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md | 104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec
C06 | sha | T5\cl_mainline_threeway_20261226\JUDGEMENT_CODEX_RULING_ACL_ROUTE_SPEED_20261226.md | 30a3f3e1527f4b30f1d39a9911660ac062d18593d1c537671b73c09ffdb47414
C07 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md | 201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb
C08 | sha | T5\cl_mainline_private_20261226\review_supp02\r2\REVIEW_GATE_QMIN_20261226.md | 0acae6a40b1c787f88588901364e2c6b18a14d7fb546277c16694c68c4bfd40f
C09 | sha | T5\cl_mainline_second_use_20261226\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md | a2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6
N01 | nocode | 本件的定级、收件与范围
N02 | nocode | 我列的性质、建议与排序；检查由执行方写
```
