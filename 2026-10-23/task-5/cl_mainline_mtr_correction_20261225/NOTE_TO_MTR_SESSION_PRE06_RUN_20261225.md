# 给 MTR WOMD（241）：更正件定稿；起 06 之前在真账本上走一趟正控，顺带把两份补充记录写成

Tier 1 - 若这里判错，多跑或少跑一趟造数真值的全程，可重跑；不读标签，不改钉住的程序 [N01]。
Action: none
写于 2026-12-25 21:47，主线总表（二）（Claude 对话）。收件：MTR WOMD（241），即交付 `T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md` 的会话 [C01]。先调用 research-core。排期归统筹 [N01]。

## 一　更正件

定稿是 `T5\cl_mainline_mtr_correction_20261225\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md`，摘要由负责人随本件给你 [N02]。请照你交付第七节的次序办：核清单摘要和候选文件名，把更正件摘要填进候选，出新候选，报新候选的文件名和摘要 [C01][N02]。

## 二　起 06 之前的一趟（不读标签，不改程序）

为什么：两件事。MTR 还没有在自己的账本上做过正控；新加的 `kept43.py` 还没有在真账本上走过 [N02]。一趟都能答 [N02]。

做法：用钉住的这一版程序（清单 43617e0a…），从正式入口的造数模式走，真账本配两份造数真值，各走一颗（06）[C02][N02]：
- **植入的一份**：真值里植入决策时可认的信号。植入哪一项由你定，至少要有一项是“一次前向修正认得出的”，一项是“换对象才认得出的” [N02]。
- **不植入的一份**：同样的噪声，没有信号 [N02]。

要保持的性质 [N02]：
1. 植入了哪一项，那一项（W4 或 W2）的带在零以上；不植入的那一份，两项的带都含零。
2. 两份里 `F_gain`、`F_pick` 都写成；`F_gain` 在 S 选中的位置与逐窗 W1 相差不超过 1e-7 毫米。

该失败的例子：不植入的那一份就是 [N02]。

报什么：两份造数真值的造法；两份各自的 W4、W2 点值和带（造数，不是标签读数）；两份补充记录的验收行；用时 [N02]。

停下报我、不起 06 的情形：植入的认不出；不植入的认出来了；两份补充记录有一份没写成 [N02]。不明白的地方先问，不要猜 [N02]。

这一趟可以和签字、免标签那一遍并行；与同一块盘上别的任务怎么错开，由统筹定 [N01]。

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md | 1323d5387058e07b299b503bd25a0b72aecb8cfd7c0c1f1cb0b93cde8da3bdf7
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\cl1330_mt\first_read_two_kept\PROGRAMS_MTR_WOMD_20261225_r3.json | 43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533
N01 | nocode | 本件的定级、收件与排期归属
N02 | nocode | 主线总表（二）的请求、性质、该失败的例子与停下的情形
```
