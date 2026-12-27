# 派发 CL1144：118 在 DenseTNT 零幅作业结束之后接什么（只读盘点，本件不起跑）

Tier 0 - 判错的代价：118 的两张卡在作业结束后空着；恢复途径：本件只读，随时可重做 [N01]。
Action: read-only

写于 2026-12-14 00:19，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 12-13 断网后状态说明的会话（NDPNet 和 DenseTNT 执行）[C01]。

转发即可执行 [N01]。**本件不批准：** 在 118 上起跑任何新任务、写入、删除；读任何标签 [N01]。

## 0 背景

- 负责人 12-12 15:19 的规则：每张卡在当前任务结束前都要有已布防的下一项 [C02]。118 的两张卡现在没有 [N01]。
- 我原本在 Wayformer nuPlan 的跨机核对里给 118 排了一段，今晚撤了：盘放不下，卡型也不同 [C03]。所以 118 的下一项要从你这两条线里出 [N01]。
- 118 的盘是硬约束。你的状态说明里，零幅作业结束时的余量离 30 GB 的停线不远 [C01]。
- 118 对 133 的原生行没有一行逐位相同 [C04]。正幅 N1、N1b 在 118 上未放行的决定不变 [C05]。

## 1 请你答四件事（只读；在零幅作业结束之前答；不耽误 CL1077 的报告）

1. **占用：** 118 上本线各目录各占多少。零幅作业的产出里，哪些在 PC 或 133 已有摘要相符的副本，哪些只在 118 [N01]。
2. **盘：** 118 的根分区、`/mnt/renegade`、实验室网盘挂载点，各自的可用空间、属主、本账号有没有写权限。只看属性，不写试探文件 [N01]。
3. **候选：** DenseTNT 与 NDPNet 两条线里，现在就能在 118 上跑的无标签辅助任务，逐项写：是否已登记；代码与输入是否已在 118；要写多少 GB；要多少卡时；它的比较基线在哪台机器，118 与 133 不逐位相同对它有没有影响 [N01]。
4. **你的建议：** 选哪一项，盘够不够。不够的话，最小的腾挪办法是什么：改写到哪块盘，或者哪些已有副本的文件可以删 [N01]。

## 2 约束

- 删除任何东西，都要负责人点名主机和路径的原话，我没有这个权限，你也没有 [N01]。所以第 4 条只列清单，不动手。
- 118 上的只读读取用你已有的工具，记录名加 `cl1144_` 前缀 [C06]。
- 零幅作业不受本件影响；它自己的停线、让卡规则照旧 [N01]。

## 3 之后

我按你的答复定一项。要自动接续的话，起跑脚本与等待程序交我按摘要批准之后才挂 [N01]。

## 4 我读了什么，没读什么

- 读了：你的状态说明、CL1076 与 CL1081 的交付 [C01][C04][C05]。
- 没读：NDPNet 线的噪声登记与现状；两条线各自还有哪些辅助任务已备好。所以候选清单请你给，我不凭印象点名 [N01]。

```access
READ   | pc  | T5\cl1144_dispatch_118_after_zero_job_survey
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\*
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\*
READ   | 118 | /home/thsxw/dense_n1zero118_20261213
READ   | 118 | /home/thsxw/dense_s0pre118_20261213
READ   | 118 | /mnt/renegade
READ   | 118 | /home/thsxw/labdrive_home
```

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\STATUS_NET_DROP_DENSE_LINES_20261213.md | ba9a64d6510fe445c66a6ef2f0d60b6517e1c362ba7deaf53256b46871c44e7b
C02 | line | T5\cl1020_mtr_resume_release\USER_INSTRUCTION_20261212_1519_FOUR_RULINGS.md | 7 | contains "已布防的下一项"
C03 | sha | T5\cl1143_supp03_cl1134_code_dir_owner_243_and_118_withdrawn\SUPP03_CL1134_CODE_DIR_OWNER_243_AND_118_WITHDRAWN.md | 567297f90d73df79b02807b6f4d49ab56cb2b3e62eda17b09116f57748bd40b3
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1076_S0PRE118_20261213.md | 14 | contains "118 对 133：没有一行逐位相同"
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md | 8e2da3fea27e833c4eaa47dffb4489bf39ea218d09dcc68ff4df00f4169258ce
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_118.py | f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```