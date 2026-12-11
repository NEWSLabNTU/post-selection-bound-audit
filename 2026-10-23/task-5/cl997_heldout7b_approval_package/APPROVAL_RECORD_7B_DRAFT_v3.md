# 7b 批准记录（草稿第 3 版，待负责人签）

Tier 3 - 签错的代价是留出集按错的摘要集合或错的次序启封；恢复途径：签署之前按本件所列原件重核，签署之后不可收回。
Action: none
写于 2026-12-06 23:09，会话「留出线7b」。本件替换草稿第 2 版 [C32]（已交负责人，不改）。相对第 2 版只改负责人 23:05 指定的两处 [C33]：套用入口连接代码的写成时点；第 9 项封存切分清单的摘要。第 2 版是按跨家族终审的处置改出的 [C02]，第 1 版见 [C01]。登记第 13 项要求批准记录载明批准人、时间及确切摘要集合 [C03]；独立冻结与文件命名都不构成启封批准 [C04]。本件在签署前不构成批准。[N01]

SUPERSEDED-OK APPROVAL_RECORD_7B_DRAFT.md 本件是它的第 3 版，绑定第 1 版只为记明替换关系
SUPERSEDED-OK APPROVAL_RECORD_7B_DRAFT_v2.md 本件是它的下一版，绑定第 2 版只为记明替换关系
SUPERSEDED-OK CRED_7B_ITEMS_03_04_05_11.md 本件绑的是第 2 版，第 1 版只经现状表与处置记录间接出现
SUPERSEDED-OK CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md 本件绑的是第 2 版

## 1 批准人与时间

批准人：陆一铭（负责人）。时间：签署时由负责人写明实际时刻（UTC+08:00）。[N01]

## 2 摘要集合（完整 SHA-256）

- 登记 v1.0 冻结件 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87 [C05]
- v1.1 版本页 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164 [C06]
- v1.1 位移份额补充 d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052 [C07]
- 凭据现状表第 4 版 4cacb6f5f32281cdfc8ac70f211c41359cb5fc48cb8f1f96555a85f949dd23a7，它绑定 13 项凭据的全部原件 [C08]
- 第 3、4、5、11 项汇编第 2 版 7f5e5f8d729fad7c694cd38a961f0a1b8470846c72974fcad7589fd1b33097cc [C09]
- 第 8 项定稿第 2 版 53a93376c44427fd7f8b9a8a9fb6feefb1c095088f6456f0c628fe0cfb533646 [C10]
- 第 5、6、7、12 项回执汇编 cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467 [C11]
- 第 5 项锁定索引 d13c8a3a098fb50cdbec3d14f825674bf8baa27a8656b3ce8cae8427bd15e495 [C12]
- 三张盲终拟合回执（内含三份封存交接物的 SHA-256）：bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317 [C13]，2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7 [C14]，1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4 [C15]
- 封存摘要推送：提交 e552bae008d7974fd07dac318ab85fe31464300f，提交时刻 2026-12-06T21:20:48+08:00 [C16]
- 无标签套用入口：第一阶段清单 d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f [C17]；第二阶段源文件绑定 f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721 [C18]；位移模块见汇编第 2 版第 3 项 [C09]
- 终审处置记录 55e4414146c3a8ee095d2c56faa8c674c5cdc4378bb8f30ff57a66c218f2a5d4 [C02]
- 封存切分清单：确认侧录制清单 NL\数据集\split_registration_v2\confirmation_recordings.csv 的 SHA-256 为 e0a2073f…（完整 64 位见所绑摘录第 8 行，即切分登记 v2 报告第 73 行原文）[C34]；该报告摘要 87ebb9cf…，与勘误 03 所记相同 [C35][C36]；报告第 33、40 行记确认侧选中 243 段录制、243 个车日，第 39 行记未选 631 段 [C37]。清单本身没有打开 [N01]

## 3 批准的范围

批准按登记第 11 项的次序启封留出集：受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C19]。[N02]

- 只构建哈希选中的 243 段录制；另 631 段未选录制不构建，也不拿来替补失败录制 [C20]。sealed 始终禁读禁列 [C21]。[N02]
- 每一步另发派发、另行把关。每一步的记录引用本记录签署后的摘要与上一步记录的摘要，另件只追加，不改已签字节；前置核验失败或缺证即停 [C09]。[N02]
- 唯一一次连接标签之前：规格第 8 条所列全部内容 [C22] 与 v1.1 位移份额清单 [C23] 按系统封存；三项核对的合并位为通过 [C24]；封存包摘要推送并在远端核实。[N02]
- 无标签套用入口由第 2 节所列模块组成；把它们串成一次运行的连接代码在受保护构建开始之前写好并记下摘要，摘要写进运行派发 [C33]；它只能按所列摘要原样载入模块，标签前可读的只有已登记的计数与合并位 [C09][C24]。[N02]
- 账本与盘：按第 8 项定稿第 2 版，每次写入前按实际计数核峰值，超过当时可用空间的 10% 即停，不删数据腾盘 [C10]。[N02]

不在本批准内：改动登记或其冻结定义；第二次连接标签；披露封存的选择表（另须授权）[C25]；任何删除（按第 8 项第 3 节另行裁定）[C10]。[N02]

## 4 批准时尚缺、随后追加的两处

- 第 9 项：受保护构建的第一步先算确认侧录制清单的 SHA-256，必须等于第 2 节所列 e0a2073f…（完整值见摘录第 8 行），不符即停，不构建 [C20][C34]；构建后的实际输入清单摘要随后追加，核符才前向 [C26]。[N02]
- 第 11 项批准之后的各步：按第 3 节的条件逐步追加 [C09]。[N02]

## 5 第 12 项声明（与本记录同时签）

自留出第二轮登记冻结至本记录签署，本线及本线派发的执行会话没有读取、列出 confirmation 数据或结果，有一处例外：12-05 一次只读目录遍历在 243 的 10-22 试跑缓存下打印了 20 个录制目录名，没有打开其中任何文件，名字的归属没有查；7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字 [C11]。这份声明的依据是本线收到的各交付的报告与访问范围：12-06 之后的 CL977 [C27]、CL982 [C28]、CL984 [C29]、CL995 [C30]、CL996 [C31] 只碰开发集与本机记录，没有新的例外；执行会话没有另出声明。负责人签署即接受这份带一处例外的声明及其处置。[N01]

## 6 签署

负责人签字：＿＿＿＿　时间：＿＿＿＿

```claims
C01 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT.md | 24e144eeafcda5546c725efd7036e2a5f9a7042e28ec4c1fd4aaa3a9c8de822b
C02 | sha | T5\cl997_heldout7b_approval_package\RESPONSE_7B_REVIEW.md | 55e4414146c3a8ee095d2c56faa8c674c5cdc4378bb8f30ff57a66c218f2a5d4
C03 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 300 | contains "明载批准人、时间及确切摘要集合的批准记录"
C04 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 302 | contains "独立冻结、文件命名均不构成启封批准"
C05 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C06 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C07 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C08 | sha | T5\cl997_heldout7b_approval_package\STATUS_7B_CREDENTIALS_20261206_v4.md | 4cacb6f5f32281cdfc8ac70f211c41359cb5fc48cb8f1f96555a85f949dd23a7
C09 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11_v2.md | 7f5e5f8d729fad7c694cd38a961f0a1b8470846c72974fcad7589fd1b33097cc
C10 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 53a93376c44427fd7f8b9a8a9fb6feefb1c095088f6456f0c628fe0cfb533646
C11 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C12 | sha | T5\cl997_heldout7b_approval_package\LOCK_INDEX_ITEM05_FROM_CLONE.txt | d13c8a3a098fb50cdbec3d14f825674bf8baa27a8656b3ce8cae8427bd15e495
C13 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C14 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C15 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C16 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C17 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C18 | sha | T5\cl965_heldout7b_apply_entry\exec2\SOURCE_BINDINGS_CL965_STAGE2.txt | f87f5b0c2014f1d9daa9cc9d049f57414e13642ad4eec2561170f18171efd721
C19 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
C20 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "获批后按封存切分清单的摘要，整份重建哈希选中的 243 段录制。另 631 段未选录制不构建"
C21 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 27 | contains "sealed 始终禁读禁列"
C22 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C23 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 44 | contains "封存清单并入 7b 的账本保留内容"
C24 | line | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | 93 | contains "它列入 7b 所绑定的无标签套用入口的日志边界"
C25 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "读取后披露封存的选择表须另有授权"
C26 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "Accept the approved input-manifest digest"
C27 | sha | T5\cl977_heldout7b_blindfit_w0_w2\GATE_CL977_DELIVERY.md | b86da7be70e11e86bee51154a6d4370b385d3520ae056e457c13a42c29c0d32a
C28 | sha | T5\cl982_heldout7b_blindfit_w2b\GATE_CL982_DELIVERY.md | c3a23d5574ad5693e1e06bfe5fa94cc3c4530dce395fa3f53bc756d81e82cfd8
C29 | sha | T5\cl984_heldout7b_blindfit_real_run\GATE_CL984_DELIVERY.md | 3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc
C30 | sha | T5\cl995_push_blindfit_seals\GATE_CL995_PUSH.md | 118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9
C31 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
C32 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v2.md | 3d86417eb7c5961f44863f5b4e2916dfee3da3c9f6c924f0b719548ed5b7a237
C33 | ruling | T5\cl997_heldout7b_approval_package\OWNER_MESSAGE_2026-12-06_2305.txt | 2 | contains "套用入口的连接代码改为“在受保护构建开始之前写好并记摘要”，摘要写进运行派发"
C34 | line | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 8 | contains "e0a2073f17297a5d72a81e958339a193eb91c24f172d611149514c51c9572494"
C35 | line | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 2 | contains "report sha256 87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac"
C36 | line | T5\cl364_rulings_round27_matching_unit\ERRATUM_03_heldout_one_recording_per_day.md | 12 | contains "87ebb9cf68b16a18d49d21a3901c1ae76c6b7dfe229968ed44effcde7a061dac"
C37 | sha | T5\cl997_heldout7b_approval_package\SPLIT_REPORT_LINES_EXCERPT.txt | 860e4923a5f0abd44502a3108b0dd5036030f69c82ad2523b639d38d1bc666ab
N01 | nocode | approval record draft: approver, digest set and declaration, each bound by the claims listed
N02 | nocode | my proposal for the approval scope and the two later additions, adjusted after the cross-family review, for the owner to sign or change
```
