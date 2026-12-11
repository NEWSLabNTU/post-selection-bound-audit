# CL681 两件事：AutoBot 账本里原始输入与变体的批内位置；241 的 WOMD 窗口计数交付把关

级别 1 - 写错的代价是设计页第 8 节把数值噪声这条竞争解释的范围写错，或按不对的计数选槽数；恢复途径是设计页冻结前的跨模型族复审。
Action: none
写于 2026-11-28 08:18，审查方（写设计页草稿的审查会话；skills 发布 `T5\cl635_skills_release_active`）。收件：负责人与主审查会话。本文件取代同目录下文件名带 CL680 的草稿（被 commit_gate 拒收，没有交给任何人；目录原编号与执行会话的目录撞号，已改为 cl681）。输入：AutoBot 账本工具代码、噪声对照登记补充 01、WOMD 窗口计数报告及其原始输出。写入目标：本文件。下游：设计页第 8 节。可能的花费：无。

## 甲 AutoBot 账本的装批方式（已核实，读代码原行；未运行）

读的是 nuPlan 开发集账本工具 [B01][B02]。

1. 每个窗口的动作按固定次序排成一列：第一个是原始输入，然后是各槽的删除，然后是替换（槽为主序、候选为次序）[B03][B04][B05]。
2. 这一列按批大小从头切块，逐块前向；批不跨窗口 [B06][B07]。种子 2 的开发集账本用批大小 128 [B08]。
3. 由此：原始输入总在该窗口第一批的首行，同批的其余行是它自己的变体。排在第 128 个之后的变体在后面的批里，与原始输入不同批；最后一批通常不满，批形也不同。
4. 所以“变体减原始输入”这个读数里，两者的批内位置总是不同，动作多的窗口里两者还不同批、批形不同。换批内位置与换批次构成带来的数值差进入每一个收益读数。它的大小由登记的容差门管着（阶段二修订的两种容差，设计页 r6 的 M45、M46 已引）。
5. 噪声对照对零幅一支的规定 [B09]：冻结版原写零幅的每次抽取用与正式账本原始输入相同的批形与行位前向、须逐位一致；补充 01 说明这做不了，改成几项核对，其中零幅预测一项用正幅的生产分批，与正式账本原始输入比，容差是轨迹最大差不超过 1e-3 m 且 Top-1 相同，超过 1e-4 m 须查明 [B10]；N2 零幅按正式账本的分批重做，逐动作逐位一致 [B11]。

**没有核的：** 种子 1、3 的正式账本与 WOMD 账本是否同一工具、同一批大小，我没有查它们的账本头；噪声对照生产代码的装批我没有读，上面第 5 条来自登记文字。

**对 MTR 的含义（推断）：** MTR 若沿用同一种“每窗一列、固定切块”的装批，同样的位置差与批形差会进入读数；偏离草稿 S4(b) 的全量换批检查量的正是这个。零幅一支要与原账本逐位比，两者须用同一种装批。这些写进设计页第 8 节。

## 乙 241 的 WOMD 窗口计数交付：接受

交付早在 11-27 21:35 就在了 [B12]，是我漏看，11-27 晚与今晨两次把它报成“还没回来”。

| # | 项 | 我核对的源 | 结果 |
|---|---|---|---|
| 1 | 报告摘要与交付清单 | 设备上重算；清单校验 | 49 行全部通过 |
| 2 | 保留窗口 5,858 个上的三行计数 | 我用自己的脚本从 241 回执的本机副本逐行重算 | 与报告逐项相同：槽数 14 时 4,972 个窗口有槽外对象，31 时 3,247 个，63 时 1,084 个 [B13][B14][B15] |
| 3 | 9 个排除窗口 | 同一份副本 | 9 行，与报告相同 |
| 4 | 执行方的验收计划与七个用例 | 报告自述 | 未逐个打开用例输出 |

对槽数的含义：WOMD 正式窗口上槽数 31 时约 55% 的窗口有槽外对象，与此前用探针得到的约 54.5% 相近；负责人已裁的 31 槽不需要改。

## 丙 读了什么、没读什么

读了全文：账本工具的分批函数与动作枚举函数；噪声对照登记补充 01 第 1 节；计数报告第 1 至 7 节。没读：账本工具的其余函数；噪声对照的生产代码与冻结版登记全文；计数报告的前提文件节之后；执行方的检查脚本。

```claims
B01 | sha | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5
B02 | sha | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289
B03 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 31 | contains "acts = [(A_S0, -1, -1)]"
B04 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 32 | contains "acts += [(A_DEL, o, -1) for o in range(1, nv)]"
B05 | line | T5\cl131_post_seed2_tools\tools\cl131\semantics.py | 36 | contains "acts += [(A_REP, o, i) for o in range(1, nv) for i in range(len(cand_ids))]"
B06 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 88 | contains "for start in range(0, n, batch_size):"
B07 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 8 | contains "Batches never mix windows and are cut at fixed offsets"
B08 | line | T5\cl131_post_seed2_tools\REPORT_CL131_B.md | 97 | contains "batch 128"
B09 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 11 | contains "用与正式账本 S0 相同的批形、行位与存储精度前向"
B10 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向"
B11 | line | T5\cl286_noise_controls_execution\amendment02_authority\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 20 | contains "零幅时按正式账本的分批重做完整账本"
B12 | sha | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 3124ddd3295212262eb0440154497057aac69c328d443f22c63ae45d934fc5b2
B13 | line | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 15 | contains "4,972（84.88%）"
B14 | line | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 16 | contains "3,247（55.43%）"
B15 | line | T5\cl250_womd_eval_ledger_forward\cl667_window_counts\REPORT_CL667_WOMD_WINDOW_COUNTS_20261127.md | 17 | contains "1,084（18.50%）"
```
