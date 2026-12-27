# 证据清单 CL1175：118 上 DenseTNT 主账本重写之后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样比对用的记录，要重跑，最多约 21 卡时；恢复途径：零幅度、不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 12:12，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 两台机器在全部动作上的差 | 每行的 30 帧坐标、六个分数、首选序号 | 入口 494，每次前向一行 [C01] | 留在 118 的 `/`，不另存就只有一份 | 执行方另写的比对程序，对 133 的行 | 由运行保留；比对程序还没有 [N01] |
| 用的是哪份权重、入口、窗表 | 结果库里的说明表 | 入口 417–429 [C02] | 运行时 | 核对程序的身份一项 [C03] | 由运行保留 |
| 卡上的行与已收下的 `S0` 是不是同一批 | 每窗 `S0` 逐位比的结果 | 核对程序 46 [C04] | 运行时 | 核对程序 | 由运行保留 |
| 每片的行有没有变过 | 行摘要与文件摘要 | 核对程序 58 [C05] | 运行时 | 合计程序列出全部 36 片 [C06] | 由运行保留 |
| 同卡两个进程时的速度 | 每窗用时 | 入口 507 [C07] | 运行时 | 执行方回报 | 由运行保留 |
| 起跑时代码是不是批过的 | 作业起头对摘要清单的核对 | 作业 73 [C08] | 起跑时 | 我，验收时 | 由运行保留 |
| 第 31 到 60 帧的坐标 | 不存 | 入口 493 只留前 30 帧 [C09] | 前向那一刻 | 无，133 的闸只看前 30 帧 [C10] | 运行不保留；登记的闸用不到 [C10] |

没有“拿不到又要用”的行 [N01]。

```claims
C01 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | 494 | contains "INSERT INTO rows VALUES"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | 429 | contains "INSERT INTO metadata VALUES"
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 31 | contains "checkpoint_sha256=weight"
C04 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 46 | contains "s0_bitwise_equal"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\check_main.py | 58 | contains "rows_sha256=h.hexdigest()"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\total_main.py | 13 | contains "shards=[dict("
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | 507 | contains "timing.write"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\dense_main118\code\main_job.sh | 73 | contains "code differs from the approved digests"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1147_118_abd\code\n0_ledger_r4.py | 493 | contains "[:, :30, :]"
C10 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "最大绝对差 ≤ 1e-3 m 且 Top-1 相同"
N01 | nocode | 统筹的判断、范围与未读未核事项
```
