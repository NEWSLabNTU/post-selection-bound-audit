# CL812 第 0 步停步报告（20261006）
Tier 3 - 两种冲突的前置条件会使合成演练证明错误的访问次序。恢复由派发方明确两入口的前置条件与故障注入时点。
Action: none

## 第 0 步与处置

1. 派发、走查、证据清单的 r2 字节分别匹配给定 SHA-256 和同名最终 CLAIMS，三份末行均为 RESULT: PASS。原始对照含观察值与期望值。[C01]
2. 第 2 节约束 5 要求打开前核两账本摘要、名次、B10、装批处置，另给入口二加 F3 通过回执。走查则明确 F3 不等证书，只等 P3/P4，登记打分才等 P7/P8。这会改变首次 F3 能否开始。[C02][C03][C04]
3. 即使单看入口二，派发指定本轮用 818 窗证书演练打开后隔离窗集失败、保全正式结果。[C05] CL788 的停步记录是 818/2915，缺 INDEX 与 COMPLETE，此为历史快照。[C06] 原读取类先验 INDEX；即便补一份 818 窗索引，原比较器也在生成装批回执之前拒绝两边窗数不同。处置函数以验过摘要的原比较回执为输入。由此，按真实启动次序，这一对账本能检验打开前拒绝；它不能同时检验打开后的正式结果保全。[C07][C08][C09][C10][C11]
4. 状态名称本身可以解释：原装批回执为 ready 且无额外处置时，访问门返回 settled/include；遇到调查或 hold 走独立的调查及负责人处置分支。缺少有效的原比较回执在两种分支之前。[C10][C12][C13]
5. 依派发第 0 步与纪律 v4 A9 停在本机。没有发起服务器连接、复制或访问，没有写真实日志。241 空间、两份账本体积、142 训练和当前步时均未经本次实测。原有的 818 窗及护栏数值不能代替这些读数。[C14][C15]

## 第 2 节逐项核对

| 条款 | 本轮判断 |
|---|---|
| 1 窗集、算法和容差 | 未见独立反证。缩小正式窗集将改变本轮要求。 |
| 2 四种读后异常 | 原打分代码有两处残差抛出和两处输入异常。新入口待建。[C16] |
| 3 一窗一次 | 原流程在正式侧保存已读窗，在证书侧复用。新入口待验。[C16] |
| 4 输出范围 | 属新入口要求。尚无运行产物。 |
| 5 打开前核对 | 两处有据冲突，见陈述 2、3。 |
| 6 打开后先核整文件 | 属新入口要求。本轮无访问。 |
| 7 正式结果先行 | 修订 03 规定正式结果先落盘，同时要求访问前装批完整性与坐标线已了结；指定的残缺账本在该门之前受阻。[C17][C08] |
| 8 日志 | 属新入口要求。本轮无日志追加。 |
| 9 解锁 | 计划要求重新绑定至 Wayformer。本轮未写解锁草稿。[C18] |
| 10 读取与账本复制 | 本轮停在连接前。历史主机记录不代替现场读数。 |
| 11 训练护栏 | 原报告记有证书触线。当前读数未知，本轮没有复制。[C06][C14] |

## 验收计划状态与恢复建议

验收 1–12 均未运行，尚无可冻结的验收脚本、验收计划摘要或整链回执。第 5 项按负责人本轮澄清保留：超限窗参照计算只移除两处超限抛出，其余算术及顺序不变；未超限窗仍与原阶段一输出逐位比对。第 8 项需要一次确实通过前置门、确实写完正式结果的运行。第 9、11 项的成功分支还需要具有相应支持集的成对输入。[C05][C16]

建议派发方统一两处文字：F3 的证书依赖按走查区分；对登记打分，把现有残缺账本用于打开前拒绝，再用完整、配对且通过原装批门的演练输入，在正式结果及回执落盘后注入证书读取故障，分别验收两阶段。演练用配对输入的来源和这种故障注入须由补充派发指定。完整真实证书的整链演练仍依后续通知。此次未调整任何入口或验收口径。

## 前提文件与记录范围

| 角色 | 文件、用途及影响 |
|---|---|
| 前提，陈述 1 | r2 三文件、同目录三个最终 CLAIMS，检查脚本及其运行前摘要、原始输出位于本任务 exec 和 records。[C01][C19] |
| 前提，陈述 2–4 | 派发、走查、CL788 停步报告、run_stage_b_r6 的 compare 和 access_gate 调用、原账本读取器与装批比较器、装批门、修订 03 §5A。[C02]–[C13][C17][C20] |
| 前提，陈述 5 | v4 停步规则与本会话工具记录扫描；13 条父层调用，逐条的路径与词法命中见原始输出。[C14][C15] |
| 背景 | CL149 门、CL131 reader/common、Wayformer 打分及导入模块、计划指定段、修订 04 §2、服务器参考。依赖读取在停步处截止；adapter/history 仅看模块头。 |
| 工具 | research-core、环境发布说明、旧版提交工具说明及脚本头、v5 说明、Codex 会话扫描器。派发及记录目录的实际动态路径见检查原始输出。扫描不含其后的本报告编写与本地提交核对。 |
| 应有而尚未产生 | 两入口、计划、演练和复制回执、解锁与日志草稿均在本次停步之后；远端文件未列目录，也未推断其当前存在性。 |

破坏性命令扫描原件随附。扫描器源码中的删除、进程与 SSH 词为匹配模式；实际写入为本任务本机脚本和记录。无远端命令、远端记录或一次性操作。[C14]

```claims
C01 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/check_step0.txt | 3bebc7af7fb2b372e7c7ddd4c918b31109b4160446dd14aa9b9008ae6ac39d7a
C02 | line | cl812_wayformer_s06_dev_scoring_prelaunch/DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | 32 | contains "入口二另核 F3 通过回执"
C03 | line | cl812_wayformer_s06_dev_scoring_prelaunch/WALK_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2.md | 11 | contains "不等证书"
C04 | line | cl812_wayformer_s06_dev_scoring_prelaunch/WALK_CL812_WAYFORMER_S06_DEV_SCORING_20261130_r2.md | 62 | contains "F3 前要等 P3、P4"
C05 | line | cl812_wayformer_s06_dev_scoring_prelaunch/DISPATCH_CL812_WAYFORMER_S06_SCORING_ENTRIES_BUILD_AND_REHEARSAL_r2.md | 44 | contains "证书窗集不符"
C06 | sha | cl788_wayformer_ledger_stage_b/REPORT_CL788_CERTIFICATE_R7_GUARD_STOP_20261130.md | 131d95b95f492a910bdd6d89f06155839daab93ea2a087bad413288fe5addada
C07 | line | cl471_wayformer_training/cl787_stage_a/wfledger/ledger.py | 78 | contains "self.index = json_verified(index, expected_sha256)"
C08 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 62 | contains "if len(formal.windows) != len(certificate.windows)"
C09 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 82 | contains "json_new(destination / 'RECEIPT.json', receipt)"
C10 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 10 | contains "receipt = json_verified(path, packing_sha)"
C11 | line | cl471_wayformer_training/cl787_stage_a/wfledger/packing.py | 63 | contains "paired window counts differ"
C12 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 18 | contains "status='settled', comparison='include'"
C13 | line | cl788_wayformer_ledger_stage_b/code/packing_gate.py | 21 | contains "coordinate investigation needs the reviewer record and owner disposition"
C14 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/records/scan_step0.txt | 2d48ab130457d5c96ada404adc2ac5b986234a97795a326e3c03fd6fac312675
C15 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C16 | sha | cl471_wayformer_training/cl787_stage_a/wfledger/scoring.py | a6bc9aa3adb6c30304396de6aa97e1eab4e48bd4ab55a08a3e77aecdd4ab8e12
C17 | line | cl779_wayformer_amendment_03_packing/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md | 58 | contains "The integrity checks and the coordinate line (label-free) are settled before the access."
C18 | line | cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md | 136 | contains "Rebind the per-seed scoring unlocks"
C19 | sha | cl812_wayformer_s06_dev_scoring_prelaunch/exec/check_step0.py | 3cb8668e6a124c8ec1c652690a35fd2bd8a9dcc1bbf40c8c18a6f547f9829f7a
C20 | sha | cl788_wayformer_ledger_stage_b/code/run_stage_b_r6.py | 0f8bad32627c135db93ebe506845e7314b4e10238e5aace9673aa305cdf4ecd4
```
