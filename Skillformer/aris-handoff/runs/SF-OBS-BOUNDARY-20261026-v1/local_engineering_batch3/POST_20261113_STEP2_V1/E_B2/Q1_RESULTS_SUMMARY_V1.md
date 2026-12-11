# 批次 E：Q1 结果汇总（预览，未登记，2026-11-17）

中文摘要：
- **结果：** Q1 的 6 次运行全部通过工程门：数值门和学习门都通过，收尾结论都是 PASS，没有稳定性失败，也没有待定或停止的行。
- **按登记规则的结论：** 没有稳定性失败，且 6 行全部 PASS，所以锁定为 **Q-a**。网格是 1e-4、3e-4、1e-3；第二步的退路是 3e-4、1e-3；第二阶段的分段是 Q2a（15 次）和 Edet_Qa（3 次）。这是 lock_q_grid_v3 的固定规则，不需要用户裁定。
- **证据范围：** 只用 V0 的验证点，来自 C7 读回、经冻结验收器核对过的 gate_inputs；没有读 B、A 或测试集。
  - 这些数字只用于工程门，不是科研结论。
  - b2 的第一阶段终态是 2h 的本地恢复认定。
- **本文件只是预览：** 用冻结的 q1_results_collect_v1.collect() 只读算出，**没有登记锁**。
  - 登记要用同一工具的 write()，在 LEDGER_S2/b99548f5/QLOCK/ 下只写一次；
  - 登记之后，账本拒绝 Q1 行的任何新事件；
  - 所以登记前请用户确认。

## Q1 各行（U = 38400 次更新；V0 = 验证集指标）

| 运行 | 头 | 种子 | 类别 | 收尾 | 数值门 | 学习门 | step0 V0 | 最后 5 点中位 V0 |
|---|---|---|---|---|---|---|---|---|
| q1_o_f_1e3_1001 | output_only_frozen_D | 1001 | ACCEPTED_PASS | PASS | 通过 | 通过 | 18.307 | 0.2677 |
| q1_o_f_1e3_1002 | output_only_frozen_D | 1002 | ACCEPTED_PASS | PASS | 通过 | 通过 | 7.927 | 0.2701 |
| q1_o_f_1e3_1003 | output_only_frozen_D | 1003 | ACCEPTED_PASS | PASS | 通过 | 通过 | 15.149 | 0.2744 |
| q1_r_f_1e3_1001 | raw_waypoint | 1001 | ACCEPTED_PASS | PASS | 通过 | 通过 | 12.696 | 0.3667 |
| q1_r_f_1e3_1002 | raw_waypoint | 1002 | ACCEPTED_PASS | PASS | 通过 | 通过 | 13.949 | 0.3178 |
| q1_r_f_1e3_1003 | raw_waypoint | 1003 | ACCEPTED_PASS | PASS | 通过 | 通过 | 13.743 | 0.4000 |

## 锁（预览）
- schema skillformer_q_grid_lock_v3；decision Q-a；预览中锁的 SHA-256 为 c47238c8bdaf8ce50dc94819d38942793a47ed60ad55f4d277d4f3917f51d153。
- 计划 b99548f5…；U 批准 compute_u 851bea4e…、confirmation 4e087d80…；Q1 roster fc946fce…。
- 预览的完整结果在 E_B2/Q1_RESULTS_PREVIEW_V1.json。

## 之后的顺序（按计划，不在本文件中决定）
- 登记 Q-a 锁（用户确认后）。
- Q1c：1e-4 的 6 次补充运行。它们不进入锁，也不参与正式学习率选择、U 或 B。只有 Q1c 未全通过时，才需要用户的 proceed 记录。
- 之后是 Q2a 和 Edet_Qa。
- 下一批发射前，先做 Part B（supervisor 写证明的期限），单独设计和复审。
