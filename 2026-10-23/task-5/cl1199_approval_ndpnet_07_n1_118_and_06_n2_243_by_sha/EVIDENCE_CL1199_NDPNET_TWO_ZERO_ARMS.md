# 证据清单 CL1199：两条零幅臂跑完以后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样登记要的记录，要重跑一天多；恢复途径：不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 18:00，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 闸 R（07 零幅 N1）[C01] | 每行对正式账本 S0 的前 30 帧最大差、首选同不同 | 118 的每片核对，逐行存 [C02] | 每片做完 | 合计程序 [C03] | 由运行保留 |
| 闸 V（06 零幅 N2）[N01] | 每行对正式账本同键行的最大差、首选同不同 | 243 的每片核对，逐行存 [C04] | 每片做完 | 合计程序 [C05]；判据等签字 [N01] | 由运行保留 |
| 首选翻转那几行 [C06] | 键、正式账本里前两名的分数、换成了第几名 | 每行带键和“首选同不同” [C04]；分数在结果库里 | 结果库在就拿得到 | CL1196 要的乙 [C06] | 由运行保留，事后算 |
| 第 31 到 60 帧 | 尾段 | 两处入口都带 `--keep-tail` [C07][C08] | 前向那一刻 | 附加读数 | 由运行保留 |
| 把机器的影响单独分出来 | 07 的行对 118 自己那遍 S0 | 118 的每片核对 [C09] | 每片做完 | 合计程序 | 由运行保留 |
| 论文披露 | 入口、权重、窗口表的摘要 | 每片的记录 [C10] | 运行时 | 核对程序的身份一项 | 由运行保留 |
| 同卡几个进程最快 | 每片用时、每张卡的进程数 | 作业日志、每片记录 [C10] | 运行时 | 执行方 | 由运行保留 |

**一处口径：** 入口自己的 `receipt.json` 里是空文件的摘要，真摘要在每片的记录里 [C11]。封存和读取只用每片的记录和合计件 [N01]。243 那边直接写盘，没有这个问题 [N01]。

没有“拿不到又要用”的行 [N01]。

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 5 | contains "the registered criterion reads frames 1-30: 1e-3 m and the same first choice"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 61 | contains "np.savez_compressed(f, **arrays)"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\total_ndp.py | 36 | contains "top_differs_rows=int((~same).sum())"
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 21 | contains "top_differs_rows=int("
C06 | line | T5\cl1196_gate_ndpnet_repeat243_table\GATE_CL1196_NDPNET_REPEAT_243.md | 41 | contains "正式账本里前两名的分数"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 24 | contains "'--keep-tail'"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 147 | contains "'--keep-tail'"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\check_ndp.py | 6 | contains "so that the effect of the host can be told apart"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 62 | contains "seconds=dict(forward="
C11 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\ndp_n1zero118\code\run_ndp.py | 2 | contains "the digest in its receipt.json is that of an empty file"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
