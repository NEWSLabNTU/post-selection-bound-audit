# 7b 凭据 13 项现状表（2026-12-06），附补充 02 交付的验收

Tier 1 - 写错的代价是 7b 批准时漏核或错核一项凭据；恢复途径是按本表所列原件重核。本表不放行 7b，也不放行任何留出输入。[N01]
Action: none
写于 2026-12-06 00:31，会话「留出线7b」。凭据清单原文在登记第 286 至 300 行 [C01]。状态分三种：齐（原件在，已把关）、部分（原件在，缺的内容另列）、缺（还没有原件）。[N01]

## 0 补充 02 交付的验收

- 交付 [C02]，回执 PASS [C03]。[N01]
- 原始输出 #5970 [C04]：3 段录制在上限前的合格锚点数为 15、167、80；167 与 80 两段触发上限，各抽 20 个，与 dev 清单逐个同序，遗漏、多余、重复都是 0 [C05][C06]。上限前恰好 20 的对照，判为没覆盖抽点公式，与期望一致 [C07]。[N01]
- 验收通过。抽点公式已被正对照覆盖，不需要补跑录制。[N02]

## 1 现状

| 项 | 内容（登记原文简述） | 状态 | 绑定的原件或缺口 [N01] |
|---|---|---|---|
| 1 | 登记冻结版本、摘要与修订日志 | 齐 | v1.0 冻结件 [C08]；v1.1 版本页 [C09]；v1.1 位移份额补充 [C10] [N01] |
| 2 | D2 的执行及审定记录 | 齐 | 把关记录 [C11]；负责人 12-05 18:12 签字 [C12] [N01] |
| 3 | 盲终拟合与无标签套用入口的版本与摘要、封存终拟合物、运行日志、各臂门槛 | 部分 | 入口代码 v5 冻结记在台账快照第 459 行 [C13]；套用入口第一、二阶段已验收 [C14][C15]。缺：真实盲终拟合没有运行，封存物与运行日志都还没有。下一步写 WALK、EVIDENCE 与设计页，等 Wayformer 06 登记打分关闭开发集访问日志后再请负责人签 [C16] [N01] |
| 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 | 缺 | P_diff 单次拟合属于盲终拟合规格第 5 节 [C17]，随第 3 项的真实运行产生 [N01] |
| 5 | 预测器 checkpoint 摘要、第三模型与 Wayformer 复现方案的锁定回执、WOMD 第三种子状态 | 缺 | 还没汇编；在次序的最后一步做 [C16] [N01] |
| 6 | 启封前须补办的登记 | 缺 | 还没清点 [N02] |
| 7 | 暴露设计版本与摘要、第一二层完成及 T3 终局回执 | 缺 | 还没汇编；暴露线的终局记录见 [C18]，那条线的普查与剔窗结果仍待交付 [C19]；在次序的最后一步做 [C16] [N01] |
| 8 | 账本保留项目及预算 | 缺 | 草稿排在第 3 项文件之后 [C16] [N01] |
| 9 | 四项绑定、换机 dev 子集与字节处置、写入器摘要、机器标识、输入清单摘要 | 部分 | 第 9 项第 4 版 [C20]。缺：输入清单摘要，7b 批准后由封存切分清单给出 [N01] |
| 10 | 日级带薄调用层版本与摘要、分析代码摘要、合成端到端凭据 | 齐 | CL965 第二阶段 [C14][C21]；位移份额模块 [C22][C23] [N01] |
| 11 | 封存次序的记录 | 缺 | 真实运行时才产生；次序已写进套用入口与第 9 项的删除时点 [C20] [N01] |
| 12 | 7b 批准前未读、未列 confirmation 数据或结果的声明 | 缺 | 待写。须写进的一件事：一次只读目录遍历打印过 10-22 试跑缓存下的 20 个录制目录名 [C24] [N01] |
| 13 | 载明批准人、时间及摘要集合的批准记录 | 缺 | 7b 批准时产生 [N01] |

## 2 次序（照统筹 00:22 的安排）

13 项现状表（本件）→ 第 3 项的 WALK、EVIDENCE 与设计页 → 第 8 项草稿 → 汇编第 5、7 项 [C16]。第 6、12 项本表新列为缺，我放在第 8 项之后，与第 5、7 项一起做。[N02]

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C02 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md | 28cf153db5b5b92887ec62e9c2761bcd82453e520ae7f08320d5f2418c7bcac2
C03 | output | T5\cl965_heldout7b_apply_entry\exec2\CLAIMS_REPORT_CL965_STAGE2_CAP_CHECK_2.txt | regex ^RESULT: PASS$ | exactly 1
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | bbfb82a4dbf7648c4a268c38ce7cb7d0004e35ddf73e12fd8d7ec64c55d229a0
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex before_cap.: 167, .expected_selected.: 20, .recording_index.: 43 | exactly 1
C06 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex cap_coverage.: true.*ordered_equal.: true | exactly 2
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\5970_10.4.42.243\stdout.txt | regex control_before_cap.: 20, .expected_coverage.: false, .observed_coverage.: false | exactly 1
C08 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C09 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C10 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C11 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
C12 | line | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1812.txt | 7 | contains "负责人：签字"
C13 | line | T5\cl954_keyan2_handoff_error_architecture\LEDGER_SNAPSHOT_20261205_1023.txt | 459 | contains "CL449 v5 代码冻结"
C14 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C15 | line | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE1_DELIVERY.md | 1 | contains "把关记录 CL965 第一阶段交付"
C16 | sha | T5\cl971_keyan3_check_cl965_stage2\CHECK_CL971_CL965_STAGE2.md | 2364517f2a5dcb3e90a8c5b99f8b2f95988dda90f48beb28ee69db8ba5fbc276
C17 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 83 | contains "## 5. P_diff"
C18 | sha | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\review_01\REVIEW_CL417_TWO_PAIR_TERMINAL.md | d5da8c27a990557f31fdb560b08591906caf490706f30e4bd87ccaf4210e9b6d
C19 | line | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | 104 | contains "tight/wide 普查及剔窗结果仍待交付"
C20 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
C21 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C22 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C23 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
C24 | line | T5\cl968_heldout7b_cl965_supp01\SUPPLEMENT_01_CL968_H5_PRECHECK.md | 11 | contains "记入 7b 凭据第 12 项的声明"
N01 | nocode | 现状与绑定的原件
N02 | nocode | 我的安排
```
