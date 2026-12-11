# 7b 凭据 13 项现状表（2026-12-06，第 3 版，即 7b 批准包目录）

Tier 3 - 写错的代价是 7b 批准时漏核或错核一项凭据；恢复途径是按本表所列原件重核。本表不放行 7b，也不放行任何留出输入。
Action: none
写于 2026-12-06 22:08，会话「留出线7b」。本版替换第 2 版 [C01]（已交，不改）。凭据清单原文在登记第 286 至 300 行 [C02]。状态：齐（原件在，已把关）、部分、批准时（批准时出具）、批准后（登记安排在批准之后产生）。[N01]

## 0 相对第 2 版改了什么

- 第 3、4、11 项：盲终拟合真实运行三个系统都 SUCCESS [C03]，封存摘要已推送 [C04]，凭据已汇编 [C05]。[N01]
- 第 5 项：MTR 两次推送已在新克隆上核 [C05]；GitHub 收到时刻负责人裁定不需要，记提交时刻 [C06]。[N01]
- 第 8 项：大小已按 12-06 实测定稿 [C07]。[N01]
- 第 13 项：批准记录草稿已写，与本表同目录（`APPROVAL_RECORD_7B_DRAFT.md`），由草稿绑定本表。[N01]

## 1 现状

| 项 | 内容（登记原文简述） | 状态 | 绑定的原件 |
|---|---|---|---|
| 1 | 登记冻结版本、摘要与修订日志 | 齐 | v1.0 冻结件 [C09]；v1.1 版本页 [C10]；v1.1 位移份额补充 [C11] |
| 2 | D2 的执行及审定记录 | 齐 | 把关记录 [C12]；负责人 12-05 18:12 签字 [C13] |
| 3 | 两个入口的版本与摘要、两套 α、封存终拟合物、运行日志与门槛核对 | 齐 | 凭据汇编第 3 项 [C05]；CL984 把关 [C03]；CL995 把关 [C04] |
| 4 | 已封存的 P_diff 参数及未读其 dev 输出的声明 | 齐 | 凭据汇编第 4 项 [C05] |
| 5 | checkpoint 摘要、第三模型与 Wayformer 复现方案的锁定回执、WOMD 第三种子状态 | 齐 | 回执汇编 [C14]；MTR 两次推送的新克隆核对见凭据汇编第 5 项 [C05] |
| 6 | 启封前须补办的登记 | 齐 | 没有须补办的登记 [C14] |
| 7 | 暴露设计版本与摘要、第一二层完成及 T3 终局回执 | 齐 | 回执汇编 [C14]；CL967 [C15] |
| 8 | 账本保留项目及预算 | 齐 | 定稿 [C07] |
| 9 | 四项绑定、换机处置、写入器摘要、机器标识、输入清单摘要 | 部分 | 第 4 版 [C16]；输入清单摘要在批准后的受保护构建里产生，随第 11 项记录追加 |
| 10 | 日级带薄调用层版本与摘要、分析代码摘要、合成端到端凭据 | 齐 | CL965 第二阶段 [C17]；位移份额模块 [C18][C19] |
| 11 | 封存次序的记录 | 批准时出具前段；批准后追加 | 凭据汇编第 11 项 [C05] |
| 12 | 7b 批准前未读、未列 confirmation 数据或结果的声明 | 批准时 | 声明草稿在回执汇编里 [C14] |
| 13 | 载明批准人、时间及摘要集合的批准记录 | 批准时 | 草稿与本表同目录，草稿绑定本表 [N01] |

计数：齐 10 项（第 1 至 8、10 项）；部分 1 项（第 9 项）；第 11 项批准时只有前段；批准时出具 2 项（第 12、13 项）。[N01]

## 2 下一步

GPT 侧跨家族终审本包 → 我处理必须改的项 → 负责人签批准记录与第 12 项声明。[N02]

```claims
C01 | sha | T5\cl972_heldout7b_blindfit_prelaunch\STATUS_7B_CREDENTIALS_20261206_v2.md | 48aebfb865619f7a81769bc49612bbcf4476b56ed77744ef222884c3c4bec92d
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 286 | contains "以下为 7b 应核凭据"
C03 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
C04 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C05 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
C06 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2202.txt | 2 | contains "也没必要知道具体的推送时刻"
C07 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
C09 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C10 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C11 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C12 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
C13 | line | T5\cl966_heldout7b_d2_dev_dependence\OWNER_MESSAGE_2026-12-05_1812.txt | 7 | contains "负责人：签字"
C14 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C15 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
C16 | sha | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 0b390e7336114fe2d9a98049574697c580c3a11e853937e8b07fd44db02726f7
C17 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C18 | sha | T5\cl949_heldout_v1_1_scripts\exec_r2\bands.py | 9d394c0ecb2e3f8a61afffb49feb2313f8185a6a411e9636aeb17eb79db8a80e
C19 | sha | T5\cl952_gate_cl949_delivery\GATE_CL952_CL949_DELIVERY.md | 89dd795ccc5ad8e7412471afd80e12431b7b7d136ff501fa314846d4b3d61d05
N01 | nocode | status, bound originals and changes since version 2
N02 | nocode | my arrangement
```
