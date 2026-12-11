# 对 7b 批准包跨家族终审的逐条处置

Tier 3 - 处置错了的代价是带着未关闭的必须改项去签 7b，或把不必要的要求加进启封；恢复途径：签署前按本表与所绑原件重核。
Action: none
写于 2026-12-06 22:52，会话「留出线7b」。对象：GPT 侧终审回复原文 [C01] 与调用回执 [C02]（gpt-6.2-astra，状态 completed，一次调用）[C03]。送审包与指令见 [C04][C05]。每条先核原件，再判断；采纳不等于照抄，驳回给理由。[N01]

SUPERSEDED-OK CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md 绑的是送审的第 1 版，第 2 版是本处置的结果
SUPERSEDED-OK CRED_7B_ITEMS_03_04_05_11.md 绑的是送审的第 1 版，第 2 版是本处置的结果
SUPERSEDED-OK STATUS_7B_CREDENTIALS_20261206_v3.md 绑的是送审的第 3 版，第 4 版是本处置的结果
SUPERSEDED-OK APPROVAL_RECORD_7B_DRAFT.md 绑的是送审的草稿，第 2 版是本处置的结果

## 1 逐条处置

| 终审意见 | 我核的原件 | 处置 |
|---|---|---|
| 第 3 项 MUST：回执里有许可清单之外的字段 | 规格白名单要求系统与折的位置运行前固定、回执编码启动前绑定 [C06]；可替换窗口数是入口里写死的期望计数 [C07] | 部分采纳：多出的五个信封字段与第 4 列计数都在运行前确定，不含拟合结果，不需要新的授权；但第 1 版只写了“没有 U、增益……”，没有逐项对应，这一点改，第 2 版加了逐字段对应表 [C08] |
| 第 3 项 MUST：套用入口只绑了第一阶段清单 | 第二阶段源文件绑定 [C09]；v1.1 补充把三项核对的合并位列入套用入口的日志边界 [C10] | 采纳：第 2 版绑第二阶段与位移模块四个文件，写明日志边界；串联这些模块的连接代码在批准后写，限定为原样载入已绑摘要、不增加标签前可读字段 [C08] |
| 第 5 项 MUST：MTR 只靠 HEAD 一行；Wayformer 只有台账与短提交号；第三种子未核结束记录 | 新克隆的 git log [C11]；CL308 执行方读到的结束记录 [C12]；CL268 把关 [C13] | 采纳：锁定索引列出 7 次提交的完整提交号、时刻、每个文件的完整摘要与祖先关系 [C11]；第三种子的结束记录补上（执行方读数）[C08] |
| 第 8 项 MUST：合计 110.8 与表中预留不一致；“上界”不成立 | 第 1 版第 2 节与表 [C14] | 采纳：按表中预留重算为约 113.3 GB；改称规划估计；加写入前按实际计数核峰值、超过可用空间 10% 即停的规则 [C15] |
| 第 9 项 MUST：分清封存切分清单的摘要与构建后的实际输入清单摘要 | 登记 11.21 写获批后按封存切分清单的摘要重建 [C16]；第 9 项第 4 版写输入清单摘要批准后给出 [C17] | 部分采纳：登记没有要求签前列出切分清单摘要，所以不把它作为签前条件；但批准记录写明受保护构建的第一步先算切分清单的摘要，与冻结切分登记所记的值核对，找不到可核对的记录就停下报告；实际输入清单摘要构建后追加，核符才前向。说明：冻结切分登记所记摘要的位置，我在能打开的文件里没有找到，没核 |
| 第 11 项 MUST：加条件；回执时刻是发布槽 | 回执字段 [C18] | 采纳：每步记录引用已签批准记录与上一步的摘要、另件只追加、前置失败即停、封存包摘要推送并远端核实后才连接标签；“封存于”改为“封存不晚于发布槽” [C08] |
| 第 12 项 MUST：第 11 项一句与声明的例外相抵；声明的依据只有 CL996 | 第 1 版第 11 项 [C19]；各交付的把关记录 [C20][C21][C22][C23][C24] | 部分采纳：那一句改为引第 12 项声明及其例外 [C08]；声明的依据改为写明是本线收到的各交付的报告与访问范围，并逐个绑定。驳回“各会话另出截至签署时的声明”：登记第 12 项是本线的声明，由负责人签；各交付已写明访问范围，另要声明不增加证据，只增加一轮 |
| 第 13 项 MUST：签署人可识别、实际时间、完整摘要 | 草稿第 1 版 [C25] | 采纳：签署人写姓名；摘要集合列完整 SHA-256 与日期；修件后自下而上重绑 |
| 计数错误：齐 9 项不是 10 项 | 现状表第 3 版 [C26] | 采纳，第 4 版改正 |
| SHOULD：范围写明只建获选 243 段、不补另 631 段、sealed 禁读禁列，封存包按规格第 8 条全项与 v1.1 增项 | 登记 11.21 [C16]、1.5 [C27]；规格第 8 条 [C28] | 采纳，写进批准记录草稿第 2 版 |
| 第 2、7、10 项 NOTE：原件不在包里 | 这三项的原件此前都已由本线把关 [C29][C30][C31] | 不改；原件在本机，签署前可开 |
| 门槛核对与第 4 项 | 终审判为满足 | 不改 |

## 2 对这次终审本身

- 回复用的推理量少（1,074 个推理记号对 94,364 个输入记号）[C03]。各条意见都给了文件与行号，我逐条对原件核过，上表的处置不依赖它的推理量。[N01]
- 调用没有设置不在服务端保存，按接口默认，OpenAI 保存这次回复 [C32]。以后的终审调用可以显式关闭保存。[N02]

```claims
C01 | sha | T5\cl997_heldout7b_approval_package\review\REVIEW_7B_APPROVAL_PACKAGE_GPT.md | db2716467f85b8044467f03350dee4db87d0443fb1b4a29fa291cf4649f5108e
C02 | sha | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | 4fdab0a57082665008b5bc3493aae4638496574c921e5c70fa1c4e7047e7e8eb
C03 | output | T5\cl997_heldout7b_approval_package\review\GPT_RECEIPT_7B.json | regex "reasoning_tokens": 1074 | exactly 1
C04 | sha | T5\cl997_heldout7b_approval_package\review_packet\PACKET_7B_FINAL_REVIEW.md | b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259
C05 | sha | T5\cl997_heldout7b_approval_package\review_packet\INSTRUCTIONS_7B_FINAL_REVIEW.md | 77094bd7005e7e418393078e45c16a7899d4caa0b7dfbb7d0aa7f0fc8246b9e2
C06 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 60 | contains "System/fold positions are fixed before execution."
C07 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\realbind.py | 19 | contains "EXPECTED_FOLD_COUNTS = [[10, 47, 940, 685]"
C08 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 7f5e5f8d729fad7c694cd38a961f0a1b8470846c72974fcad7589fd1b33097cc
C09 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C10 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "它列入 7b 所绑定的无标签套用入口的日志边界"
C11 | sha | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | d13c8a3a098fb50cdbec3d14f825674bf8baa27a8656b3ce8cae8427bd15e495
C12 | line | T5\cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME2.md | 39 | contains "已不在（10:45:36、10:45:51 两次）"
C13 | line | T5\cl399_rulings_1219_gate_cl268\GATE_RECORD_CL268_STAGE2.md | 18 | contains "第三颗种子结束于 10:45:36"
C14 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
C15 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 53a93376c44427fd7f8b9a8a9fb6feefb1c095088f6456f0c628fe0cfb533646
C16 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "获批后按封存切分清单的摘要，整份重建哈希选中的 243 段录制。另 631 段未选录制不构建"
C17 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v4.md | 13 | contains "输入清单摘要：仍待 7b 批准后由封存切分清单给出"
C18 | line | T5\cl449_heldout_blind_fit_entry\code\cl449\receipt.py | 81 | contains "handoff_sha256, receipt_utc):"
C19 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
C20 | sha | T5\cl977_heldout7b_blindfit_w0_w2\GATE_CL977_DELIVERY.md | b86da7be70e11e86bee51154a6d4370b385d3520ae056e457c13a42c29c0d32a
C21 | sha | T5\cl982_heldout7b_blindfit_w2b\GATE_CL982_DELIVERY.md | c3a23d5574ad5693e1e06bfe5fa94cc3c4530dce395fa3f53bc756d81e82cfd8
C22 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
C23 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C24 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
C25 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT.md | 24e144eeafcda5546c725efd7036e2a5f9a7042e28ec4c1fd4aaa3a9c8de822b
C26 | sha | T5\cl997_heldout7b_approval_package\STATUS_7B_CREDENTIALS_20261206_v3.md | 878d4b720d2073e93ad1290fe54202d14c35cc1e7375f697c8cbaf23fd671047
C27 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "sealed 始终禁读禁列"
C28 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C29 | sha | T5\cl966_heldout7b_d2_dev_dependence\GATE_CL966_SEGMENT_B.md | 002eb319863a25eb8f4c40cab02fafe4479e3410bd16f7db6c2e48afd72ff5e3
C30 | sha | T5\cl967_heldout7b_item7_receipt_check\CHECK_CL967_ITEM7_EXPOSURE_RECEIPT_INPUTS.md | 8f8c022947007b92bab3fdc10acf5c121a62ed761e31d63b5ee797d9370d524b
C31 | sha | T5\cl965_heldout7b_apply_entry\GATE_CL965_STAGE2_DELIVERY.md | 02286de389a81ce12e79d797c2341e23bf27a6548c8c0d868198b3cdca220654
C32 | line | T5\cl997_heldout7b_approval_package\review\REPORT_7B_API_CALL.md | 146 | contains "请求没设 `store`，按 API 默认，响应会存在 OpenAI 一侧"
N01 | nocode | disposition of review points; each judgement bound by the claims listed
N02 | nocode | my recommendation for later API calls
```
