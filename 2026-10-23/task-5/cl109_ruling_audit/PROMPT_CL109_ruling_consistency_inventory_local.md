# CL109：评估侧裁定一致性清点（只读、只做本地）

**目的：** 按评估流程逐个环节，找出当前生效的条文、后来覆盖它的裁定、条文之间的冲突，以及写明「须单独登记」却还没有登记的修订。**只做清点和标记，不下结论、不提方案、不修改任何文件。**

**工作目录：** `D:\Codex\2026-10-23\task-5\`。新建 `cl109_ruling_audit\`，产出只写到这个目录。其他所有目录只读。不连服务器。

## 1. 输入（只读）
每个文件读之前先算 SHA-256，记入输入清单。下面写了 SHA 前缀的，必须一致；不一致就停下报告。

1. `D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\` 下：
   - `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md`（`9e69eb48…`）
   - `STAT_INFERENCE_REGISTRATION_V1.md`（`a7cbd822…`）
   - `STAT_INFERENCE_DECISION_DRAFT_V1.md`
   - `FROZEN_SHA256SUMS_V1_2.txt`
2. `cl70_stage2_protocol\STAGE2_PROTOCOL_OF_RECORD_v0_70_DRAFT.md`
3. `plan_2026-10-31_first_training\` 下：
   - `RESEARCH_CLAIM_FRAMEWORK_v1.md`
   - `PRETRAINING_DECISION_PACK_v6.md`
   - `PRETRAINING_DECISION_SHEET_v1.md`
   - `F1_SPEC_v1.md`
   - `GATES_SIGNOFF_RECORD_v1.md`
   - 全部 `RULINGS_*.md`
4. `cl86_training_gate_prep\`、`cl89_training_entrypoint\`、`cl91_pretraining_plan\`、`cl93_registration_fill\` 下的全部 `RULINGS_*.md`，以及 `cl93_registration_fill\DEPENDENCY_TABLE_v3_DRAFT.md`、`STAT_GATE_RECORD_v3_DRAFT.md`
5. `D:\Codex\2026-10-22\task\headroom_design_alignment_2026-10-22\HEADROOM_ORDINAL_VALIDITY_MINIMAL_AMENDMENT_V0_1.md`（`29cd7d7e…`）
6. 用户裁定的原文存档，即上述目录以外、名称含 `RULINGS_2026-10-2` 的文件。先在 `D:\Codex\2026-10-2*\` 下按文件名搜索（只搜文件名，不读无关文件），列出找到的路径和 SHA，再读取。**必须找到 10/24 12:17 和 10/26 21:33 这两次裁定的原文；找不到就照实写「未找到原文」。**

## 2. 要清点的环节（每项一行，不得遗漏）
1. 动作语义：删除 D(o)、替换 R(o,i) 或原位 swap、槽位顺序、S0 的读取顺序。**重点核对 V1_2 §4.2、v0.70 §3（10/24 12:17）与 10/26 21:33「swap 只原位替换，不重新排序其他槽」三者谁先谁后、谁覆盖谁。**
2. 动作集合 A_all，以及 oracle 名称
3. 主损失 J、动作收益 D、headroom H 的公式
4. 窗口总体：dev（2,915）和 confirmation（243）；结构零、NA、783 个缺口
5. 聚合层级与权重
6. 策略集合：S0、R_swap、H_cv、G_direct、P_del、SR-error、signed-response、B*
7. θ1–θ4 的定义，以及原四项 utility 检验的地位
8. Δ、1% SESOI、保守因子 c
9. OOF：A 线和 B 线、折数、分组单位、分折机械规则、折隔离范围
10. 种子：预测器的三个种子、选择器的三个种子，各指什么
11. 推断方案：bootstrap、依赖处置、D2、门 4 的关闭边界
12. 截止时点：每个环节「最迟何时冻结」，F2（11-01）与门签结记录（11-03）各怎么说
13. headroom 次要分析：ρ(H,U)、六个主参数、组合
14. 评估侧最低可用性门：§3.3、参考算法、C-14 的三层
15. 其他：清点中发现、但不属于以上 14 项的冲突，单独列出

## 3. 产出
1. `INPUT_INVENTORY.md`：每个输入文件的路径、SHA、是否与预期一致；没找到的文件也要列出。
2. `RULING_CONSISTENCY_TABLE.md`：每个环节一行，列为：
   - 环节
   - 各来源原文：逐条写「文件 + 行号 + 原文摘录（每条不超过 3 行）+ 日期」
   - 时间顺序
   - 按「后者覆盖前者」，字面上当前生效的是哪条
   - 冲突（有 / 无，冲突在哪）
   - 「须单独登记」的状态（已登记 / 未登记 / 不适用）
   - 不确定之处

   **不写建议，不判断哪条是对的。**
3. `REPORT_CL109.md`：说明做了哪些事、没找到哪些文件、哪里读不懂。

## 4. 规则
- 只读，不修改任何现有文件。
- 原文摘录必须逐字照抄。
- 拿不准的地方标「不确定」，不要猜。
- 不得自行补写定义，也不得替用户选择。
