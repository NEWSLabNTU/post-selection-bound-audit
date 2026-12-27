# 报告里 07 K7 查因的写法（负责人 2026-12-22 转来的两条）

一、判语和对照放在一起引用，用这段：

> 原因查明：单精度舍入，经地图折线选取放大（五条判据全过）。对照：实现差异没有排除；原因只是舍入时，也有可能出现这种读数。只换注意力函数、仍用单精度时，11 个超线窗里有 8 个再次超过 0.1 mm；71 个受检窗里有 4 个的折线选择变了。

措辞更正（随这段一起写）：r3 打印的 CONTROL 行里 “also expected” 说重了，以上面的“也有可能出现”为准。原始输出 `k7cause07_wait_r3_01.txt` 不改。

“4 个窗”的分母是 71 个受检窗，不是 11 个超线窗：`run_cause07.py` 第 303 行对每个受检窗都计数，第 301 行才限定超线窗。

二、r3 绑定存档，不绑 `remote\` 和 `tools\`：

```
D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\draft4\launch_k7cause07_r3.sh
1064e2af5667bdf5aa12f802fdfd5b66e269e9c211b9073f091fbff1f319874c
D:\Codex\2026-10-23\task-5\cl829_mtr_formal_training_entry\exec\k7_s07_cause_release_20261222\records\draft4\run_cause07.py
33566b481dc89d0f46f2d9a415cc4e8a54eb57ea2cfbb6f2b053036628a8ad74
```

08 若用 `make_cause.py` 造查因脚本，打印出来的仍是 r3 的原句，报告同样按第一条写。
