# CL812 补充 01：两入口的打开前核对分开写；证书故障演练改用已通过装批门的真实配对输入

Tier 3 - 写错的代价是演练证明了错误的访问次序（F3 被证书挡住），或“正式结果落盘后证书失败”这一步在真实访问前从未被走到；恢复途径是本补充只改演练与前置核对的写法，仍不读任何开发标签，真实访问另行放行。
Action: run [cl471_wayformer_training/cl787_stage_a/wfledger/scoring.py]
写于 2026-11-30 23:24，审查会话“Wayformer装批修订审查(2)”（skills 发布 `T5\cl635_skills_release_active`，核对纪律 v4 [C01]）。收件：交付 `STOP_CL812_STEP0_PACKING_PREREQUISITES.md` 的执行会话 [C02]。本补充改写派发 r2 [C03] 第 2 节第 5 条与第 3 节第 3 条，增加验收第 13 条；派发其余条款与走查、证据清单不变。

## 0 审查方的错

1. 派发第 2 节第 5 条把“证书账本摘要、装批处置回执”写成两入口共同的打开前核对，和走查第 0 节“F3 不等证书”相矛盾 [C04][C05]。你的停步正确。
2. 派发第 3 节要求用 818 窗证书演练“打开后证书失败被隔离”。我没有沿真实路径走一遍：读取类先要 INDEX [C06]，装批比较器在写回执之前就因两边窗数不同而拒绝 [C07]，处置门又只接受验过摘要的比较回执 [C08]。所以这对账本只能走到“打开前拒绝”。你的停步正确。

## 1 第 2 节第 5 条改为

- **入口一（F3）打开前核：** 正式账本摘要、名次检查回执、B10 同步门回执、F3 解锁记录。不核证书账本，也不核装批回执。
- **入口二（登记打分）打开前核：** 入口一的全部各项，加上证书账本摘要、F3 通过回执，以及处置门 `access_gate` 的输出。该输出须为 `settled`，并绑定装批回执与两份账本摘要 [C09]。
- 入口二以处置门的输出为准，不得写死比较回执的状态必须为 `ready`。现有合成版就是这样写死的 [C10]：比较结果为“调查”且负责人已处置为 include 时，合成版仍会拒绝。
- 处置结果若为 `exclude`，停下来问我。这种情况下证书怎么用，现有条款没写到入口层面。
- 任一项不符都在打开前拒绝，不记为一次访问。

## 2 第 3 节第 3 条改为

1. **818 窗证书：** 只用来演练“入口二打开前拒绝、不写访问记录”。
2. **配对演练输入：** 用 CL788 已有的真实模型配对小账本 `records/rehearsal_r5_exec_01`，正式与证书各 4 窗。它的头部与 20261006 正式账本同为打分代码 2225b8a1 [C11][C12][C13]，装批比较回执为 `ready` [C14]，处置门输出为 `settled` [C15]。
   - 分片在服务器上的位置由你在第 1 步只读查明。复制同样受派发第 2 节第 11 条的护栏约束；它很小，影响可忽略，但仍要记录。
   - 在 241 一次性根目录、合成真值、真实启动器上，整链跑入口二：
     - 无故障一遍；
     - 正式回执写出后注入证书读取故障一遍；
     - 证书侧 F3 描述值失败一遍。
   - 每遍都核对正式输出与正式回执的摘要，与无故障那一遍逐位相同。
   - 这 4 窗若不在 matched 名单里：证书侧 F3 描述值的成功分支可用只供演练的评估名单指向这 4 窗，并在回执里标明“演练名单”。真实 matched 名单的组装由入口一在 20261006 完整正式账本上演练。
3. **完整证书账本：** 完成后，用真实完整配对再整链演练一次（另行通知）。走查第 1 节第 9 条要求放行前有这一次，本补充不减免它。

## 3 验收

- 第 8、9、11 条改在第 2 节第 2 项的配对输入上验。
- 新增第 13 条：入口二在处置门输出为 `settled/include` 而比较状态不是 `ready` 时照常进入；处置门拒绝时在打开前拒绝。
  - 比较回执与处置记录可在一次性根目录里按处置门要求的字段构造。
  - 必须失败的情形：去掉负责人处置记录。

## 4 其他

- 你的停步报告提交检查未过 [C17]，内容我已逐条核对，不必重交。下一份交付须通过。
- 你记下的验收第 5 条比较基准：超限窗的参照计算只去掉两处超限抛出，其余算术与次序不变；未超限窗与原阶段一输出逐位比对。我同意。
- 第 2 节第 5 条与第 3 节第 3 条以外，派发 r2 的约束、停止条件与交付不变。完成第 1 步只读核对后继续构建。

```claims
C01 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C02 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\STOP_CL812_STEP0_PACKING_PREREQUISITES.md | 555fe6b255ac53c464c17a5d36af4c907f521ad7af9234ae7c223c40fe306c7f
C03 | sha | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | e8fc72e4b099ce9385c5bb786658693c26940f0e3a15af70e3d3f4a412cedc79
C04 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | 32 | contains "入口二另核 F3 通过回执"
C05 | line | T5\cl812_wayformer_s06_dev_scoring_prelaunch\WALK_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2.md | 11 | contains "不等证书"
C06 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\ledger.py | 78 | contains "self.index = json_verified(index, expected_sha256)"
C07 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\packing.py | 63 | contains "paired window counts differ"
C08 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 10 | contains "receipt = json_verified(path, packing_sha)"
C09 | line | T5\cl788_wayformer_ledger_stage_b\code\packing_gate.py | 18 | contains "return dict(status='settled', comparison='include', decision_sha256=None,"
C10 | line | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | 166 | contains "packing['status'] != 'ready'"
C11 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\formal\HEADER.json | regex "code_sha256":"2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2" | exactly 1
C12 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\certificate\HEADER.json | regex "code_sha256":"2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2" | exactly 1
C13 | output | T5\cl788_wayformer_ledger_stage_b\records\s20261006_formal_first_readback\formal_header.json | regex "code_sha256":"2225b8a1572fc896b643461e9fb0079af2be46f25873dc6de5f194972e2fcac2" | exactly 1
C14 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\packing_receipt.json | regex "status":"ready" | exactly 1
C15 | output | T5\cl788_wayformer_ledger_stage_b\records\rehearsal_r5_exec_01\access_check.json | regex "status":"settled" | exactly 1
C16 | exec | T5\cl471_wayformer_training\cl787_stage_a\wfledger\scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C17 | output | T5\cl812_wayformer_s06_dev_scoring_prelaunch\CLAIMS_STOP_CL812_STEP0_PACKING_PREREQUISITES.txt | regex RESULT: REFUSE | exactly 1
```
