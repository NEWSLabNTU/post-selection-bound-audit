# 把关记录 CL1015：CL1012 放行前修订的 241 CPU 演练（r2 报告）[C01]

Tier 1 - 判错的代价是正式转换或拟合带着未修好的分档、预留次序或续跑缺口上 241；恢复途径：本件不放行任何运行，正式放行另写 WALK/EVIDENCE r2 [N01]。
Action: none
写于 2026-12-11 16:44，会话「科研（7）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。

**结论：** 原 WALK 的五个阻断行，在这次演练里都有原始输出可证，接受为演练证据。正式运行仍未放行：还要在定稿字节上重写 WALK/EVIDENCE，做转换的预留，并把 PC 访问记录的副本传到 241 [N01]。

## 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 报告回执 | 回执末行 [C02] | PASS，NO MATCH 为 0 [N01] |
| 原始输出摘要 | 241 记录 6806 [C03] | 与报告绑定的一致 [N01] |
| W10 分档：真实特征只读计数 | 6806 第 53 行 [C04] | 零档 1,000，正档 655/636/624；把切点改到相邻整数会被拒 [C05] |
| W10 P8 不含零档、旧分档被拒 | 6806 第 88–90 行 [C06] | 相符 [N01] |
| W11 三条预留在建 fits 之前核完 | 6806 第 77 行 [C07] | 退出 1；在这次调用的时间段里，没有任何打开拟合表的行 [N01] |
| R 按模式续跑 | 6806 第 100、102 行与第 109 行 [C08][C09][C10] | additive 退出 17 后单独补跑；原 own 摘要不变，六文件逐字节相同 [N01] |
| W0、W8 包装 | 包装 r2 [C11]；卡规则 [C12] | 卡规则沿用 CL231：空闲 ≥8192 MiB，每 30 分钟查一次，最多 12 小时；拟合子进程只看得见 GPU1 [C13] |
| 故障注入在正式包装中被拒 | 6806 第 72–73 行 [C14] | 两种调用都在建输出前被拒 [N01] |
| 未演练：正式脱离运行与卡规则实跑 | 演练分支直接调用 worker [C15] | 脱离运行发生在打开任何文件之前；脱离后的 worker 与演练是同一函数，所以不阻断。卡规则见下条 [N01] |

## 新发现：卡规则只看空闲显存，不看排队次序

8192 MiB 的门槛，在 MTR WOMD 08 还在 GPU1 上训练时也可能满足 [C12]。08 首批爆显存后，要等 GPU1 空出 22528 MiB 才续跑 [C16]。拟合一旦和 08 同卡，08 的续跑就可能等不到这么多显存。所以正式拟合的放行要加一条启动条件：MTR WOMD 08 训练已经结束并有退出记录，AutoBot WOMD 多对象前向也已做完。这只是排卡，不改包装代码 [N01]。

## 已知缺陷（不阻断）

报 Python 异常时，EXIT.json 的 first_error 只记了 Traceback 的标头 [C07]，完整的报错在同一次运行的 stdout.ts.log 里。失败结账以那份日志为准 [N01]。

```claims
C01 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\REPORT_CL1012_PRERELEASE_CPU_r2.md | f4cde633fe78979f822d673c2056742513035316ce82c3c6d39f0514a6672099
C02 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\CLAIMS_REPORT_CL1012_PRERELEASE_CPU_r2.txt | 29 | contains "RESULT: PASS"
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 6559d155e3aff3abdd48f04966bdc5587dcd0907abe35919abde767f8677cb9c
C04 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 53 | contains "WF31_F2_COUNTS (1000, 655, 636, 624)"
C05 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 55 | contains "WF31_F2_NEIGHBOR_REFUSED"
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 90 | contains "WF31_F1_STALE_P8_REFUSED"
C07 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 77 | contains "WF31_EXIT_RECORD F3_bad_additive_reservation"
C08 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 100 | contains "WF31_EXIT_RECORD F6_additive_fault"
C09 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 102 | contains "WF31_MODE_FAILED additive rc=17"
C10 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 109 | contains "WF31_SHARED_FILES_PASS 6"
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 0fcf0067102e911b9d6f97ed9413cf2106ac9ccb87198616f459345d4af7f020
C12 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 58 | contains "if int(row[4])>=8192: return"
C13 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\bound_launch_r4.py | 213 | contains "env['CUDA_VISIBLE_DEVICES']=p['gpu_uuid']"
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6806_10.4.42.241\stdout.txt | 73 | contains "fake_fail_mode forbidden outside rehearsal output root"
C15 | line | T5\wayformer_posttraining_ports\policy31\cl1012_r1\stage_wrapper_r2.py | 171 | contains "if a.rehearsal:"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\handoff_20261206\s0708_recovery\RULING_20261211_S08_STOPS_SUPP01_CL1013.md | 06cf9fce97d636e629ffac7eb4e753bac4a4e35a94fdd5583cbfade78a942891
N01 | nocode | coordinator's gate record of a CPU rehearsal report; releases nothing
```
