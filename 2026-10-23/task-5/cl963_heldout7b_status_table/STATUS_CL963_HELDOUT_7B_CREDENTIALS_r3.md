# nuPlan 留出录制第二轮：7b 凭据现状表与补齐次序 r3（会话「留出线7b」）

Tier 1 - 写错的代价是负责人按不准的现状定次序与分工；恢复途径是按第 3 节核对表所列原件重核。本件不放行任何运行、访问、派发、封存或 7b 批准。
Action: none
写于 2026-12-05 14:07，会话「留出线7b」，依据统筹交接 [C01]。技能与工具按环境说明 [C02]，提交检查用 v6。[N01]

本件替换同目录的 r2（STATUS_CL963_HELDOUT_7B_CREDENTIALS_r2.md），r2 已交负责人。负责人要求把 r2 列为“未核”“未读”的各项先核完；本版据此补核了第 2、3、5、6、9、10 项，结论有三处改变，见第 1 节。[N01]

## 0 这件事为哪句话服务

论文主句：留出录制上冻结的 N6 相对冻结校准的观测收益，以及 S 相对 N6 的增量 [C03]。7b 获批前不读取、不列出留出数据或结果 [C04]；7b 的批准须核 13 项凭据 [C05]。[N01]

## 1 结论，以及相对 r2 改了什么

13 项里齐的是第 1 项；第 12、13 项只能在批准时出具；第 7 项暴露线自报齐、回执待汇编；其余 9 项缺或部分缺。离 7b 最远的仍是三件事。[N01]

- 无标签套用入口：规格已经有，缺的是实现。盲终拟合规格 v0.2 的第 6 节把它写成了详细规格，“To write”第 2 项就是它 [C06]；CL449 的代码只做拟合，worker.py 第 328 行写明首轮参照由套用入口另行绑定 [C07]。r2 说“先写规格”，说错了；应当是给 v0.2 第 6 节补上之后新增的要求，再派实现。[N01]
- 盲终拟合真实运行：入口代码 11-21 冻结 [C08]。当时列的前置之一“与 CL286 排访问日志的先后”已经不存在，CL286 线 12-03 结项 [C09]；现在要做的是与仍在写 dev 访问日志的线对齐写入次序（规格第 7 节的做法）[C10]，再交 pre-launch-gate 两份文件请放行。[N01]
- D2（dev 依赖诊断）：负责人 10-31 10:20 已定它“必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字” [C11]。台账全文与研究日志全文都没有完成或审定的记录 [N02]。[N01]

r2 之后改变的另两处：第 5 项里 MTR 复现登记 v2 负责人 12-03 已签 nuPlan 部分 [C12][C13]，但本机登记仓库里没有它，见第 2 节第 5 行；第 6 项的非自车登记冻结件只在 dev 上做、明写不触碰 confirmation [C14]。[N01]

## 2 13 项现状表

| 项 | 登记要求（v1.0 第 11.14 节） | 现有工件与依据 | 状态 |
|---|---|---|---|
| 1 | 登记冻结版本、摘要与修订日志 [C15] | v1.1 版本页冻结于 12-05 01:21 [C16]，推送提交 62b9fd8c [C17] | 齐 |
| 2 | D2 的执行及审定记录 [C18] | 方法冻结在 F1 规格 v1 [C19]；负责人要求完成、绑定证据并签字 [C11]；未见执行记录 [N02] | 缺 |
| 3 | 盲终拟合与无标签套用入口的版本及摘要，封存终拟合物，日志只含 11.6 许可字段 [C20] | 拟合入口 v5 冻结 [C08]；套用入口有规格无实现 [C06][C07]；真实拟合未做 [N02] | 部分 |
| 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 [C21] | P_diff 单次拟合在拟合入口内，随第 3 项一起做 [C22] | 缺 |
| 5 | checkpoint 摘要；第三模型与 Wayformer 次要复现方案锁定回执；WOMD 第三种子状态 [C23] | 三颗 checkpoint 摘要在规格与暴露设计两处一致 [C24][C25]；Wayformer 计划 v1.0 及修订 01–04 均已推送 [C26][C27][C28]；第三模型是 MTR，负责人 11-27 20:29 定 [C29]；MTR 设计页 r10 已签已推送 [C30]；MTR 复现登记 v2 的 nuPlan 部分 12-03 已签 [C12][C13]，本机登记仓库与它最后取回的 origin/main 里没有这份文件 [C31]（远端从本机连不上，未核）；WOMD 第三种子 11-20 完训，据负责人告知，写在暴露设计里 [C32] | 部分，回执待汇编 |
| 6 | 启封前须补办的登记 [C33] | Stage 2 要求次要非自车分析启封前另行补登记 [C34]；冻结的非自车登记只在 dev 上做 [C14]；第 8 项的单行前向账本若批准，须另立登记补充 [N02] | 未定 |
| 7 | 冻结暴露设计及摘要，两层终局与 T3 终局回执，第三层跳过 [C35] | 冻结设计 bbafc814 [C36]；两对主分析终局已收 [C37]；tight/wide 已收 [C38]；暴露线 13:41 记 dev 缺项已补齐 [C39] | 暴露线自报齐，回执待汇编 |
| 8 | 账本保留项目及预算 [C40] | 无定案；位移份额封存清单须并入 [C41]；单行前向账本与证书账本打分挂到 7b 未裁 [C42][C43][C44] | 缺 |
| 9 | 11.21 四项绑定、换机处置、写入器摘要、机器标识、输入清单摘要 [C45] | 冻结时即记“接口待绑定、构建未执行” [C46]；规格把它列为未决 O5 [C47]；dev H5 登记在 241 [C48] | 缺 |
| 10 | 日级带薄调用层、分析代码摘要、合成数据端到端凭据 [C49] | v1.1 三项新带的调用层已有 [C50]；位移份额标签后核对第 4 项要用十二项目录已验证的签名与索引束 [C51]，十二项目录与 θ 的调用层未找到 [N02] | 部分 |
| 11 | 封存次序的记录 [C52] | 由套用入口在运行时产生 [N02] | 缺 |
| 12 | 未读、未列声明 [C53] | 批准时出具 | 批准时 |
| 13 | 批准记录 [C54] | 批准时出具 | 批准时 |

## 3 我的决定：补齐次序与分工

**A 先做（只读或 PC 上）**

1. D2：给负责 dev 结果的执行方一个只读问题：F1 规格的 D-dev 诊断在训练后是否跑过、结果在哪。没跑就按 F1 规格用已存的 dev 车日收益向量重抽，不新读标签，结果交负责人签字 [C11]。[N01]
2. 服务器只读问题（与 B 同一份派发）：241 上 /mnt/evo 能否容下留出的整份 H5 重建；241 上 CL449 v5 部署是否仍与冻结包同字节。dev H5 登记在 241 [C48]，登记优先用 dev 构建机 [C55]。[N01]

**B 套用入口与分析代码（长杆）**

3. 以规格 v0.2 第 6 节为底 [C06]，补一份规格补充，只写 v0.2 之后新增的要求：v1.1 的标签前封存与合并位接入 exec_r2 [C41]；十二项目录与 θ 的调用层 [C49][C51]；O5 的四项绑定 [C47]；单行前向账本（若批准）。补充交跨家族复审一次，然后派实现，只在合成或替身数据上演练。[N01]
4. 执行方：CL449 的执行方写过拟合入口、熟悉冻结核心，建议由它做；报告与冻结记录都没写会话名，请负责人指定。[N01]

**C 盲终拟合真实运行**

5. 不等 B。拟合入口冻结时已定套用与分析代码的摘要在 7b 放行绑定里另行绑定 [C56]。剩下的是访问日志的写入次序与负责人放行；我先交 pre-launch-gate 两份文件。[N01]

**D 第 8、6 项**

6. 留出集另建单行前向账本、在那一次接标签时与正式账本一起打分：我的决定是建，理由、风险与替代同 r2 第 3 节 D（未变）。负责人确认过位置方向性检查排在留出揭示之前 [C57]，开发集证书读法也已确认 [C58]。批准后须在 7b 前另立登记补充，这同时是第 6 项。[N01]
7. 第 6 项里的非自车：冻结登记只在 dev 上做 [C14]，留出读取不含非自车量。我把它按“已于启封前登记、范围限 dev”写进第 6 项回执，不另补登记；若负责人要留出集也读非自车，须另立登记。[N01]
8. 账本保留项目及预算的草案由我写。[N01]

**E 不归本线的**

9. MTR 复现登记 v2 的推送与时间戳归 MTR 线的会话。7b 要它的锁定回执，而 AutoBot 留出揭示前须锁定 [C23]；我建议那条线在 7b 前把它推送。[N01]
10. 暴露先于留出的次序是负责人定的 [C59]；暴露线已自报完成 [C39]。[N01]

## 4 请负责人定的

1. 留出集单行前向账本：建不建（我的决定是建）。[N01]
2. 套用入口规格补充与实现、D2 只读问题，各交哪个执行会话。[N01]

## 5 读了什么、没读什么

本轮补读（全文）：CL449 报告全文；盲终拟合规格 v0.2 的第 1、6、7 节与“To write”“Open”；暴露设计第 4、5.7、5.8、6、8、9、10 节；tight/wide 复核记录全文；MTR 设计页 r10_r7 的第 1–2 节与 8.1、8.6–8.9 节及签字记录；MTR 复现登记 v2 的节目录与签字 A；非自车登记冻结件的第 0、9 节；Stage 2 冻结件的待定清单；D2 的 10-31 10:20 裁定原件；exec_r2 的接口说明与三份生产文件的函数目录；台账 13:50 之后（无新条目）；研究日志中含 D2 的各行。[N01]

仍没读：CL449 冻结核心与 cl449 包内代码正文（只核了包清单和 worker.py 第 328 行一带 [C07]）；暴露设计第 5.1–5.6 节；MTR 设计页其余各节；MTR 复现登记 v2 正文；Wayformer 计划与各修订正文；非自车登记其余各节。第 5 项回执汇编时要读 Wayformer 计划与 MTR 登记里锁定条款的原文。受保护的文件夹与两个访问日志没有打开，未连服务器。[N01]

```claims
C01 | sha | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | a62e59212b00270fe17398fe28ae4ab5c2aa205af24d7ef72a715d7dd8fee68d
C02 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 72 | contains "主终点为 N6 − C-med"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C06 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 157 | contains "A hash-bound apply worker with no truth capability"
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\worker.py | 328 | contains "bound separately by the label-free apply entry"
C08 | sha | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 20e819ba2231c0f91def2ee2ccd5b46ba9d8bedad526afc7b39a52c4ec357ba6
C09 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 4302 | contains "当前结项范围：本会话CL286修订12至正式结果接纳的已授权任务完成"
C10 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 116 | contains "DEV_TRUTH_ACCESS_LOG.md"
C11 | line | T5\cl93_registration_fill\RULINGS_2026-10-31_1020_C11_C12_C14.md | 11 | contains "必须在 7b 放行及 confirmation 开放前完成并绑定证据、签字"
C12 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C13 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "The owner signs nuPlan §8.6"
C14 | line | T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md | 11 | contains "不触碰 confirmation 或 sealed"
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 288 | contains "登记冻结版本、摘要与修订日志"
C16 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3 | contains "冻结于 2026-12-05 01:21"
C17 | line | T5\cl943_keyan2_heldout_v1_1_freeze\REPORT_CL943_PUSH.md | 5 | contains "commit 62b9fd8cc73f68fa5cbf9caf443a44bc2c66fee1"
C18 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 289 | contains "dev 依赖诊断 D2 的执行及审定记录"
C19 | sha | T5\plan_2026-10-31_first_training\F1_SPEC_v1.md | ece4f5c3ad3d80915e44f498bada5e1872fc3b500ce5ebddb3e7ffaef61fd9e0
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 290 | contains "盲终拟合与无标签套用入口的版本及 SHA-256"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 291 | contains "已封存的 P_diff 参数"
C22 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 156 | contains "§5 single fit"
C23 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 292 | contains "在 AutoBot 的 confirmation 结果揭盲前锁定的回执"
C24 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 11 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C25 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 208 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C26 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 425 | contains "Wayformer nuPlan 次要复现计划 v1.0 自此冻结"
C27 | line | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 28 | contains "ff728a31b4eb5a93b7e6868827708f7447ee69b7"
C28 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 3540 | contains "修订 04 登记完成"
C29 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 1698 | contains "AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训"
C30 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C31 | line | T5\cl963_heldout7b_status_table\GIT_LOG_REGISTRATION_REPO_20261205.txt | 7 | contains "0"
C32 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 245 | contains "2026-11-20 10:45:36"
C33 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 293 | contains "启封前须补办的登记"
C34 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 428 | contains "启封前另行补登记"
C35 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "冻结暴露设计版本与 SHA-256"
C36 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C37 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | 16 | contains "§7 的 dev 全部工作尚未齐全"
C38 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 9 | contains "本项可以计为完成"
C39 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 5030 | contains "CL417 tight/wide 结果补记"
C40 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 295 | contains "账本保留项目及预算"
C41 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C42 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2270 | contains "他没有裁的：留出集在 7b 里另加一份单行前向账本"
C43 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2926 | contains "仍欠：留出集单行前向账本到 7b 再提"
C44 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 3055 | contains "留出集两份账本打分拿出、到 7b 定"
C45 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 296 | contains "11.21 的录制到锚点枚举器"
C46 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 187 | contains "规则已定／接口待绑定、构建未执行"
C47 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 167 | contains "Complete the 7b-specific build/apply bindings"
C48 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 20 | contains "Registered dev H5"
C49 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 297 | contains "日级带薄调用层的版本与 SHA-256"
C50 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C51 | line | T5\cl949_heldout_v1_1_scripts\exec_r2\INTERFACE.md | 10 | contains "原目录已验证的"
C52 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "封存次序的记录"
C53 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 299 | contains "7b 批准前未读"
C54 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 300 | contains "明载批准人"
C55 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "优先 dev 构建机"
C56 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 387 | contains "套用与分析代码的哈希在 7b 放行绑定里另行绑定"
C57 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 2050 | contains "位置方向性检查排在 AutoBot 留出集揭示之前"
C58 | sha | T5\cl716_batch_position_answers_gate\RULINGS_2026-11-28_1526_packing_certificate.md | c8c433fc22a2a1cc16d30fc51866e55675abbc38a1824c1800ce7f0d5441478f
C59 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 262 | contains "用户 18:22 确认保留次序"
N01 | nocode | 现状表的范围、出处、我的决定与理由、读了什么没读什么；不是对代码行为的断言
N02 | nocode | 未找到或未核的事项与推断，检索范围在句中或第 5 节注明
```
