# 把关记录 CL1008 乙方 r2：Wayformer WOMD 08 等待程序改 W1 后挂起 [C01]

Tier 2 - 判错的代价是 08 在条件不满足时被启动，或条件满足而不启动、GPU1 空转到截止；恢复途径：等待程序每步留事件记录，明早只读回读，08 启动后仍有状态核对 [N01]。
Action: none
写于 2026-12-11 14:53，会话「科研（6）」，技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
SUPERSEDED-OK s08_waiter.py 只作为与 r2 比较的旧版引用 [N01]
结论：接受。两处与派发字面不同的做法（新建 r2 清单与 r2 挂起命令、沿用 run_r1 目录）接受，理由见第 2 节 [N01]。

## 1 核对表

| 项 | 原件 | 结果 |
|---|---|---|
| 交回件摘要 | 报告 r2 [C01]，回执 RESULT: PASS | 相符 [N01] |
| 新旧等待程序的差异 | r1 [C02] 对 r2 [C03]，我自己 diff | 只动 W1：非零退出改名留档、记事件、隔一个轮询间隔重跑，连续三次才停；退出 0 清零计数；无标记输出仍立即停 [C04][C05] |
| 挂起清单 | r2 清单对 r1 清单 diff | 只换等待程序一行，其余五个文件摘要不变 [N01] |
| 挂起命令 | r2 对 r1 diff | 只换清单名与程序名，运行目录与清单文件不变 [N01] |
| 主演练与单点违反 | 记录 2605 [C06] | 17/17 与 17/17；含 A16、A17 与 M_W1_rc3 [C07][C08] |
| 挂起输出 | 记录 2606 [C09] | 14:46:30 六个文件核对 OK，进程 4124362 为会话首进程，首次核对退出 0、WAIT_FINAL_RECEIPT 130 [C10] |
| 脱离演练 | 记录 2599、2600、2601，我本次读完 | 用 r1 做的：启动它的 ssh 调用结束后进程仍在，随后走完读验、启动、状态并写 done。r2 未改这部分，沿用 [N01] |

## 2 两处字面不同

- 不改已交付的 r1 清单而新建 r2 清单：已交付文件不原地改，做法正确 [N01]。
- 回读脚本不改、r2 仍写 run_r1：回读脚本只按 run_r1 读事件、停止或放弃记录和各步输出尾部，r2 新增的非零输出文件会在目录列表里出现但不打印尾部。可接受；若明早见到 w1_nonzero 事件，再让它打印那几个文件 [N01]。

## 3 未核与未读

- 未核：142 上实际运行的字节等于本机 r2，只有挂起输出里的 sha256sum -c 一行为证 [C10]，我不连服务器 [N01]。
- 未读：rehearse_s08_waiter_r2.py、mutants_s08_waiter_r2.py、deploy 与 make_deploy 的 r2、验收计划 r2 全文；记录 2605 只读了结果行 [N01]。

```claims
C01 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\REPORT_CL1008_SIDE_B_S08_WAITER_r2.md | 782f8e22647cb50c20c41f44d7484ddfc99a15eb7f940f5860ce1202e1ae2773
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter.py | 8842c805094d20a02dfc5c7e549129bc406695ec9d51699d5ce6fb4aa9e01915
C03 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | e862867a2e63bc450c471749948eead8e36b9af149351ec86db38add14e46188
C04 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 116 | contains "P1_NONZERO_LIMIT = 3"
C05 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\s08_waiter_r2.py | 131 | contains "fails = []"
C06 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 629693e551784c704be6d8c89ee86cb88383401ffb26de7f6b3ed51f2456a135
C07 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 43 | contains "REHEARSAL PASS 17/17"
C08 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2605_stdout.txt | 62 | contains "MUTANTS PASS 17/17 detected"
C09 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2606_stdout.txt | 15d926ad0e917813c68311a14da8b6d896859a61077abb3b5855e7239643648a
C10 | line | T5\cl992_wayformer_womd_training_package\s3_exec\cl1008_s08_waiter\records\SSH_2606_stdout.txt | 3 | contains "s08_waiter_r2.py: OK"
N01 | nocode | gate record of an armed waiter revision; states what was diffed and what was not read
```
