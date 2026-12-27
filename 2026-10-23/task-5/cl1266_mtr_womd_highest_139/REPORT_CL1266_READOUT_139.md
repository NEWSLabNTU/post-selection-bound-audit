# CL1266 | MTR WOMD 最高精度复核与三组比较 [N01]
Tier 1 - A wrong inference invalidates the proposed record. Preserve evidence and withhold unsupported conclusions.
Action: none

科研（9） · 2026-12-15 14:35 · T5\cl635_skills_release_active · v6 [N01]
Skill snapshots [C91][C92]

**按负责人第 I 节，进入“精度非主因”分支。** 关闭两处 TF32、矩阵乘设为 highest 后，两种摆放在 14 个窗口内仍有 25 个动作超过 1 mm，首选与 kept_ids 均未变。可确认仅提高精度不足以消除全部摆放差。下表还显示，同一摆放改变精度时会换首选，不能把精度影响忽略，也不能判定哪套更准。具体算子仍未定位。未触发三颗重算附录，不启用 CL1245，不改登记，不评分，不并入主结果 [C01][C03][C06][C09][C10][C20][C21][N01]。

**范围。** 139 主机钟 13:41:23 至 14:27:50，GPU0 一次，耗时 46 分 27 秒，退出 0。原 medium 的两种摆放逐一复现对应历史预测。固定四窗加随机 64 窗，随机种子 20261216，07 全体及 08 前 3,645 窗各不放回等概率抽 32 窗。08 的 5660、5304 超出同机范围，06 的 1162 不在两颗范围内，均未替换。合计 68 窗、38,550 动作，不以样本比率推断全量 [C01][C02][C03][C08][C09][C10][C11][C20][C21][N01]。

## 每动作取对齐的 64 路、前 30 帧、两轴中最大绝对单坐标差 [C03][C09][C12]

| 比较 | 最大差 mm | 超 0.1 mm | 超 1 mm | 首选变化 | kept_ids 变化 | 依据 |
|---|---:|---:|---:|---:|---:|---|
| 最高精度正式批与最高精度单行批 | 237.510681 | 470 | 25 | 0 | 0 | [C03][C06] |
| 最高精度正式批与原正式批 | 2529.369354 | 38,550 | 38,550 | 389 | 1,464 | [C03] |
| 最高精度单行批与原单行批 | 2524.114609 | 38,550 | 38,550 | 398 | 1,479 | [C03] |

第一行峰值在 07 随机窗 4067 的第 139 行，行号从 0 起，两侧首选均为 22。这个最大值覆盖所有候选，不能解读成首选位移。四个原目标动作各自均低于 0.1 mm，其所在窗的其他动作有 7 个超过 1 mm，随机窗有 18 个。只看原目标会漏掉残差 [C01][C03][C06][C07][C09][N01]。

## 首选发生变化时，两侧各自的第一与第二概率之差 [C05][C09][C12]

表中依次为最小值、中位数、最大值，按对比事件统计，跨比较不加总为独立动作。第一行比较没有变化，故无对应分布。逐项双侧差值见本机 winners.tsv 的 gap_left、gap_right，保留全精度，不事后划定近并列线 [C03][C05][C09][N01]。

| 摆放 | 最高精度 | 原精度 | 依据 |
|---|---|---|---|
| 正式批，389 次 | 0.000004262 / 0.004629940 / 0.022627234 | 0.000013620 / 0.004823476 / 0.022806019 | [C05] |
| 单行批，398 次 | 0.000006109 / 0.004718840 / 0.022470146 | 0.000003785 / 0.004858717 / 0.022339553 | [C05] |

同步前向每动作耗时按正式批、单行批顺序列出。highest 为 3.953048、30.753923 毫秒，medium 为 3.597717、30.448894 毫秒。含首次调用，排除动作构造、载入和对比。与整项作业墙钟分开 [C01][C04][C09][C10]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\REPORT_CL1266.md | 654cec595c2d47e0461a552cbf6883b8769d444062a467d86ee2db48acdce29e
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\CLAIMS_REPORT_CL1266.txt | bce40641c730db056e5a4211cb65902a992fac9d62a57f2bce0fc6f8e927f4f9
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summary.tsv | e63e3d0cafebd589f996f61fe9004c05f2152611f1892cfcbb57540a361b35da
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\times.tsv | 00747f0259ac9e955142ac114e59b2aef7ecca61f53047745bc41022c0080e85
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\winners.tsv | fd5560ece487480c9f569edbefff2a99fcdc5d608cc41e673cc4a742b6a765f6
C06 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\windows.tsv | 01708193e03728ccdadfbd6168d4df93cfb037cfb6a3afacb2f13291b8a2ebe2
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\targets.tsv | e1663c78ca3f20f08eb689460d97e8b5d56290d68e396faf4edc7ff1d22a8ced
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.py | 73f3215b67b7aaf531eec2222df87e889951814fa0b55d40cbf0bb7bbcb8bc5b
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\highest.py | 2bc3ea1128bdf3e4f130329cd0c740dacf11fa1ad1122ae6990805c3f5e3d546
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\view12_139.out | d582a21192f488618ea980e7e53106f5fd846bdabaa9f7273155ce2dccf35dca
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\draw.json | 789cf0eb9344f0938755453c750270a37a392828fdf96b3caebbde473f397b44
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\summarize.py | 3b7e51c83f9d9791a6cbdf2be1e1f3c608f0bf0b8613230db9507055156540a7
C13 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\stage.sh | 1d98fbf026e90f1e8800cecc2e4897e67812b2bab83782f9873a076aa92553b0
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\pins.py | 45fe34ac8d3d78c3913c6418e05c19c48582e9744989f75efe6c1df96eda5d9f
C15 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\view.sh | cdd1ffaee11d4bfdb537fbf3f756250f00094c22850032afc287051503e78c69
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\run.sh | 402988846c263fb2b06b38f56b3ec3e98c089432702d3a1bb0c4128a0161667d
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\files.sha256 | 6f0da3d88adb96efb4f572475c9b9a5cfae06783e1713cbce531fdeb68084f51
C18 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\PLAN_CL1266.md | 0ee79da0279862984f1b781bd66f25238308855cb4e39a1926845ecdf4aae336
C19 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1266_mtr139_highest\CLAIMS_PLAN_CL1266.txt | c77da188c5a514d1cc0cea44537766bbb8953d8768d8bf8c43e3fa04fe6d3fd8
C20 | sha | T5\cl1266_mtr_womd_highest_139\OWNER_CL1266.txt | 7c4f3522bfa1eba777b3232ee32f17154027180339f14bda6a9b7708afdca55c
C21 | sha | T5\cl1266_mtr_womd_highest_139\DISPATCH_CL1266_MTR139_HIGHEST.md | 7a5e9b0e95dc07cb917baf069c3cb36ee2199199e5d14d0db16ea6e097936151
C91 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-core.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C92 | sha | T5\cl1203_keyan9_scheduling_and_receipts\research-analysis.md | c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f
N01 | nocode | Coordination scope, limits, owner decision and prospective conditions
```
