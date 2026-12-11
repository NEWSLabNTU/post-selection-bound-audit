# EVIDENCE CL995：推送需要留下的证据

Tier 3 - 推送不可收回；写错的代价是“封存摘要早于留出集读取”缺外部证据；恢复途径：报告与新克隆复核，远端历史可随时再取。
Action: none
写于 2026-12-06 20:53，会话「留出线7b」。依据：O2 裁定要求摘要推送时间戳 [C01]；推送脚本 [C02]。[N01]

| 需要它的地方 | 证据 | 写出者 | 只在何时可得 | 比对者 | 状态 |
|---|---|---|---|---|---|
| O2 裁定：封存摘要带外部时间戳 [C01] | 新提交的 40 位哈希与提交时刻 | 第 148 行，提交成功后 [C03] | 远端历史随时可取 | 新克隆 [C04] | 运行保留在报告里 |
| 推上去的字节等于签署与回执 | 新克隆里 14 行清单逐行一致，7 个绑定文件摘要一致 | 第 161 行 [C04] | 远端随时可取 | check_tree | 运行保留在报告里 |
| 推送成功 | push 输出末尾与退出码 | 第 150 行 [C05] | 只在运行时 | 我读报告 | 运行保留在报告里 |
| 推送早于 7b 与留出集读取 | 提交时刻（本机时钟），远端收到时刻见 GitHub 仓库活动页 | 第 148 行 [C03] | 提交时刻随时可取；活动页时刻由 GitHub 保存 | 我与跨家族终审 | 提交时刻运行保留；GitHub 收到时刻未由脚本记录，7b 包里由我从远端读取一次 |
| 报告本身 | REPORT_CL995_PUSH.md | report() 在成功末尾与每个停止处写 [C06] | 运行时 | 我 | 运行保留 |

本次不读任何真值、标签或留出集数据；推送内容只有回执、放行文件、绑定、签署与两份记录 [C07]。[N01]

```claims
C01 | line | T5\cl445_gate_spec_v0_2_survey_wayformer_plan\RULINGS_2026-11-21_0008_wayformer_womd_o2_o4.md | 13 | contains "摘要推送时间戳"
C02 | exec | T5\cl995_push_blindfit_seals\push_cl995.py | 92b3f0dfba277fcd3a6845326db07d1f296136dd61811db2b823bf1b97acbdf3
C03 | line | T5\cl995_push_blindfit_seals\push_cl995.py | 148 | contains "say('commit %s at %s'"
C04 | line | T5\cl995_push_blindfit_seals\push_cl995.py | 161 | contains "check_tree(os.path.join(VERIFY, NAME))"
C05 | line | T5\cl995_push_blindfit_seals\push_cl995.py | 150 | contains "say('push exit %d: %s'"
C06 | line | T5\cl995_push_blindfit_seals\push_cl995.py | 97 | contains "REPORT_CL995_PUSH.md"
C07 | sha | T5\cl995_push_blindfit_seals\staging\push_cl995_2026-12-06\SHA256SUMS_push_cl995.txt | dcb5ddcff30bc4a7cc41bc73caf374fbe3d96be40918315e12a3824750c70553
N01 | nocode | evidence inventory of the push script; rows name script lines bound in the claims
```
