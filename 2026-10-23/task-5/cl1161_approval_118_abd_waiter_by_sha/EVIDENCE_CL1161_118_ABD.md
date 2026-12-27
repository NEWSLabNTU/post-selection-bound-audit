# 证据清单 CL1161：118 上 A、B、D 跑完之后还要用到、过后拿不回来的东西 [C01]

Tier 2 - 判错的代价：跑完了却缺一样读数要用的记录，要重跑约两卡时；恢复途径：三项都不读标签、可重做，本表自己不批准任何运行 [N01]。
Action: none

写于 2026-12-14 01:29，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 编号 | 谁要它 | 证据是什么 | 哪里写出来 | 过了什么时候就没有 | 状态 |
|---|---|---|---|---|---|
| E-1 | A 的读法：两遍是不是逐位相同、差多大 [C02] | 每颗一份：逐位相同行数、坐标与分数最大差、首选变了的窗数、超过 1e-5 m 与 1e-3 m 的窗数、归到哪一种情形 | 比对脚本写 `checks/a_<颗>.json` [C03] | 两遍的输出都留在写入目录，可重算 | 由运行留下 |
| E-2 | 两遍确实是两个各自新起的进程、先后跑的 [C04] | 每遍的日志与逐窗时间；比对脚本核第二遍开始晚于第一遍结束 | 入口写 `timing.jsonl`；比对脚本的身份项 [C05][C03] | 运行当时 | 由运行留下 |
| E-3 | 每遍用的是哪颗权重、哪份入口 | 每个输出文件自带的权重摘要与入口摘要 | 入口写进每个 SQLite 的 `metadata` 表 [C05] | 运行当时 | 由运行留下 |
| E-4 | D 的速度读数 | 1、2、3 个进程同时在跑时每秒前向数；卡的利用率与显存采样 | 速度脚本写 `checks/d.json`；作业脚本每 10 秒采样 [C06][C07] | 采样只在运行期间 | 由运行留下 |
| E-5 | 起跑时卡与盘的状态 | 每遍开始那一行：卡名、驱动、已用显存、利用率、可用空间、负载 | 作业脚本的 `RUN_START` 行 [C08] | 起跑那一刻 | 由运行留下 |
| E-6 | 不读标签、不写出界 [C04] | 开头 2 个窗实际打开的文件清单；只读目录里起跑后改动过的文件数 | 审计包装写 `checks/*_opened.json`；汇总脚本 [C09][C10] | 清单只在那一次运行里 | 由运行留下。看不见编译库内部打开的文件 [C09] |
| E-7 | 结束后我定 118 下一项 [C04] | 每项一行结果与退出码；汇总 | 作业脚本写 `results/`；汇总写 `SUMMARY.txt` [C07][C10] | 无 | 由运行留下 |

**拿不到的：** 各进程的显存峰值只有每 10 秒一次的采样，D 之外的两项没有采样 [C07]。这不是读法要用的量 [N01]。

**A 与 243 主账本的比较不在这一批里**，要另放行一次 243 的只读取行；A 的两遍输出留在 118 的写入目录，到时可用 [C04]。

```claims
C01 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\DELIVERY_CL1147_118_ABD_20261214.md | b3e16641aa2a43c422685fb9fd04c844ae8221ed8054be9f68003ff25bf34138
C02 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1144_118_next\DELIVERY_CL1144_118_NEXT_20261214.md | b06256348c6bd7204103e49c82d406edec58d694ee90df430a92ba18ba89e635
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\compare_repeat.py | 13adcdef775c748138f2319d6925a5848891b7bd8b749934b4ec06a87b5fd864
C04 | sha | T5\cl1147_dispatch_118_next_ndpnet_repeat_forward\DISPATCH_CL1147_118_NEXT_A_B_D.md | 03055663681a2079945a115bc9d9d0744fee99e978cd77b06729fc5e537f6aa2
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\speed_d.py | 1054346bcaabf4e3b93d93358a26f10daa8661d513da249751ca9b9fe7fac522
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 63d71f329db4ae66221fe048e2ff4c747c036d533ccb178310744e0d0cc0f1bb
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\job.sh | 45 | contains "RUN_START $tag card"
C09 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\run_audited.py | 883ff241e19f2c32423ed2c84f35ab8ce16e5a03183afd61f0018587a50fc8b4
C10 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\summary.py | cfe259241a7887b6b3c17415b8008ac4b6a4c4e27e1686aa189040c6b1a66f83
N01 | nocode | 统筹的判定、范围说明与未核事项；代码行为的依据在同行或上文的 C 标签里
```
