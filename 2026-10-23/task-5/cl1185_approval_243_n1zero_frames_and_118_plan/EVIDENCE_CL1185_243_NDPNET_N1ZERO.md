# 证据清单 CL1185：243 上 NDPNet 零幅 N1 跑完之后还要用到的东西

Tier 2 - 判错的代价：跑完才发现缺一样登记要用的读数，要重跑，最多约五天卡时；恢复途径：零幅度、不读标签，可重做 [N01]。
Action: none

写于 2026-12-14 13:38，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

| 谁要用 | 证据 | 谁写、什么条件下 | 只在何时拿得到 | 谁来比 | 状态 |
|---|---|---|---|---|---|
| 登记的闸 R：前 30 帧最大差不超过 1e-3 m，首选相同 [C01] | 每行对正式账本 S0 的前 30 帧最大差、首选是否相同 | 核对程序 76，每片一份 [C02] | 片跑完后随时可重算 | 合计程序 21–22 [C03] | 由运行保留 |
| 补充 01 的“模态概率最大差照报” [C04] | 每行的分数最大差 | 同上 [C02] | 同上 | 合计程序 [C03] | 由运行保留 |
| 60 帧附加读数与当场报警 | 第 31 到 60 帧的坐标，每行的 60 帧最大差 | 入口 r5 在 `--keep-tail` 下写；调度带着这个选项 [C05] | 前向那一刻 | 核对程序 [C06] | 由运行保留 |
| 超过 1e-4 m 要查明原因 [C04] | 超线的行和窗 | 核对程序 64 [C06] | 随时可重算 | 执行方写报告 | 由运行保留 |
| 用的是哪份权重、入口、窗表 | 结果库里的说明表 | 入口 r5，核对程序的身份一项 [C07] | 运行时 | 核对程序 | 由运行保留 |
| 起跑时用的是哪份配置 | 配置的摘要 | 调度 78，写进作业日志 [C08] | 起跑时 | 我，验收时对 02 版摘要 | 由运行保留 |
| 一、二、三个进程各多快 | 每段的合计速度 | 调度 187 [C09] | 开工后约一个半小时 | 执行方报新的估时 | 由运行保留 |
| 当时卡上还有谁 | 每片起跑时的卡上进程与显存 | 调度 149 [C10] | 起跑那一刻 | 执行方回报 | 由运行保留 |
| 三颗的正式账本 S0 | 抽出的小文件 | 抽取程序，三颗都已做完 [C11] | 随时可重抽 | 挂起脚本核摘要 | 已保留；08 那份与正式比对的逐项核对还没有看到 [N01] |

没有“拿不到又要用”的行 [N01]。

```claims
C01 | line | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 211 | contains "闸 R 的比较范围相应为 6 个模态前 30 帧的 x、y"
C02 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 76 | contains "max_m_first30="
C03 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 22 | contains "max_m_first30="
C04 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md | 19 | contains "超过 1e-4 m 须在冻结前查明原因并写进报告"
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 147 | contains "--keep-tail"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 64 | contains "over_1e4_rows"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 39 | contains "identity_failed=identity(m, seed, weight)"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 78 | contains "'config', hashlib.sha256(cfgp.read_bytes()).hexdigest()"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 187 | contains "log('RATE'"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 149 | contains "log('SHARD_START'"
C11 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex EXIT 2026100[678] 0$ | exactly 3
N01 | nocode | 统筹的判断、范围与未读未核事项
```
