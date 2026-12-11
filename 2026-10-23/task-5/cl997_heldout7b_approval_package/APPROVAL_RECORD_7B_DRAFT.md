# 7b 批准记录（草稿，待跨家族终审后由负责人签）

Tier 3 - 签错的代价是留出集按错的摘要集合或错的次序启封；恢复途径：签署之前按本件所列原件重核，签署之后不可收回。
Action: none
写于 2026-12-06 22:09，会话「留出线7b」。登记第 13 项要求批准记录载明批准人、时间及确切摘要集合 [C01]；独立冻结与文件命名都不构成启封批准 [C02]。本件是草稿，签署前不构成批准。[N01]

## 1 批准人与时间

批准人：负责人。时间：签署时由负责人写明（UTC+08:00）。[N01]

## 2 摘要集合

- 登记 v1.0 冻结件 [C03]；v1.1 版本页 [C04]；v1.1 位移份额补充 [C05]。[N01]
- 凭据现状表第 3 版 [C06]，它绑定 13 项凭据的全部原件。[N01]
- 其中直接决定读取的几项，另列于此：盲终拟合入口可执行清单 8bc12a07… [C07]；无标签套用入口第一阶段清单 [C08]；三份封存交接物的 SHA-256：22650936…、49459486…、90ef12f6…（写在三张回执里）[C09][C10][C11]；封存摘要的推送提交 e552bae0…，提交时刻 2026-12-06T21:20:48+08:00 [C12]；第 8 项定稿 [C13]；第 3、4、5、11 项汇编 [C14]。[N01]

## 3 批准的范围

批准按登记第 11 项的次序启封留出集：受保护构建、独立逐键核对及评分掩码核验 → 无标签前向与账本 → 生成无标签分数、动作、参照选择、P_diff 切点及各系统 M2 供体映射与各自 SHA-256 → 封存 → 唯一一次连接标签 [C15]。每一步另发派发、另行把关；唯一一次连接标签之前，标签前封存包的摘要先推送 [C16]。[N02]

不在本批准内：改动登记或其冻结定义；第二次连接标签；披露封存的选择表（另须授权）[C17]；任何删除（按第 8 项第 3 节另行裁定）[C13]。[N02]

## 4 批准时尚缺、随后追加的两处

- 第 9 项的输入清单摘要：在受保护构建里产生，产生后追加 [C06]。[N02]
- 第 11 项批准之后的各步：每完成一步追加完成时刻、产物摘要与推送提交号 [C14]。[N02]

## 5 第 12 项声明（与本记录同时签）

自留出第二轮登记冻结至本记录签署，本线及本线派发的执行会话没有读取、列出 confirmation 数据或结果，有一处例外：12-05 一次只读目录遍历在 243 的 10-22 试跑缓存下打印了 20 个录制目录名，没有打开其中任何文件；7b 批准后由受保护构建方只报这 20 个名字与获批录制的重合个数，不报名字 [C18]。12-06 之后本线的交付（CL977、CL982、CL984、CL995、CL996）只碰开发集与本机记录，没有新的例外 [C19]。[N01]

## 6 签署

负责人签字：＿＿＿＿　时间：＿＿＿＿

```claims
C01 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 300 | contains "明载批准人、时间及确切摘要集合的批准记录"
C02 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 302 | contains "独立冻结、文件命名均不构成启封批准"
C03 | sha | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87
C04 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md | 3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164
C05 | sha | T5\cl943_keyan2_heldout_v1_1_freeze\HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md | d6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052
C06 | sha | T5\cl997_heldout7b_approval_package\STATUS_7B_CREDENTIALS_20261206_v3.md | 878d4b720d2073e93ad1290fe54202d14c35cc1e7375f697c8cbaf23fd671047
C07 | line | T5\cl468_cl449_v5_freeze\GATE_CL449_V5_CODE_FREEZE.md | 6 | contains "8bc12a071cfb9083279758c8e36c1e683a6b35cdc5700e327380e37dc65ec1b2"
C08 | sha | T5\cl965_heldout7b_apply_entry\exec\SHA256SUMS_CL965.txt | d1cb1eb56c3b145de077234e0cdbe4307e193dca9f8cc7a2291a7be6259dc46f
C09 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261006_a1_RECEIPT.json | bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317
C10 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261007_a1_RECEIPT.json | 2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7
C11 | sha | T5\cl984_heldout7b_blindfit_real_run\exec\CL984_s20261008_a1_RECEIPT.json | 1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4
C12 | line | T5\cl995_push_blindfit_seals\REPORT_CL995_PUSH.md | 6 | contains "commit e552bae008d7974fd07dac318ab85fe31464300f at 2026-12-06T21:20:48+08:00"
C13 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md | 814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5
C14 | sha | T5\cl997_heldout7b_approval_package\CRED_7B_ITEMS_03_04_05_11.md | 00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee
C15 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 298 | contains "批准 → 受保护构建、独立逐键核对及评分掩码核验"
C16 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 104 | contains "Before **one** label join, seal the ordered keys"
C17 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 226 | contains "读取后披露封存的选择表须另有授权"
C18 | sha | T5\cl972_heldout7b_blindfit_prelaunch\RECEIPTS_7B_ITEMS_05_06_07_12.md | cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467
C19 | sha | T5\cl996_heldout7b_item08_sizes\GATE_CL996_DELIVERY.md | 0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4
N01 | nocode | approval record draft: approver, digest set and declaration, each bound by the claims listed
N02 | nocode | my proposal for the approval scope and the two later additions, for the owner to sign or change
```
