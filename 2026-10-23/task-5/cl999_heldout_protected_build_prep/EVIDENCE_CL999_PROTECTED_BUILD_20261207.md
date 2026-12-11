# EVIDENCE：留出受保护构建要留下的证据，每项由谁写、什么时候过期、谁来核

Kind: supplement
Tier 2 - 判错的代价是某项登记或批准要求的证据没有留下，事后补不回来；恢复途径：每项都指向将要运行的代码里写它的那一段，缺项在开跑前补。
Action: none
写于 2026-12-07 13:11，会话「留出线7b」。依据：负责人 23:17 要求 [C01]；已签批准记录 [C02]；规格第 6 节 [C03][C04]；登记 O21 条 [C05]；第 9 项机器绑定 [C06][C07]。代码文件同 WALK [C08][C09]。[N01]

## 1 清单

| # | 谁要它 | 证据 | 谁写（文件与段） | 什么时候之后拿不到 | 谁来核、何时 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 批准记录第 9 项：第一步核确认侧清单摘要 [C10] | 清单摘要等于期望值的判定 | 本机 `pb_listcheck.py`；243 list 段 | 抽取开始之前 | 清单核对脚本本身；我核报告 | 运行会留下 |
| 2 | 负责人签署：“只报确认侧录制清单的行数，须为 243” [C11] | 数据行数 243 | 同上（只打印行数与判定） | 同上 | 同上 | 运行会留下 |
| 3 | 批准记录：只建哈希选中的 243 段，不替补 [C12] | 0 段录制无分片；分片数与 db_shards 全符；Task B 录制数 = 243；manifest 里清单外录制 0、无锚点的清单录制数 | allow 段、taskb 段、241 mcheck 段 | 运行时写下即留存 | 各段判定；我核报告 | 运行会留下 |
| 4 | 规格：一台机器写 H5 并记主机 [C04] | 241 主机、CPU、库版本；两遍 0.h5 与 provenance 逐字节相同 | 241 pre 段、bytes 段、构建回执 host 字段 | 运行时写下即留存 | bytes 段；我核回执 | 运行会留下 |
| 5 | 规格：独立枚举期望键，两向比较，前向之前有比较器回执 [C04] | 覆盖计数与比较器回执摘要 | 243 coverage 段；构建回执 `coverage_receipt_sha256` | 同上 | coverage 段；套用入口按名读 | 运行会留下 |
| 6 | 规格：登记的自车资格判定、30 个评分位全有效、只发安全键与资格标志、私下记部分有效的排除 [C04] | 资格计数（含 partial_excluded）、安全键文件、登记资格源摘要 | 241 elig 段（复制件）；构建回执 | 同上 | elig 段；我核计数 | 运行会留下 |
| 7 | 批准记录：构建后追加实际输入清单摘要，核符才前向 [C10]；规格：套用接收获批的输入清单摘要 [C03] | 写入器输入清单 `manifest.json` 的摘要 | 241 plan 段写出；构建回执 `input_manifest_sha256` | 同上 | 我在构建报告到后追加记录；套用入口以 source 角色核对 | 运行会留下；追加由我做 |
| 8 | 规格：绑定写入器、输入清单、主机 [C04] | 写入器摘要、计划摘要、写入器自己的回执摘要 | 构建回执 | 同上 | 我核回执 | 运行会留下 |
| 9 | 批准记录：连接代码在受保护构建开始之前写好并记摘要，摘要写进运行派发 [C13] | `apply_heldout_r2.py` 与 `load_heldout.py` 的摘要 [C14][C15] | 运行派发 | 构建开始之前 | 提交检查（派发的 claims） | 派发里已写 |
| 10 | 负责人 23:17 第 ④ 项：已签记录在构建前推送加时间戳 [C16] | CL998 推送提交 | 已完成 [C17] | — | — | 已有 |
| 11 | 批准记录第 12 项声明与勘误：只报重合个数 [C18] | 12-05 范围内会被打印的录制名与获批录制的重合个数 | 243 overlap20 段；构建回执 overlap20 字段 | 运行时写下即留存 | 我核报告 | 运行会留下 |
| 12 | 批准记录：本批准不含删除 [C19] | 删除检查只查不删，删 0 个 | 243 delchk 段 | 同上 | delchk 段 | 运行会留下 |
| 13 | 第 9 项：留空间回执，记起止可用空间、临时占用峰值、最终产物字节数 [C06] | 两台的起止可用空间、根目录最终字节数；不删文件，所以峰值等于最终字节数 | 两台 pre 段 df、执行方结束时读一次 df 与 du | 结束时那次读数要在作业结束后当场读 | 我核报告 | 派发要求执行方读 |
| 14 | 第 9 项：同机重建须逐字节相同 [C07] | bytes 段判定 | 241 bytes 段 | 运行时写下即留存 | bytes 段 | 运行会留下 |
| 15 | 补充 02 第 3 项：清单不进任何日志 | 本轮各次调用的请求与输出里，清单录制编号出现 0 次 | 执行方在本机用计数器数（读清单，只打印计数） | 调用结束后都能数 | 我核报告 | 派发要求执行方数 |
| 16 | 第 8 项：写入前按实际计数核峰值，超过当时可用空间的十分之一即停 [C20] | 241 写入前的峰值估计与当时可用空间 | 执行方在 241 启动前算一次（只用计数） | 241 启动之前 | 我核报告 | 派发要求执行方算 |

[N02]

## 2 只在某一刻存在的东西

- 第 1、2 项的判定只在抽取之前有意义：list 段不通过，后面不会开始。[N02]
- 共用地图的快照 S0 只在复制之前能取：maps 段在复制前取 S0，之后两次比对。[N02]
- 启动时的主机信息、可用空间、作业文件摘要：pre 段与 params.txt 在每次启动时写下。[N02]
- 结束时的可用空间与根目录字节数：作业不写，要执行方在作业结束后当场读（第 13 项）。[N02]

没有“拿不到”的项。[N02]

```claims
C01 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "② 出受保护构建的 WALK 和 EVIDENCE"
C02 | sha | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 816d8a181895559d414bc02c273c9560529da8ec8d71855f975a89e69a49e11f
C03 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 95 | contains "Accept the approved input-manifest digest"
C04 | line | T5\cl439_heldout_blind_final_fit\out\SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md | 97 | contains "Bind writer, input manifest and host"
C05 | line | T5\cl413_rulings_1635_freeze_heldout\HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md | 339 | contains "整份重建哈希选中的 243 段录制"
C06 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 33 | contains "留空间回执，记起止可用空间、临时占用峰值、最终产物字节数"
C07 | line | T5\cl968_heldout7b_cl965_supp01\CRED_7B_ITEM09_MACHINE_BINDING_v3.md | 29 | contains "要求逐字节相同"
C08 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb243_job_v4.sh | c4a77316a930dda0447cf4d1e02ce65fba0faa5058212df807eb194176c0b0d9
C09 | sha | T5\cl999_heldout_protected_build_prep\exec_build\prod\pb241_job_v4_r2.sh | 770767f127398c93ce6d3b7a460e146ee6aedf0977642e2aafaa645a708ae908
C10 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 46 | contains "构建后的实际输入清单摘要随后追加，核符才前向"
C11 | ruling | T5\cl997_heldout7b_approval_package\OWNER_SIGNATURE_7B_2026-12-06_2312.txt | 5 | contains "只报确认侧录制清单的行数，须为 243"
C12 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 36 | contains "只构建哈希选中的 243 段录制"
C13 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 39 | contains "在受保护构建开始之前写好并记下摘要，摘要写进运行派发"
C14 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\apply_heldout_r2.py | 61dab67dd90bac715e0ed10ad79032fb49f1fd8eb52946b9830063a2cf56c596
C15 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\load_heldout.py | 04643ffdaae1e3637211c5c50b425969020e9542f7ab95dc3ca5f45a663a5300
C16 | ruling | T5\cl998_push_7b_approval\OWNER_MESSAGE_2026-12-06_2317.txt | 2 | contains "④ 已签批准记录和签署存档随下一次推送加时间戳"
C17 | sha | T5\cl998_push_7b_approval\GATE_CL998_PUSH.md | 0b59438e31d6c2e5188ce10d30653f71e47b0c9f489fab0df3c58804c691a5e3
C18 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 51 | contains "只报这 20 个名字与获批录制的重合个数，不报名字"
C19 | line | T5\cl997_heldout7b_approval_package\APPROVAL_RECORD_7B_DRAFT_v3.md | 42 | contains "任何删除（按第 8 项第 3 节另行裁定）"
C20 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 35 | contains "超过当时可用空间的 10% 即停下报告"
N01 | nocode | scope and governing sources of the inventory
N02 | nocode | the inventory rows and the moment-bound items, each matched to a section of the bound job files
```
