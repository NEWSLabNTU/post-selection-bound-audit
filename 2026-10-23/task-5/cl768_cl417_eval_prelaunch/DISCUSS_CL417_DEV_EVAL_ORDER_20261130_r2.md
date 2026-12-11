# 讨论材料 r2（替代 r1）：暴露对（v3, M_Y）dev 评估的顺序、关卡与正对照的位置

级别 1 - 写错的代价是讨论按错的顺序或错的关卡决定放行；恢复途径是本页不批准任何运行或解锁，每一步都绑了设计条文或裁定原件，讨论后由负责人另行决定。
Action: none
写于 2026-11-30 23:14，CL765 M_Y terminal originals handoff 会话（负责 CL417 审查），skills 发布 `T5\cl635_skills_release_active`，提交检查 v5。依据：交接第 1 节第 2 条 [C01]；冻结设计 v1.0 [C02]。本页不是评估派发。替代同目录 r1 [C18]：按负责人 23:11 的意见改三处——正对照判据先单独送审、第 0 步加 v3 对 v2 比对、第 2 步加分析对的书面指定；讨论点相应改写 [N01]。

## 1 要讨论什么

dev 评估要读 dev 标签，两臂各一次 F3 解锁、一次全量打分解锁（设计 P5 [C03]），读过收不回。交接把它列为讨论后由负责人单独决定的事项 [C01]。本页把设计规定的顺序、每步的关卡、正对照插在哪一步写清楚，供负责人决定何时放行 [N01]。

## 2 评估顺序

| 步 | 做什么 | 读什么标签 | 过关条件（不过则） | 出处 |
|---|---|---|---|---|
| 0 | 无标签准备：v3 对 v2 的 100 轮检查点逐位比对（11-27，按执行方读数通过）[C19]；两臂台账与 A3 自检、M_Y 数据顺序、合成真值全流程演练、`metrics.py` 与 CL173 合成比对 | 无 | 已接受 [C04][C05] | 设计第 120 行 [C06] |
| **1** | **正对照**：先把判据（修订稿 r2）单独送 GPT 一侧终审并由负责人签字，再用训练标签打分、D5 读 e(J) [C07][C20] | 训练标签（签字之后） | e(J) 带下端 > 0，且 e_X(J)、e_Y(J) 点值都 > 0；不过则不开任何 dev 解锁，先查块映射 [C07] | 负责人 11-30 裁定 [C08][C09] |
| 2 | 放行包（正对照读数出来后第二轮送审，不再含判据）：按真实代码重写的走查与易逝证据清单（含 12:00 裁定的五条与 B3、B4 安排）、DESIGN 页；分析对 (v3, M_Y) 的书面指定记录，绑定两臂末轮检查点摘要，F3 之前写好 [C21] | 无 | 终审与签字 | [C09][C10] |
| 3 | 放行当场、读任何 dev 标签之前：重算 dev H5 整文件摘要；B3（正式种子已存输出与 CL173 表逐值比对，封存内、日志条目在最前，只出计数与最大差） | 已存的 dev 打分输出（历史源，记日志） | 摘要等于登记值、B3 全等；不过则停，两臂一次访问都没花 | [C08][C09] |
| 4 | 每臂 A1：在真实场景与本臂真实台账上组装、做资格判定，不开 H5 | 无（场景资格输入） | 组装与资格通过；任何停止都在读标签之前 | 走查补充 01b [C11] |
| 5 | 每臂 A2：matched 子集上的 F3（一次解锁） | dev 标签 | Top-1 ADE 对 CV、minADE@6 对 K=6 两项 bootstrap 上界都严格 < 0、观测均值 < 0 [C12]；任一臂不过：不作暴露判读、不追加，解封等裁定 [C13] | 设计第 120、122 行 |
| 6 | 该臂 F3 过后：全量打分（一次解锁）、同一解锁内建本臂 store 与 CL173 切片、T6；同臂对账按 1e−9 核 H 与 Hdel | dev 标签 | store 或切片失败只挡盲 T3，不作废已花的打分访问 [C09] | 设计第 120、253 行 [C06][C03] |
| 7 | 两臂回执齐备：盲态算首对 e(J) 带的半宽 w | 封存内 | w ≤ Δ 不追加；w > Δ 追加 20261008 一对 [C14] | 设计第 173、187–188 行 |
| 8 | 终局：读方向与各区间句子；安慰剂数值到 T3 终局才看 [C15] | 封存解除 | 按 DESIGN 页的结果区间 [C10] | 设计第 165 行 |

**正对照在第 1 步**：判据先过 GPT 一侧终审与签字，之后才用训练标签读数；读数排在放行包第二轮送审之前，是开任何 dev 解锁的前提 [C08][C07]。台账现在在建：21:42 的执行方回执记 M_X 台账已过 3,956 / 12,940 窗，M_Y 未开始 [C16]。台账完成后还要训练标签打分与 D5 读数，判据在 r2 签字前保持盲态 [C07]。

## 3 讨论要带的三点（我的意见，待负责人定）

1. **某臂 F3 不过时怎么办。** 设计只写了"解封等裁定" [C13]，没有给补救路径 [N01]。放行前定下，写成补充条款登记，在任何 dev 解锁之前签字；至少写明哪些事可以做（查实现、查身份）、哪些不能做（换门、换参照、拿另一臂顶替 [C12]）。
2. **w > Δ 的代价。** 追加的 20261008 一对要两次训练，DESIGN 页估约两次各 38.5 小时 [C10]，外加同样的评估。第二对要等触发记录封存回执核对、公布"追加"之后才能派出，不能提前预训 [C22]。它是否卡住留出读取，取决于留出解封的其余前提——dev 依赖诊断、第三模型方案、留出登记独立冻结等 [C17]——哪一项最后完成：只有这些都先完成时，第二对才在关键路径上（推断）[N01]。
3. **送审分两轮。** 第一轮现在送：正对照判据（r2）单独送审 [C20]，趁台账还在建。第二轮在正对照读数出来后送放行包，不再含判据 [N01]。r1 里我主张"读数出来后一次送审"，与 r2 第 3 行和裁定补充 01 第 5 项矛盾，已改 [N01]。

```claims
C01 | sha | T5\cl765_cl417_my_terminal_and_handoff\HANDOFF_CL766_CL417_AFTER_MY_TERMINAL.md | f670b9aa09b598e1214ac22789c3a0b154c03e624b568f1dc7db1f2510e57022
C02 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C03 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 253 | contains "F3 和评分分别解锁"
C04 | sha | T5\cl770_cl417_eval_implementation\GATE_CL770_A_B_C_DELIVERY.md | 5af3c6c60de38a70ca31152e4c00e944f9dbfc8779b73a4cd235053b60f6fcc0
C05 | sha | T5\cl799_cl417_positive_control\GATE_CL799_STOP_AND_CL770_SUPP02B.md | 8a31ca6c361e5f1fba3e28533f8f79b604d879437fae29b35fba237889b97341
C06 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 120 | contains "该臂 F3 通过才开全量打分并做 T6"
C07 | sha | T5\cl799_cl417_positive_control\DESIGN_CL417_POSITIVE_CONTROL_20261130_r2.md | 832c0e1dfcefd2707e16c80f73e50b4ad7ff87930541cd3c7b9991876ab91727
C08 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130.md | 38584c6955df4124c34496c9188cddbf73e5a3aa67893cd6762ed478ac0bcaab
C09 | sha | T5\cl770_cl417_eval_implementation\RULING_CL770_GATE_FOLLOWUP_20261130_ADDENDUM_01.md | 7a8964b80fd7a509d5af20e8fd60205e2c3bdd79093878b4de43f7ef8dcbc903
C10 | sha | T5\cl768_cl417_eval_prelaunch\DESIGN_CL417_EVAL_20261129.md | 83726c381c297b2f6189c1a978d409536b1774369db5560ff5fe23c9171331e2
C11 | sha | T5\cl768_cl417_eval_prelaunch\WALK_CL417_EVAL_20261129_ADDENDUM_01b.md | d28be6f38274607369a81e5cf83368f1daf6511b389abb61c0ea99f2ef31c352
C12 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 122 | contains "两项配对 vehicle-day bootstrap 的双侧 95% 上界都严格小于 0 才过"
C13 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 184 | contains "未到有效触发，不作精度决定、不追加、不判读暴露"
C14 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 188 | contains "追加 20261008 一对"
C15 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 165 | contains "须等到 T3 终局才查看"
C16 | output | T5\cl799_cl417_positive_control\cl799_build_01\resume_supp01\records\ledger_pair_status_09.wrapper.stdout.txt | regex "X": \{"actions": 3773169, "windows": 3956\}, "Y": \{"actions": 0, "windows": 0\} | exactly 1
C17 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 224 | contains "解封前完成已界定的暴露 dev 部分"
C18 | sha | T5\cl768_cl417_eval_prelaunch\DISCUSS_CL417_DEV_EVAL_ORDER_20261130.md | e3cf49220893f924509efb2190369e4c4d6a1458a75419dbf8c3a62a38a2152a
C19 | line | T5\cl645_cl417_mx_v3_terminal\GATE_CL417_MX_V3_TERMINAL_AND_S1_FINAL_r2.md | 25 | contains "比对一项按读数已通过"
C20 | sha | T5\cl813_cl417_pc_criterion_review_gpt\DISPATCH_CL813_CODEX_REVIEW_PC_CRITERION.md | d172ed4de292e8d71a4a7c907a4a56eab56669888675478d571c50572aba416c
C21 | line | T5\cl612_cl417_measured_init_refit\RULING_CL417_INIT_MEASURED_REFIT.md | 9 | contains "书面指定分析对为（v3, M_Y）"
C22 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 177 | contains "才公布“追加／不追加”，此时才可派出第二对"
N01 | nocode | discussion framing and the reviewer's opinions on scheduling and remedies; no statement about what any code does
```
