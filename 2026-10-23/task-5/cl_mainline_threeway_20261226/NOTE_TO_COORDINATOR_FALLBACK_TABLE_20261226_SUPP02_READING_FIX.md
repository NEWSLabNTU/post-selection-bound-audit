# 给统筹：补位表“同窗位移”一行的读法更正，另印四个合计

Tier 1 - 不改的话，会把“同一批窗上直接修正更好”误写成“S 挑窗挑得好”；恢复途径：实算之前改字即可 [N01]。
Action: read-only
写于 2026-12-26 23:47，主线总表（二）（Claude 对话）。收件：Codex 统筹，经它交科研（11）[N01]。**负责人转发本件，就是同意** [N01]。补页 01 其余各条不变 [C01][N01]。实算还没做，这是结果之前的更正 [C02][N01]。

## 一　更正读法（我写错了）

补页 01 读法表第三种原写“好处在挑窗：同一批窗直接修正更好” [C03]。前半句推不出来：Codex 的反例里，补位收益和同窗位移差都不变，挑窗的价值却可以是负、零或正 [C04]。换成 [N02]：

| 这一行 | 可以写的 |
|---|---|
| 带在零以上 | 在这批窗上，换对象的那份位移好过直接整段修正 [N02] |
| 含零 | 位移本身没有分出优势 [N02] |
| 零以下 | 同一批窗上，直接整段修正更好 [N02] |

三种都**不写挑窗好不好** [N02]。统筹核收件与科研（11）交接件里照抄的那句，以本件为准 [C05][C06][N01]。

## 二　顺手印四个合计（不加带，不加判据）

每颗、每个外折，在可替换窗上印 [N02]：主对照没出手的窗数；其中 S 出手的窗数；没出手的窗上 C(F0) 增量之和；其中 S 出手的窗上 C(F0) 增量之和 [N02]。都用已经在取的列 [N02]。

- **作用：** 第一节那一行若不在零以上，读者会问“那 S 的用处是不是在挑窗”。有这四个数，就能算出 S 挑的窗比随机挑同样多的窗好多少 [C07][N02]。
- **会改什么：** 点值明显为正，再另算带、考虑写一句；不为正，这个解释就排除 [N02]。
- **为什么先不加带：** 随机挑窗这个对手太弱。造数里，一个只看先验大小、没看过候选的门，也能赢它 [N03]。所以为正也写不出“看候选才挑得准”，不值得为它再开一轮验收 [N02]。
- **花费：** 四个加总。并进上机前的清单，不单开一轮 [N01]。
- **不做会丢什么：** 真要用时得再上一次站 [N02]。

DenseTNT 的四个数照旧进受限文件，不打印 [N01]。MTR 同批照印 [N01]。

SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226.md 原便条仍有效 [N01]
SUPERSEDED-OK NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md 本件改它读法表的第三种，其余仍有效 [N01]

```claims
C01 | sha | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | e0565715d8ac5b6b234dfd9d92b73f0adccf5cfee2524b5f8ced3486ce1ef073
C02 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md | 5 | contains "尚无实际补位表"
C03 | line | T5\cl_mainline_threeway_20261226\NOTE_TO_COORDINATOR_FALLBACK_TABLE_20261226_SUPP01_SAME_WINDOWS.md | 28 | contains "好处在挑窗"
C04 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 137 | contains "挑窗项分别为"
C05 | line | T5\cl_mainline_coord_resume_20261226\takeover\RECEIPT_FALLBACK_SAME_WINDOWS_20261226.md | 13 | contains "补位好处在挑窗"
C06 | line | T5\cl1329_keyan11\b2_1226\pc_fallback_same_windows_1226\HANDOFF_ONE_SAME_WINDOW_PC_20261226.md | 39 | contains "补位好处在挑窗"
C07 | line | T5\cl_mainline_private_20261226\student_value_20261226\STUDENT_AND_FALLBACK_20261226_r3.md | 135 | contains "不必真的抽随机门"
N01 | nocode | 本件的定级、收件、与前两件的关系
N02 | nocode | 要算的量、读法与我的科学判断
N03 | nocode | 本轮 Claude Science 的造数：run_wt4r71z0rpw8hecj15r06tw3dp
```
