# 7b 凭据 13 项现状表（2026-12-06，第 2 版）

Tier 1 - 写错的代价是 7b 批准时漏核或错核一项凭据；恢复途径是按本表所列原件重核。本表不放行 7b，也不放行任何留出输入。[N01]
Action: none
写于 2026-12-06 01:07，会话「留出线7b」。本版替换 `T5\cl968_heldout7b_cl965_supp01\STATUS_7B_CREDENTIALS_20261206.md`（第 1 版，已交，不改）[C01]。凭据清单原文在登记第 286 至 300 行 [C02]。状态：齐（原件在，已把关）、部分（原件在，缺的内容另列）、缺（还没有原件）、批准时（批准时出具）。[N01]

## 0 相对第 1 版改了什么

- 第 7 项改正：第 1 版写“缺”，绑的是交接文件第 104 行“tight/wide 普查及剔窗结果仍待交付”的旧状态 [C03]；那条线 12-05 13:41 已交付，复核记录第 9 行写“本项可以计为完成” [C04]。我的错：写另一条线的状态，没有绑那条线最新的交付或把关记录（已有规则覆盖，TALLY +1）。本版第 7 项回执已汇编，状态为齐。[N01]
- 第 3、5、6、8、12 项按今天交的文件更新，见下表。[N01]

## 1 现状

| 项 | 内容（登记原文简述） | 状态 | 绑定的原件或缺口 [N01] |
|---|---|---|---|
| 1 | 登记冻结版本、摘要与修订日志 | 齐 | v1.0 冻结件 [C05]；v1.1 版本页 [C06]；v1.1 位移份额补充 [C07] [N01] |
| 2 | D2 的执行及审定记录 | 齐 | 把关记录 [C08]；负责人 12-05 18:12 签字 [C09] [N01] |
| 3 | 盲终拟合与无标签套用入口的版本与摘要、封存终拟合物、运行日志 | 部分 | 入口 v5 冻结 [C10]；套用入口两阶段已验收 [C11][C12]；真实运行的设计页、WALK、EVIDENCE 与未签放行单已写 [C13][C14][C15][C16]。缺：真实运行，须等 Wayformer 06 登记打分关闭开发集访问日志 [C17] [N01] |
| 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 | 缺 | 随第 3 项真实运行产生；声明依据见 EVIDENCE [C15] [N01] |
| 5 | checkpoint 摘要、第三模型与 Wayformer 复现方案的锁定回执、WOMD 第三种子状态 | 部分 | 回执已汇编 [C18]。缺：MTR 复现登记 v2 两次推送的远端状态是审查（4）读数，7b 定稿时由执行方在新克隆上核 [N01] |
| 6 | 启封前须补办的登记 | 齐 | 回执已汇编：没有须补办的登记 [C18] [N01] |
| 7 | 暴露设计版本与摘要、第一二层完成及 T3 终局回执 | 齐 | 回执已汇编 [C18]；tight/wide 复核 [C04]；CL967 [C19] [N01] |
| 8 | 账本保留项目及预算 | 部分 | 草稿第 1 版 [C20]。缺：几项大小 7b 时实测，定稿在 7b [N01] |
| 9 | 四项绑定、换机处置、写入器摘要、机器标识、输入清单摘要 | 部分 | 第 9 项第 4 版 [C21]。缺：输入清单摘要，7b 批准后给出 [N01] |
| 10 | 日级带薄调用层版本与摘要、分析代码摘要、合成端到端凭据 | 齐 | CL965 第二阶段 [C11]；位移份额模块 [C22][C23] [N01] |
| 11 | 封存次序的记录 | 缺 | 真实运行时产生 [N01] |
| 12 | 7b 批准前未读、未列 confirmation 数据或结果的声明 | 批准时 | 声明草稿已写，含 10-22 试跑缓存下 20 个录制目录名被打印一次的披露 [C18] [N01] |
| 13 | 载明批准人、时间及摘要集合的批准记录 | 批准时 | 7b 批准时产生 [N01] |

计数：齐 5 项（第 1、2、6、7、10 项）；部分 4 项（第 3、5、8、9 项）；缺 2 项（第 4、11 项）；批准时 2 项（第 12、13 项）。[N01]

## 2 下一步

统筹核本包一次 → 盲终拟合三份文件与放行单进跨家族终审 → 等 Wayformer 06 关闭开发集访问日志 → 执行方做 WALK 的 W0–W2，填放行单占位 → 负责人签 → 真实运行。[N02]

```claims
C01 | sha | T5\cl968_heldout7b_cl965_supp01\STATUS_7B_CREDENTIALS_20261206.md | 684d09b069d7f2c17ea06ce2cf541c8a04b97e425c23a157fd16e54ec40a9b4c
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C03 | line | T5\cl962_keyan2_handoff_heldout_7b_line\HANDOFF_CL962_HELDOUT_7B_LINE.md | 104 | contains "tight/wide 普查及剔窗结果仍待交付"
C04 | line | T5\cl417_exposure_retraining\second_pair_20261008\terminal_analysis_handoff\tight_wide_continuation\review_results\REVIEW_TIGHT_WIDE_RESULTS.md | 9 | contains "本项可以计为完成"
C05 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C06 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C07 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C08 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
C09 | line | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1812.txt | 7 | contains "负责人：签字"
C10 | sha | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 20e819ba2231c0f91def2ee2ccd5b46ba9d8bedad526afc7b39a52c4ec357ba6
C11 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C12 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE1_DELIVERY.md | b8c15c113e69f8a02e35547d76d0b528773feca235b2ab8154d704d7c9a98583
C13 | sha | T5\cl972_heldout7b_blindfit_prelaunch\DESIGN_BLINDFIT_REAL_20261206.md | 0f4a1d8e535e8475cca14ef21c0940bf95a9d33c8e85c83c5e8d05705bc26ae2
C14 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C15 | sha | T5\cl972_heldout7b_blindfit_prelaunch\EVIDENCE_BLINDFIT_REAL_20261206.md | 56d9d2408c9276d1b62ef32737545316e34130d0e47d38db2f0353146c386642
C16 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_UNSIGNED.md | 2be68458a108569f45f66610d9dfcc573b8ab7b9c1b38f5872676cdd3ac34e01
C17 | line | T5\cl972_heldout7b_blindfit_prelaunch\LEDGER_SNAPSHOT_20261206_0054.txt | 5485 | contains "Wayformer 06 登记打分已发"
C18 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C19 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
C20 | sha | T5\cl972_heldout7b_blindfit_prelaunch\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md | 863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7
C21 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
C22 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C23 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
N01 | nocode | 现状、绑定的原件与我的错
N02 | nocode | 我的安排
```
