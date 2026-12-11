# nuPlan 留出录制第二轮：7b 凭据现状表与补齐次序 r2（会话「留出线7b」首份交付）

Tier 1 - 写错的代价是负责人按不准的现状定次序与分工；恢复途径是按本表逐行所列原件重核。本件不放行任何运行、访问、派发、封存或 7b 批准。
Action: none
写于 2026-12-05 13:50，会话「留出线7b」，依据统筹交接 [C01]。T5 = `D:\Codex\2026-10-23\task-5`。技能与工具按环境说明 [C02]，提交检查用 v6。[N01]

本件替换同目录的 r1（STATUS_CL963_HELDOUT_7B_CREDENTIALS.md，未发出，作废）。只改第 7 项：r1 写完后暴露线在台账补记 tight/wide 已收，r1 的“dev 部分未齐”过时；其余各节与 r1 相同。[N01]

## 0 这件事为哪句话服务

论文主句：留出录制上冻结的 N6 相对冻结校准的观测收益，以及 S 相对 N6 的增量 [C03]。7b 是这一次只读一次的读取之前的最后关口；7b 获批前不读取、不列出留出数据或结果 [C04]。本表只回答：登记列的 13 项凭据 [C05] 现在各是什么状态，缺的按什么次序、由谁补。[N01]

## 1 结论

13 项里，齐的只有第 1 项（登记 v1.1 已冻结并推送）。第 12、13 项按定义只能在批准时出具。其余 10 项都缺或部分缺，其中三项是真正的长杆：[N01]

- 无标签套用入口与分析代码还不存在。盲终拟合入口的报告写明“套用入口（To write 第 2 项）与分析代码现在还不存在” [C06]。第 3、9、10、11 项都落在它身上。这是 7b 之前最大的一块工作。[N01]
- 盲终拟合（含 P_diff 单次拟合）的入口代码 11-21 冻结，真实拟合没有做 [C07][C08]。它要读 dev 标签，是一次真值访问，须负责人放行。[N01]
- D2（dev 依赖诊断）的执行与审定：台账全文、Stage 2 冻结件与相关文件夹都没有找到执行或审定记录 [C09][C10]。暴露设计也把它列为解封前须完成的事 [C11]。[N01]

暴露（第 7 项）归暴露线的负责会话：它上午的复核记录写明 dev 部分欠普查来源和 tight/wide 剔窗 [C12]，下午对 tight/wide 交付的复核写明“本项可以计为完成” [C55]。第 7 项剩下的是把冻结设计、两层终局、T3 终局与 tight/wide 的回执汇编成 7b 凭据；这是那条线的记载，我没有替它把关。[N01]

## 2 13 项现状表

状态：齐 = 工件存在且摘要已核；部分 = 有一部分工件；缺 = 未找到工件；批准时 = 只能在 7b 当时出具。来源列的文件均为 T5 下相对路径。[N01]

| 项 | 登记要求（v1.0 第 11.14 节） | 现有工件、摘要、日期 | 状态 | 依据 |
|---|---|---|---|---|
| 1 | 登记冻结版本、摘要与修订日志 [C13] | v1.1 版本页 `cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md` [C14]，12-05 01:21 冻结 [C15]；推送提交 62b9fd8c，12-05 01:28:17 [C16]；两个组成文件摘要 [C17][C18] | 齐 | 版本页第 1、2 节；推送报告 |
| 2 | D2 的执行及审定记录 [C19] | 方法冻结于 F1 规格 v1 [C20]，该规格不批准运行 D2 [C21]；Stage 2 定为训练后执行、7b 前完成并审定 [C09]；台账全文检索无执行或审定条目 [N02] | 缺 | 见第 3 节 A |
| 3 | 盲终拟合与无标签套用入口的版本及摘要，各系统封存终拟合物，日志只含 11.6 许可字段 [C22] | 拟合入口 v5 冻结（部署包 52553eaa，11-21 18:09）[C07]；真实启动尚待三件事 [C08]；套用入口不存在 [C06] | 部分 | CL449 报告第 9 节；冻结把关记录 |
| 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 [C23] | P_diff 的单次拟合在 CL449 入口内，随盲终拟合一起做 [N02] | 缺 | 同第 3 项 |
| 5 | 预测器 checkpoint 摘要；第三模型与 Wayformer 次要复现方案在 AutoBot 留出结果揭盲前锁定的回执；WOMD 第三种子状态 [C24] | Wayformer 计划 v1.0 随第 57 次推送冻结 [C25]；修订 02、03 与 MTR 设计页 r10 随 11-30 推送 [C26]；修订 04 随 11-30 推送 [C27]。回执文件尚未汇编；MTR 设计页是否即登记所说的“第三模型方案”、其后有无新修订，未核 [N02] | 部分 | 台账快照 |
| 6 | 启封前须补办的登记 [C28] | 非自车次要分析：已有冻结安排，是否满足启封要求在登记时就记为未核 [C29]；另有两件挂到 7b 的未裁事项可能要补登记（第 8 项） [N02] | 未定 | 见第 3 节 D |
| 7 | 冻结暴露设计及摘要，第一、二层完成及 T3 终局回执，第三层记跳过 [C30] | 冻结设计 bbafc814（11-20）[C31][C32]；修订 01 r5 已确认 [C33]；两对主分析终局已收 [C12]；tight/wide 普查与剔窗已收 [C55][C56]；7b 用的回执尚未汇编 [N02] | 暴露线自报齐，回执待汇编 | 暴露线负责会话 |
| 8 | 账本保留项目及预算 [C34] | 无定案；位移份额封存清单须并入 [C35]；留出单行前向账本与证书账本打分两件挂到 7b [C36][C37][C38] | 缺 | 见第 3 节 D |
| 9 | 11.21 四项绑定、换机处置、写入器摘要、机器标识、输入清单摘要 [C39] | 登记冻结时即记“规则已定／接口待绑定、构建未执行” [C40]；台账无后续 [N02] | 缺 | 见第 3 节 B |
| 10 | 日级带薄调用层的版本与摘要、分析代码摘要、合成数据端到端凭据 [C41] | v1.1 三项新带的调用层已有：`cl949_heldout_v1_1_scripts\exec_r2\bands.py` [C42]，调冻结的 analyze_effect [C43]；十二项目录与 θ 的调用层未找到 [N02] | 部分 | CL953 把关记录 |
| 11 | 封存次序的记录 [C44] | 运行时产生；次序由套用入口实现 [N02] | 缺 | 依赖第 3 项 |
| 12 | 7b 批准前未读、未列留出数据或结果的声明 [C45] | 批准时出具 | 批准时 | — |
| 13 | 批准记录 [C46] | 批准时出具 | 批准时 | — |

位移份额模块接入 7b 时要带的七条（两份把关记录合计），以 CL952 第 6 节与 CL953 第 4 节原文为准 [C47][C48]；其中真实权重是否过新加的权重核对未核 [C49]。这七条落在第 3 项的套用入口里。[N01]

## 3 我的决定：补齐次序与分工

### A 先做，都是只读或 PC 上的事

1. D2：先让 dev 侧结果的负责执行方回答一个只读问题：F1 规格的 D-dev 诊断是否在训练后跑过，结果和审定记录在哪。若没跑，它只用已存的 dev 车日收益向量重抽，不新读标签；算完由我审定。理由：Stage 2 与暴露设计都把它列为启封前的事 [C09][C11]，它的结果不改任何登记读法（未检出依赖也不开门） [C09]。[N01]
2. 服务器只读问题（给套用入口的执行方，与下面 B 一起）：AutoBot dev H5 是在哪台机器用写入器 651d3030 建的、那台机器现在能否用于整份重建；241 上 CL449 v5 部署是否仍与冻结包同字节。[N01]

### B 套用入口与分析代码（长杆）

3. 流程照盲终拟合入口那次：Codex 先写执行规格，跨家族复审一次，再派实现，只在合成或替身数据上演练；规格须覆盖 11.21 的四项绑定（枚举器、网格与场景配置、键序列化、独立覆盖比较器）、动作与 P_diff 打分、两种匹配、M2 供体映射、暴露标志与两档历史命中键、位移份额的标签前封存（接入 exec_r2）、合并位、封存次序，以及标签之后的全部分析与十二项带目录、θ 的调用。先写规格是因为这套代码在留出集上只跑一次，跑错不能重来。[N01]
4. 执行方：CL449 的执行方最熟冻结核心，建议由它写规格。CL449 报告与冻结记录都没写会话名，请负责人指定。[N01]

### C 盲终拟合的真实运行

5. 不等 B 完成。CL449 冻结时定下的做法是套用与分析代码的摘要在 7b 放行绑定里另行绑定 [C50]，所以拟合可以先做。真实启动前还须：与 CL286 排访问记录的先后、负责人放行 [C08]；冻结记录要随的第 58 次推送已于 11-22 完成 [C51]。这是 dev 标签访问，属 tier 3，我会先交 pre-launch-gate 的两份文件再请放行。[N01]

### D 第 8、6 项：两件挂到 7b 的事，我的建议

6. 留出集另建一份单行前向账本、并在唯一一次接标签时与正式账本一起打分。这两件负责人至今没有裁：11-28 记为“他没有裁的” [C36]，11-29 记为“到 7b 再提” [C37]，11-30 的裁定把“留出集两份账本打分”拿出、到 7b 定 [C38]。负责人 11-28 已确认位置方向性检查排在 AutoBot 留出集揭示之前 [C52]。[N01]
   - 我的决定：建。单行前向账本在封存之前、不接标签地建好；那一次接标签时两份账本一起打分，不增加访问。[N01]
   - 理由：揭示只有一次，揭示后才发现装批造成的赢家翻转就无法重做；开发集上的装批证书读法负责人 11-28 已确认 [C53]，留出集要用同一读法就需要这份账本；Wayformer 的开发集部分已经这样登记 [C38]。[N01]
   - 主要风险：多一次全量前向的机时；按开发集的吞吐推算是每颗种子几个小时量级（推断，留出集规模登记时未知）。[N02]
   - 会改变我决定的证据：若套用入口改为全部单行前向，单行前向账本就不必另建。我不选“只用开发集的证书外推到留出集”，因为留出窗口不同，证书逐窗成立，不能外推。[N01]
   - 这一条改变接标签时算的东西，须在 7b 前另立登记补充并冻结，所以它同时是第 6 项的内容。[N01]
7. 账本保留项目及预算的草案由我写：列正式账本、单行前向账本（若批准）、位移份额封存清单 [C35]、M2 供体映射与各封存件摘要。草案写完交负责人。[N01]

### E 不由我决定的

8. 暴露先于留出的次序是负责人 11-20 定的并保留 [C54]。暴露线已自报 dev 部分完成 [C55]，按现在的长杆（B），这一次序不会挡 7b（推断）。[N02]

## 4 请负责人定的（只有两件）

1. 上面第 6 条：留出集另建单行前向账本并在接标签时两份一起打分。我的决定是建（理由、风险、替代见第 3 节 D）。[N01]
2. 套用入口规格与实现由哪个执行会话做（建议 CL449 的执行方），D2 的只读问题交给谁。[N01]

## 5 读了什么、没读什么

全文读了：交接 CL962；环境说明；留出登记 v1.0 冻结件全部 343 行；v1.1 版本页与补充冻结件全文及冻结裁定记录；推送报告 CL943；盲终拟合入口 v5 冻结把关记录全文；CL449 报告第 9 节；暴露线终局复核记录全文；暴露设计冻结件第 3 节 L54–57 与第 7 节全文；CL953 把关记录全文与 CL952 第 6 节；Stage 2 冻结件 L70–75、L88、L422–442；F1 规格中含 D2 的各行与 D1/D2 裁定记录前 40 行；台账快照中含 7b、留出、盲终拟合、暴露、D2 的各条，以及 10:23 之后的在线台账各条标题和 10:18、13:35 两条全文。[N01]

没读：CL449 报告其余各节与部署包代码；暴露设计第 4–6、8–10 节；暴露线 tight/wide 复核记录除第 9 行以外的正文及其交付文件（只核了摘要和台账 13:41 那一条）[C55]；Wayformer 计划与修订、MTR 设计页正文；非自车登记正文；exec_r2 除 bands.py 与 INTERFACE.md 以外的文件。第 5、6 项的“未核”因此保留。受保护的文件夹与两个访问日志没有打开；未连服务器。[N01]

```claims
C01 | sha | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | a62e59212b00270fe17398fe28ae4ab5c2aa205af24d7ef72a715d7dd8fee68d
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C06 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 349 | contains "套用入口（To write 第 2 项）与分析代码现在还不存在"
C07 | sha | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 20e819ba2231c0f91def2ee2ccd5b46ba9d8bedad526afc7b39a52c4ec357ba6
C08 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 29 | contains "真实启动前仍需"
C09 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 74 | contains "D2 在训练后执行"
C10 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 427 | contains "D2 的执行与审定"
C11 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 224 | contains "完成并审定 Stage 2 所称的 D2"
C12 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | 16 | contains "§7 的 dev 全部工作尚未齐全"
C13 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 288 | contains "登记冻结版本、摘要与修订日志"
C14 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C15 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3 | contains "冻结于 2026-12-05 01:21"
C16 | line | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md | 5 | contains "commit 62b9fd8cc73f68fa5cbf9caf443a44bc2c66fee1 at 2026-12-05T01:28:17+08:00"
C17 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C18 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
C20 | sha | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0
C21 | line | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | 4 | contains "不批准运行 D2"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 290 | contains "盲终拟合与无标签套用入口的版本及 SHA-256"
C23 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 291 | contains "已封存的 P_diff 参数"
C24 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 292 | contains "预测器 checkpoint 摘要"
C25 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 425 | contains "Wayformer nuPlan 次要复现计划 v1.0 自此冻结"
C26 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 3223 | contains "CL786 推送已核"
C27 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 3540 | contains "CL806 推送核对"
C28 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 293 | contains "启封前须补办的登记"
C29 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 183 | contains "另行补登记"
C30 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "冻结暴露设计版本与 SHA-256"
C31 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C32 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 163 | contains "冻结件 EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md"
C33 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C34 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
C35 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C36 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2270 | contains "他没有裁的：留出集在 7b 里另加一份单行前向账本"
C37 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2926 | contains "仍欠：留出集单行前向账本到 7b 再提"
C38 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 3055 | contains "留出集两份账本打分拿出、到 7b 定"
C39 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "11.21 的录制到锚点枚举器"
C40 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "规则已定／接口待绑定、构建未执行"
C41 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 297 | contains "日级带薄调用层的版本与 SHA-256"
C42 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C43 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 60 | contains "stat.analyze_effect"
C44 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "封存次序的记录"
C45 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 299 | contains "7b 批准前未读"
C46 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 300 | contains "明载批准人"
C47 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C48 | sha | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 080369f0d5bd1fd698c65f76265559b66e57d049ee79638af67aff6535794342
C49 | line | T5\cl953_gate_cl952_delivery\GATE_CL953_CL952_DELIVERY.md | 37 | contains "开发集与留出集的真实权重"
C50 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 387 | contains "套用与分析代码的哈希在 7b 放行绑定里另行绑定"
C51 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 599 | contains "推送 58：提交 54160bba"
C52 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2050 | contains "位置方向性检查排在 AutoBot 留出集揭示之前"
C53 | sha | T5\cl716_batch_position_answers_gate\RULINGS_2026-11-28_1526_packing_certificate.md | c8c433fc22a2a1cc16d30fc51866e55675abbc38a1824c1800ce7f0d5441478f
C54 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 262 | contains "用户 18:22 确认保留次序"
C55 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 9 | contains "本项可以计为完成"
C56 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 7bde8917840e9a9ad26d7f65f6b6e23bbb793f8212ddc1566276f8f5d1580013
N01 | nocode | 现状表的范围、出处、我的决定与理由、读了什么没读什么；不是对代码行为的断言
N02 | nocode | 未找到或未核的事项与推断，来源与检索范围在句中注明
```
