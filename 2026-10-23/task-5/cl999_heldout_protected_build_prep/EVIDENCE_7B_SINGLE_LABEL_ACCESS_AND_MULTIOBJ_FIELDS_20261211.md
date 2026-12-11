# 7b 只接了一次标签的文件依据；多对象分析在留出集所需字段的核对与耗时估计 [C01][C12]

Tier 1 - 判错的代价是把一次失败的运行误当成已读标签（或反之），或在留出集上为多对象分析开一次读不全的标签访问；恢复途径：本件只读 PC 上已存的原始记录与代码，不连服务器，不运行任何东西。
Action: none
写于 2026-12-11 12:20，会话「留出线7b」。应科研（6）12-11 第 2、3 项；多对象设计页 [C30]。[N01]

## 1 第一次正式运行（12-09 15:36:29–16:01:07，退出 2）

- 时刻与退出码：退出文件记开始 15:36:29、结束 16:01:07、退出 2 [C01]；派发回执记 15:36:29 用掉一次 [C02]。[N01]
- 失败记录：241 上该次私有根的 `failure.json` 为 TypeError「string indices must be integers」，`PUBLIC.json` 读取窗数 0 [C03][C04]。traceback 停在 `join_entry.py` 第 435 行，即核对请求窗数与封存覆盖数的那一句 [C05]；原因是封存里的 `protected_coverage` 是一个 64 位摘要字符串，被当成字典取键 [C06]。[N01]
- 事件序列：只有 identity_written、a1_seal_checked、v0L_seal_checked、三次 prelabel_system，然后 exit 2；没有 prelabel_done、reader_checked、labels_read [C07]。入口的约定是退出 2 表示在 H5 打开之前被拒或失败、未读标签 [C08]；读取器在构造时先写访问记录前半条，再算 H5 摘要、再打开 [C09]。[N01]
- 访问记录：12-09 17:02 时 PC 上的 `HO7B_LABEL_ACCESS_LOG.md` 为 44 字节，只有标题行 [C10]；所以第一次运行没有写出前半条，读取器没有走到打开 H5 那一步。[N01]
- 结论：第一次正式运行在读标签之前失败，读取窗数 0，访问记录 0 条。未核：没有该次运行的 strace，打开次数没有逐系统调用核对；结论依据是事件序列、traceback 位置、PUBLIC.json 与访问记录四者一致。[N01]

## 2 R2 之后留出标签访问记录的条数

- `access_log_ho7b\HO7B_LABEL_ACCESS_LOG.md` 现为标题加一条（前半与后半两行）：前半 17:43:28，放行单 ccbdd2d5…，读取器 e0839712…，封存清单 52671643…；后半读取窗数 4817、退出码 0、241 时刻 18:39:58 [C11]。文件现摘要见 [C12]。R2 的退出文件记 17:22:50 开始、18:39:59 结束、退出 0 [C13]。共 1 条。[N01]

## 3 两个回读各自的文件

- “18:48 回读 4,817 窗”：SSH 记录 #6628（241 时钟 18:48:09）[C14]，读的是 R2 私有根 `private_once` 的 `events.jsonl` 与 `PUBLIC.json` [C15]；其中 labels_read 事件为 4817 [C16]，`PUBLIC.json` 读取窗数 4817 [C17]，`failure.json` 不存在 [C18]。[N01]
- “22 项已封存”：同一记录 #6628 里 registered_output 事件恰 22 次 [C19]，其后有 registered_sealed 与 exit 0 [C20]；`registered_manifest.json`、`supplementary_manifest.json` 都存在 [C21]。入口代码里每项登记输出写一个文件后才写清单 [C22]。未核：清单本身没有回读，22 是由事件数得出，不是由清单条目数得出；清单摘要还没有回读，也没有外部时间戳。[N01]

## 4 多对象分析：留出集所需字段（只核，不运行）

| 设计页要的 | 留出集现状 | 依据 |
|---|---|---|
| 各动作六模态输出 | 有：三个系统的无标签账本存每个动作的完整模型输出（全部模态轨迹与参数）；三份各 4817 行、各 3,139,908 个动作 | [C23][C24] |
| S(F0) 参数与 r̂ | 留出集用盲终拟合交接物里的单套全开发集参数，不是逐折参数；r̂ 没有封存，但由交接物参数加 F0 特征在无标签下确定地重算（`actions.py` 里 `ridge(arrays, 's', features)`）；k = 1 的核对可对封存的 S 出手与输出 | [C25][C26] |
| 供体规则 | M2 供体映射已封存（原索引与摘要）；安慰剂臂按第 12a 项的供体抽法，代码已在补充分析 (a) 里用过 | [C27] |
| 逐窗真实误差 | 没有：入口把标签留在内存里，只写登记汇总与补充分析汇总的 JSON；7b 第 8 项第 7 行的逐动作评分（原生 Top-1 ADE 与模态序号）也没有写出 | [C28][C29] |

- 结论：标签以外的输入都在，或可无标签重算；逐窗真实误差不在。所以设计页第 5 节写的“这一次访问在私有根内写出逐窗真实误差数组”就是留出集必须的那一次标签访问，不能省 [C30]。未核：三份账本与缓存现在是否仍在 241 上（我不连服务器），由执行方第 1 步只读核对。[N01]
- 另记一处偏离：7b 第 8 项把逐动作评分列为保留项目 [C29]，正式入口没有写它 [C28]。读后证书若要用，需在多对象那次访问里一并写出。[N01]
- 耗时（估计，不是实测）：留出账本的前向速率是每个系统约 314 万个动作用 76.9 至 89.6 分钟 [C24][C31]。设计页每窗每颗约 18 次组合前向 [C32]，三个系统共约 4817 × 18 × 3 ≈ 26 万次，按账本速率约 7 至 8 分钟 GPU；组合输入的构造与载入缓存另计。标签那一次：R2 从开跑到退出 77 分钟，包括对 40.5 GB 的 H5 算摘要与全部登记输出 [C13]。合计估计 2 到 3 小时（含核对与封存），不含演练。[N01]

```claims
C01 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\FORMAL_7B_ONCE_EXIT_20261209.json | regex .exit.: 2 | exactly 1
C02 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\HO7B_DISPATCH_ONCE_RECEIPT.json | bc0bb004df3a5cfff982d573362563cdbbc0d2501db2fe926ba2cc52f1364c12
C03 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6601_10.4.42.241\stdout.txt | 1 | contains "string indices must be integers"
C04 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6601_10.4.42.241\stdout.txt | regex ^PUBLIC.json ..windows_read.: 0, | exactly 1
C05 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6602_10.4.42.241\stdout.txt | regex join_entry.py., line 435, in run | exactly 1
C06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6602_10.4.42.241\stdout.txt | 7 | contains "protected_coverage str length=64"
C07 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6601_10.4.42.241\stdout.txt | regex prelabel_done.reader_checked.labels_read | exactly 0
C08 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 27 | contains "exit: 0 done; 2 refused or failed before the H5 was opened (no label read)"
C09 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\code\ho7b_join_reader.py | 239 | contains "reader.log.begin("
C10 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\COVERAGE_R2_PRELABEL_READBACK_20261209.txt | 17 | contains "HO7B_LABEL_ACCESS_LOG.md 44"
C11 | output | T5\cl999_heldout_protected_build_prep\access_log_ho7b\HO7B_LABEL_ACCESS_LOG.md | regex ^- 第 1 条 | exactly 2
C12 | sha | T5\cl999_heldout_protected_build_prep\access_log_ho7b\HO7B_LABEL_ACCESS_LOG.md | 1364f4d204e2f04d1effc3162169c31eaad543b74c79cf8b09a8410414b2099e
C13 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\FORMAL_7B_COVERAGE_R2_ONCE_EXIT_20261209.json | regex .exit.: 0 | exactly 1
C14 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | 1 | contains "2026-12-09T18:48:09+08:00"
C15 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\request.txt | 8847ca9433ffbba897ebe6edac2418e0ff35886dacb184603d56ef9421d908e3
C16 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^EVENT labels_read 4817 | exactly 1
C17 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^WINDOWS_READ 4817 | exactly 1
C18 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^PRESENT failure.json False | exactly 1
C19 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^EVENT registered_output | exactly 22
C20 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^EVENT registered_sealed | exactly 1
C21 | output | T5\cl131_post_seed2_tools\phase_b\ssh_log\6628_10.4.42.241\stdout.txt | regex ^PRESENT .*_manifest.json True | exactly 2
C22 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\join_entry.COVERAGE_RECEIPT_CANDIDATE.py | 276 | contains "Write every registered output, then registered_manifest.json"
C23 | line | T5\cl131_post_seed2_tools\tools\cl131\ledger.py | 4 | contains "Each action's complete model output is stored"
C24 | output | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | regex . 4817 . 3139908 . | exactly 3
C25 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 139 | contains "s_rhat = ridge(arrays, 's', features)"
C26 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 211 | contains "'S': {'score': s_gate, 'ungated_row': best_swap, 'acted': s_acts, 'output': s_output}"
C27 | line | T5\cl965_heldout7b_apply_entry\exec\actions.py | 209 | contains "'M2': {'mapping': mapping, 'map_sha256': map_sha"
C28 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | regex np.save | exactly 0
C29 | line | T5\cl997_heldout7b_approval_package\CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL_v2.md | 25 | contains "逐动作评分（原生 Top-1 ADE 与模态序号）"
C30 | sha | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 20dcab0f4d7b7e359e93870bb424375fb32b636d9854b8eea0e134bba16f904e
C31 | line | T5\cl999_heldout_protected_build_prep\exec_build\cl999d\REPORT_CL999D.md | 93 | contains "账本 1 小时 18 分 53 秒、1 小时 16 分 55 秒、1 小时 29 分 33 秒"
C32 | line | T5\cl1005_multi_object_design\DESIGN_MULTI_OBJECT_AUTOBOT_20261211.md | 62 | contains "每窗每颗约 9 次多替换前向、9 次多删除前向"
N01 | nocode | evidence that 7b read labels once, the two readbacks, and the field check for the multi-object analysis
```
