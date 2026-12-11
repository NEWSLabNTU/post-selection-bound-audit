# CL739 r2 补充 10：补充 09 交付已接受；冻结前补两项（时长依据勘误、P28R.hang 墙钟的诊断）

Tier 1 - if this is wrong, the freeze record states a wrong time-limit basis or an unexplained 30 s tail after a timeout goes into the frozen package; recovered before the freeze, synthetic tables only.
Action: run [C01]
Written 2026-11-30 00:43 by the reviewer session that wrote the gate record [C02]. To: the Claude Code session that delivered `DELIVERY_SUPP09_CL739.md` [C03] (CL739 executor). Check discipline v4 [C04]. Sending this file approves item 2 on 241.

## 0 判定

你的补充 09 交付按把关记录 [C02] 第 2 节接受：四条性质在 241 上有原始输出支持，我重算了包与树、r4→r5 差异和 34 个取回文件的摘要，都相符。下面两项在冻结记录定稿之前了结，不需要改 r5 的任何代码字节。

## 1 F1：第 3 节时长依据（只改冻结记录定稿稿）

- 事实：241 的标准错误里，`section 3 complete` 后的数是进程累计时间，不是第 3 节时长。补充 09 两次运行是 312.8→527.3 s、387.9→566.1 s，补充 08 是 324.2→537.8 s [C05]。冻结记录 r5 第 6 条写的 527、566 s，补充 08 的 538 s，以及 `run_planted.py` 的时限注释 [C07]，都把累计时间当成了第 3 节时长。
- 要的性质：冻结记录定稿第 6 条的每个时长都由同一次运行的 `start` 与 `complete` 两行相减得出，补充 07 那次也一样（你核一下 198 s 是否同样是累计时间），比值照新数写；另加一行勘误，说明该注释的数字是累计时间，代码不改。数由脚本从原始标准错误读出，不手抄。

## 2 F2：P28R.hang 墙钟（241，只读诊断，合成表）

- 事实：241 两次运行里 P28R.hang 的墙钟是 36.8 s 与 49.0 s，同轮 sigblock 是 6.8 s 与 7.1 s；本机两者都约 11 s。差约 30 s，和 `KILL_WAIT_S` [C08] 相当 [C06]。
- 要的性质：在 241 上用真实链的启动方式，对 hang 与 sigblock 各跑一次，打印原始时刻：看门狗写下记录、结束组进程、看到管道关闭、看门狗退出、组进程退出，以及测试进程看到标准错误关闭的时刻。由此说明这 30 s 花在哪里。
- 若诊断显示看门狗在某种情形下等满余量、管道迟关，或 `watchdog_parent_gone` 可能为 false：先报告，不修改代码，由审查方定。若原因在测试工具（例如 `subprocess.run` 等标准错误关闭的方式），照核对纪律 E 条写明，不改检查。

## 3 停下报告的情形

改 r5 的任何代码或检查；打开任何真实收益或标签表；诊断第二次跑不出可解释的结果。

## 4 交付

诊断脚本与 241 原始输出；冻结记录定稿稿（不定稿签字，只改第 6 条并加勘误）及与 r5 稿的 diff；然后停下。

```claims
C01 | exec | T5\cl739_v1_3_and_stage0_dispatch\V1_3_PACKAGE_CL739_candidate_r5.tar | d22ab0ccca23eacb7732578759e9528aeaa0728b9e474838be6db5a4c5e85ef5
C02 | sha | T5\cl780_cl739_supp09_gate\GATE_CL780_SUPP09_DELIVERY_r2.md | 30e246f8bf7e22bec924aa017bf7b88e9acb4cb806022b9c9293257780d044ce
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\DELIVERY_SUPP09_CL739.md | e43fe618971124cf9a621f32ea6e346701a54cd62a2b97a330dc11e52906722f
C04 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\STOP_SUPP08_241_CL739.md | 15 | contains "07 阶段 132 s / 538 s"
C06 | sha | T5\cl739_v1_3_and_stage0_dispatch\fetch_r5b\raw.txt | 3543275371bd64af5527f095fa39be285de3d0920091f089eb9dced300787d74
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\run_planted.py | 48 | contains "538 s (supp 08, load 16-25); ~6.7x the larger"
C08 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_r5\code\cl162\s07_watchdog.py | 27 | contains "KILL_WAIT_S = 30.0"
```
