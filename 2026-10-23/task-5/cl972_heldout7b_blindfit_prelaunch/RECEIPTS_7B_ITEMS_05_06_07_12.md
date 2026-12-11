# 7b 凭据第 5、6、7、12 项回执汇编（草稿第 1 版）

Tier 1 - 写错的代价是 7b 批准时绑错工件或漏核一项；恢复途径：按各行所绑原件重核。本件不放行 7b，第 12 项的声明要在批准时由负责人签。
Action: none
写于 2026-12-06 01:07，会话「留出线7b」，依据负责人 00:42 的指示 [C01] 与登记第 292、293、294、299 行的原文 [C02][C03][C04][C05]。另一条线的状态都绑那条线最新的交付、把关或推送记录；只见于台账的写明是台账所记。[N01]

## 第 5 项：checkpoint 摘要、第三模型与 Wayformer 次要复现方案的锁定回执、WOMD 第三种子状态

| 内容 | 绑定的原件 | 时间 |
|---|---|---|
| 三颗 checkpoint 摘要 | 20261006 为 84e51bcd… [C06]，20261007 为 e5faf007… [C07]，20261008 为 2fc343be… [C08]（盲终拟合入口的固定身份表）；规格第 1 节与冻结暴露设计第 208 行写的是同一个 20261006 摘要 [C09][C10] | 冻结于各自设计 |
| 第三模型为 MTR | 负责人 11-27 20:29 原话，台账快照所记 [C11] | 11-27 |
| Wayformer nuPlan 次要复现计划 v1.0 | 第 57 次推送，HEAD 277c9aaa…，计划自此冻结（台账快照所记，当时已核）[C12] | 提交时间 14:31:31（台账所记） |
| Wayformer 修订 01 | 第 60 次推送（台账所记，来源是当时的交接，本线没有打开推送报告）[C13] | 11-25 20:26 |
| Wayformer 修订 02 r8、修订 03 r10，MTR 设计页 r10 | 推送提交 ff728a31… [C14]；MTR 设计页 r10_r7 字节 [C15] | 11-30 02:48:07 |
| Wayformer 修订 04 r5 | 推送提交 ad45acda…，新克隆 6/6 相符（台账所记，当时已核）[C16] | 11-30 18:49:10 |
| MTR 复现登记 v2 签字 A（nuPlan） | 签字记录 [C17][C18] | 12-03 |
| MTR 复现登记 v2 推送：候选稿与签字 A | 提交 f21c9935…，00:27:00 提交、00:27:20 远端确认（「Wayformer 装批修订审查（4）」读数，统筹未核远端）[C19] | 12-06 00:27 |
| MTR 复现登记 v2 推送：签字 B（WOMD） | 提交 ef4f62c8…（审查（4）读数，远端未核）[C20]；推送时刻见 [C42] | 12-06 00:31:48 |
| WOMD 第三种子 | 冻结暴露设计第 245 行：负责人告知 11-20 10:45:36 完训，执行方须核结束记录 [C21] | 11-20 |

锁定先后：上表各推送都早于任何留出集读取；留出集到 7b 批准前不读 [C22]。AutoBot 的留出集结果在 7b 之后才产生，所以“在揭盲前锁定”这一条，按上表时间满足。MTR 两次推送的远端状态是审查（4）的读数，7b 汇编定稿时由执行方在新克隆上核一次。[N02]

## 第 6 项：启封前须补办的登记

- 次要的非自车分析：阶段 2 修订要求启封前另行补登记 [C23]；已冻结的非自车登记只在 dev 上做、不触碰 confirmation [C24]。留出读取不含非自车量，所以不需要补办。若负责人要在留出集上也读非自车，须另立登记。[N02]
- 单行前向账本：负责人 15:17 第 1 条，7b 之前不建，不为它另立登记补充 [C25]；读后若带端贴近判读线再建，用第 8 项保留的逐动作评分算证书 [C25]。[N02]
- 结论：启封前没有须补办的登记。Wayformer 的 WOMD 部分以后单独登记（11-21 00:49 第 3 条）[C26]，不属于 nuPlan 留出集。[N02]

## 第 7 项：暴露设计、第一二层完成与 T3 终局、第三层跳过

| 内容 | 绑定的原件 |
|---|---|
| 冻结暴露设计 | bbafc814… [C27] |
| 设计修订 01 r5 | 2d9ffe7d… [C28] |
| 训练正对照 FAIL 的裁定 r5 | 61b5f3c3… [C29] |
| 负责人对修订 r5 与裁定 r5 的确认记录 | e292b86c…，确认范围在第 25 行 [C30][C31] |
| 两对终局（第二对即 T3 追加的一对） | 终局汇总 69afbf48… [C32]；复核 d5da8c27… [C33] |
| tight/wide 普查与剔窗 | 复核记录 7bde8917…，第 9 行“本项可以计为完成” [C34] |
| 暴露线的完成记录 | 12-05 13:41:47 的补记（台账快照所记）[C35] |
| 逐项对上（七编号、26 车日、3 个未认证日、已知城市敏感性、第三层跳过） | CL967 核对记录 8f8c0229…，Claude Science 从终局汇总与逐车日表计算 [C36] |
| 第三层记跳过 | 冻结设计第 57 行 [C37] |

第 7 项状态：回执齐。论文怎么写暴露结果，负责人已定不在本线 [C38]，本回执不写读法。[N02]

## 第 12 项：7b 批准前未读、未列 confirmation 数据或结果的声明（批准时签）

声明草稿：自留出第二轮登记冻结至 7b 批准，本线及本线派发的执行会话没有读取、列出 confirmation 数据或结果，有一处例外如下。2026-12-05，「留出H5前提」的一次只读目录遍历在 243 的 10-22 试跑缓存 `data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制目录名，没有打开其中任何文件，名字的归属没有查 [C39][C40]。原始输出原样保留，任何会话不再打开该文件第 317 至 361 行 [C41]。7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字 [C40]。[N02]

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\OWNER_INSTRUCTION_2026-12-06_0042_EXCERPT.txt | 66d2ce7efc2154912b12454856b8e9ba8d75b5bf305c898085f96b1870007685
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 292 | contains "在 AutoBot 的 confirmation 结果揭盲前锁定的回执"
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 293 | contains "启封前须补办的登记"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 294 | contains "第一、二层完成及 T3 终局回执"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 299 | contains "7b 批准前未读、未列 confirmation 数据或结果的声明"
C06 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 22 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 27 | contains "e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645"
C08 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 32 | contains "2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381"
C09 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 11 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C10 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 208 | contains "84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70"
C11 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 1698 | contains "AutoBot、Wayformer、MTR 在 nuPlan 和 WOMD 上都训"
C12 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 425 | contains "Wayformer nuPlan 次要复现计划 v1.0 自此冻结"
C13 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 1592 | contains "Wayformer 计划修订 01（R4 并列置换对照、S3/S4）11-25 20:26 推送 60"
C14 | line | T5\cl786_push_amendments_02_03_mtr\REPORT_CL786_PUSH.md | 28 | contains "ff728a31b4eb5a93b7e6868827708f7447ee69b7"
C15 | sha | T5\cl786_push_amendments_02_03_mtr\staging\push_cl786_2026-11-30\mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | e14decb1144a8547196afdfe2f729b92a7e9120b3f6436adfd2a820e1c2de24a
C16 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 3540 | contains "提交 ad45acda…（18:49:10）"
C17 | sha | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 52a2caa2770be117925fd28730f5219f57bf379c5bcc386b801bd0bade151258
C18 | line | T5\cl858_handoff_wayformer_review_4\nuplan_142_short\posttraining_consult\signatures_v2\SIGNATURE_A_NUPLAN.md | 8 | contains "The owner signs nuPlan §8.6"
C19 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5524 | contains "提交 f21c99350255f7a7787eb1fe9e5cd2c6b70f751b，00:27:00 提交、00:27:20 远端确认"
C20 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5532 | contains "MTR 登记 v2 签字 B 补推（ef4f62c8…）"
C21 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 245 | contains "2026-11-20 10:45:36（UTC+08:00）** 完训；执行方仍须核结束记录"
C22 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "7b 获批前不读取、不列出"
C23 | line | T5\cl134_registration_amendment\REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md | 428 | contains "启封前另行补登记"
C24 | line | T5\cl225_nonego_feasibility\NONEGO_ORACLE_REGISTRATION_v1_0_FROZEN.md | 11 | contains "不触碰 confirmation 或 sealed，只在 dev 上做"
C25 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 3 | contains "单行前向账本：7b 之前不建，不进关键路径，也不为它另立登记补充"
C26 | line | T5\cl448_rulings_o4_reader_supplement_blind_fit\RULINGS_2026-11-21_0049_o4_and_womd_module.md | 24 | contains "WOMD 以后单独登记"
C27 | sha | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | bbafc8140b17fb7e997c0bfdaf571cfe43a2966f5f7ca5d9bcf8aea986a0b16e
C28 | sha | T5\cl844_cl417_design_amendment_01\AMENDMENT_01_EXPOSURE_DESIGN_DRAFT_r5.md | 2d9ffe7decfd111ba68bfd0476f7bfdda2060e9c0d1c27415ffeb4d5273d2a3d
C29 | sha | T5\cl826_cl417_pc_train_scoring\RULING_DRAFT_CL826_PC_FAIL_r5.md | 61b5f3c3540c6a5b46dd0e2b9c3abb4b69f829db645c2ef16f89ac3813f247ea
C30 | sha | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C31 | line | T5\cl857_cl417_handoff_session_2\gate_cl844\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | 25 | contains "确认范围：S3 纳入"
C32 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\terminal_report.json | 69afbf4895a37d86a949f6f3d750446ef2e2052b181b0a77a7ab1ebbebd5641a
C33 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
C34 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 9 | contains "本项可以计为完成"
C35 | line | T5\cl963_heldout7b_status_table\LEDGER_SNAPSHOT_20261205_1404.txt | 5030 | contains "CL417 tight/wide 结果补记"
C36 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
C37 | line | T5\cl410_rulings_1539_freeze_exposure\EXPOSURE_TEST_DESIGN_v1_0_FROZEN.md | 57 | contains "记定第三层为“跳过：可选层未启用”"
C38 | ruling | T5\cl964_heldout7b_rulings_1517\OWNER_MESSAGE_2026-12-05_1517.txt | 4 | contains "不出修订，不在你这条线"
C39 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 9 | contains "第 2 轮的目录遍历在 `data/cache/gate_s_pilot_v0_1/published` 下打印了 20 个录制名"
C40 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 11 | contains "7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字"
C41 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 10 | contains "任何会话都不再打开该文件第 317 至 361 行"
C42 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5536 | contains "签字 B 推送 00:31:48"
N01 | nocode | 汇编的范围与绑定规则
N02 | nocode | 各项的结论与声明草稿；依据在句中所绑原件
```
