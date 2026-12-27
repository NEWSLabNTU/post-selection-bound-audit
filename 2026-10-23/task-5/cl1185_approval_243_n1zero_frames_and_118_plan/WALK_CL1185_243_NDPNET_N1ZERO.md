# 走查表 CL1185：243 上 NDPNet 零幅 N1，三颗全窗，用 02 版挂起脚本

Tier 2 - 判错的代价：243 一张卡按错的条件白跑，最多约五天卡时；恢复途径：只写新目录、零幅度、不读标签，做完的片保留，错了重跑 [N01]。
Action: none

写于 2026-12-14 13:38，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

我读了全文的：挂起脚本 02、配置 02、调度程序、单片核对、每颗合计、卡上两窗的脚本 [C01][C02][C03][C04][C05][C06]。入口 r5 我读了与 r4 的差异全文，没有重读模型类的内部 [C07][N01]。02 版只由交付的 01 版做逐处替换生成，差异全文存着 [C08]。

| 步 | 在哪、哪一行 | 读什么 | 留给下一步 | 会失败的情形 | 后果 | 走过没有 |
|---|---|---|---|---|---|---|
| 1 | 挂起脚本 5–7 | 程序清单与全部程序的摘要、配置 02 的摘要、会话名、旧日志 | 无 | 任一不符，或挂过一次 [C10][C11][C12] | 拒绝，什么都没起 | 01 版在 243 用替身走过 [C13]；配置 02 那一行没有走过，由条件 2 补 [N01] |
| 2 | 挂起脚本 8–12 | 三颗 S0 小文件 | 无 | 摘要不符或不足 5,858 窗 [C14] | 拒绝 | 01 版走过，三颗真文件现在都抽完了 [C13][C15] |
| 3 | 挂起脚本 13–18 | 卡上两窗的日志和读数 | 无 | 没试过；读数超线；例子没按要求失败 [C16] | 拒绝 | 读数这一段在电脑上用真记录改出 7 例，全过 [C17] |
| 4 | 挂起脚本 19–20 | 条件，打印一次 | 一个 tmux 会话 | 会话起不来 | 没有作业，日志可见 | 01 版走过 [C13] |
| 5 | 调度 84–86 | 摘要；有没有上一次留下的前向 | 锁文件 | 不符，或有残留 | 停，没有碰卡 | 替身 [C18] |
| 6 | 调度 88–96 | 重复前向的结束行与七份比对 | 无 | 没有上限地等；重复前向以别的方式结束，或读数超线，就停 [C19][C20] | 没有碰卡 | 替身走过开工 [C13] |
| 7 | 调度 188–194 | 卡上空闲显存、盘 | 每片一个结果库 | 不够就等，没有上限，每半小时记一行 [C21] | 卡空着，日志可见 | 替身 [C18] |
| 8 | 调度 162–164 | 前向的报错 | 重排的片 | 显存不足：停 600 秒再排；超过十次就停 [C22][C23] | 做完的片留着 | 替身 [C18] |
| 9 | 调度 177–183 | 一片的行、S0 小文件 | 核对件与完成标记 | 键、身份、值、例子任一不对 [C24] | 不起新片，手上的做完 | 真前向 62 行走过 [C25] |
| 10 | 调度 182；合计程序 | 48 片的核对件 | 每颗一份合计 | 行数不是 2,996,460，或缺片 [C26] | 停，报我 | 只用替身走过 [N01] |

**等待：** 第 6、7 步没有上限。等的时候不占卡，也没有用掉不退还的东西 [N01]。01 版在第 6 步还要等 Wayformer 子集的起跑程序退出 [C27]。那个程序要 28,668 MiB 空闲，最近一次读数是 20,127 MiB [C28][C15]，所以两边会一起空等。02 版去掉的就是这一个等待 [C08]。

**共用的东西：** 一张卡上可能同时有本作业、子集的前向和别的进程。子集若趁空起来，本作业按第 7 步等显存。万一在同一刻相撞，按第 8 步处理 [N01]。盘留 100 GB 的线 [C29]。

**没有走过的行：** 第 1 步的配置摘要行、卡上的多进程、真数据上的合计。它们前后都没有不退还的东西 [N01]。第一项由批准件的条件补走，其余两项不挡批准 [N01]。

```claims
C01 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 7a3321d5aeccdae74516bd05f408354c538afafead6b1c9565c6cd3c7f375973
C02 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\config_N1_02.json | 17e7cb3053b2e4925d9e23a62ebf91b623411d780c5392416ff40a55860ec457
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 7bdb5287434469b8328818766450bcdf871784c5f1b3f7d460e6341d64558c70
C04 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\check_zero.py | 8531edf9ce3cc947cb52b136d8898da5a7c341674db722c588ee4f35bc74bca4
C05 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\total_zero.py | 6f0978815f8611759ba1fe358a603b001611214a856e7c68a63035275b27e77c
C06 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\scripts\trial243_card_01.sh | 99b17e9e8c93e5647a12c44a8578e56aa64853777667419e285872ee2e4912a3
C07 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\n0_ledger_r5.py | f45a3def497181f2259ee707661d1ae6ce7912550c324bc628a3e19101a9636a
C08 | sha | T5\cl1185_approval_243_n1zero_frames_and_118_plan\MAKE_02.txt | a840064e00e9b56a8e9f65a519e0a64c2bd5a059331bc7650556313c79a53f05
C10 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 5 | contains "REFUSED: SUMS is not the approved one"
C11 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 6 | contains "REFUSED: config_N1_02.json is not the approved one"
C12 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 7 | contains "REFUSED: armed before, use again243"
C13 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7839_10.4.42.243\stdout.txt | 105 | contains "done 12 of 12 starts 12"
C14 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 10 | contains "d['windows'] == 5858"
C15 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\7869_10.4.42.243\stdout.txt | regex ^0, 11983 MiB, 20127 MiB, 11 %$ | exactly 1
C16 | line | T5\cl1185_approval_243_n1zero_frames_and_118_plan\files\arm243_n1_02.sh | 17 | contains "g['over_1e3_rows'] == 0 and g['top_differs_rows'] == 0"
C17 | output | T5\cl1185_approval_243_n1zero_frames_and_118_plan\TEST_02.txt | regex ^TOTAL failed 0$ | exactly 1
C18 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | 10 | contains "cases 30 failed 0 RESULT PASS"
C19 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 91 | contains "the repeat job ended otherwise"
C20 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 93 | contains "readings of the repeat"
C21 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 194 | contains "now - told >= 1800"
C22 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 163 | contains "hold = time.time() + C['oom_pause_s']"
C23 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 164 | contains "if ooms > 10"
C24 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 170 | contains "stop = stop or (40"
C25 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\7847_10.4.42.243\stdout.txt | 19 | contains ""rows": 62"
C26 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | 58 | contains "2996460"
C27 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\runner.py | 94 | contains "if w == 'go' and not s: break"
C28 | output | T5\cl1168_ruling_wf_nuplan_243_gate_stays_and_142_estimate_inputs\RULING_CL1168_WF_NUPLAN_243_GATE_STAYS_AND_142_ESTIMATE_INPUTS.md | regex ^- 门是 28,668 MiB | exactly 1
C29 | output | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1180_n1zero243\code\config_N1.json | regex ^ "space": 100000000000,$ | exactly 1
N01 | nocode | 统筹的判断、范围与未读未核事项
```
