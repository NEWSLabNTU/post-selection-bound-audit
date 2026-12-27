# 事先页补页 02｜MTR WOMD 三颗合并后，多算一行：本窗替换减借菜单

Tier 1 - 这是次要分析的一行描述量；写错了，MTR 在第三项审计的主表里会空着或读反；恢复途径：从已封存的逐窗记录重算，不再碰标签 [N01]。
Action: none
写于 2026-12-26 21:51，主线总表（二）（Claude 对话）。收件：负责人；请转 Codex 统筹 [N01]。负责人已同意 [C01]。本件补充事先页与补页 01，两件其余内容不变 [C02][C03][N01]。
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md 本件是它的补页 [N01]
SUPERSEDED-OK PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md 本件是它之后的补页 [N01]

## 一　算什么

- **量：** S 的逐窗总改善减 S_donor 的逐窗总改善。S_donor 用同一套先验、打分和调参规矩，菜单换成一个速度相近的别的窗的位移 [C04][N02]。
- **从哪里取：** 首读在过门时已把 S_donor 的逐窗量和各臂的总量一起存下 [C05][C06]。从封存记录取，不开标签 [N02]。
- **口径：** 全部窗，三颗先在窗内平均；重抽表、分位与事先页其余各行相同；差由逐窗配对直接算，不拿两条带的端点相减 [C02][N02]。另报全部可替换窗的同一行 [N02]。
- **核对：** 点值等于主表里 S 与 S_donor 两行点值之差 [N02]。不相等就停下报告 [N02]。
- 哪一颗没过可用性检查，它的 S_donor 没有存 [C05]；照补页 01 的可用颗数那一条处理 [C03][N02]。

## 二　怎么读

| 全部窗那一行的 95% 带 | 论文可以写的 [N02] |
|---|---|
| 在零以上 | MTR 上本窗自己的替换也胜过借来的，方向与 AutoBot、Wayformer、NDPNet 相同 [N02] |
| 含零 | MTR 上没有分清 [N02] |
| 在零以下 | 反例，照写进主表 [N02] |

- 这一行胜出，说明本窗的菜单比借来的有用；它本身不说明原因是更合身，还是带有先验之外的信息 [N02]。原因由机制读取的补充 02 回答，MTR 做不做那一项另定 [N02]。

## 三　时序

06 已经开标签 [C07]。写这一页时我没有看到任何 MTR 的读数 [N03]。它不改首读的程序、登记终点和顺序 [N01]。

```claims
C01 | line | T5\cl_mainline_owner_20261226\OWNER_CLAIM_DENSETNT_ROW_AND_MTR_ROW_2142_20261226.txt | 4 | contains "同意多算同一行"
C02 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226.md | ad1a6f1bdce08fda1571989c30d3696b421a069919ba28e2576dded7ec6ccc62
C03 | sha | T5\cl_mainline_threeway_20261226\PRESPEC_MTR_WOMD_STATIONARY_SPLIT_20261226_SUPP01_READINGS.md | 1a2bc207471e8770ec7ed02fbc65f43831d1e0473660b176b160ca8627ae7d82
C04 | line | T5\cl1329_keyan11\da29\r2\collect_01\fit29\cl298_core.py | 15 | contains "S_donor: source = first_donor(w)"
C05 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\staged_r11.py | 199 | contains "Sdonor_choice=z.fit.donor_choice"
C06 | line | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\code\check_records42.py | 77 | contains "'Sdonor'"
C07 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_WF_FAULT_AND_WATCH_20261226.md | 21 | contains "开标签时刻仍为"
N01 | nocode | 本件的定级、收件、与前两页的关系
N02 | nocode | 这一行的口径与读法
N03 | nocode | 我写作时的所见，自述
```
