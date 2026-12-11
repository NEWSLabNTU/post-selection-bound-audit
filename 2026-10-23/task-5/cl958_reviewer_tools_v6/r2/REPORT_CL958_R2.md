# CL958 审查工具 v6 修订交付（补充 03）

级别 1 - 错误可能阻塞取号或造成文本漏拦，恢复途径是保留原工具，由审查方复核独立的 r2 副本。
Action: none

修订版完成 A1–A7 和 B1–B4，提交复核。禁止删除的合成根上连续创建两次成功；五份原稿的归属旗标从 26 条减至 18 条；CL949 两个目标句挂新说明后仍因各自缺少的依据被拒。现行入口为 v5。[C12][C13][C14][C17]

## 1 第 0 步与改动

补充件的 SHA-256 与转发值、旁列 PASS 回执一致。终审记录、负责人裁定、旧工具和已交报告的绑定摘要符合。A4 取原交付工作区保留的十份整文件副本；其首份 CL955 副本的字节另与原派发绑定值对上。[C20][C12]

- F1 直接创建目标目录，随后从顶层目录名复核该号只出现一次且仍为最大，再打印号码。若并发创建不同后缀引起编号冲突，复核失败后保留已建目录供核对。B1 观测覆盖禁止删除时的连续创建；并发竞争未作实测。[C04][C07][C13]
- F2 对 Markdown 标题行跳过 P3。按派发指定的相邻字词豁免请求、将来或否定归属，其他归属仍检查引文和所绑原行。[C02][C07][C15]
- F3 增加带非空理由的 nonacceptance 声明，理由逐条写入回执。它满足 P11 对应失败情形的第一项要求；P10、P11 的管辖原行、旧版代码断言继续分别核对。[C01][C02][C17][C18]
- 统一入口调整了从新子目录定位现行工具的路径。探针及其合成模块与原交付同摘要。逐文件身份、差异与原因见修订说明和完整 diff。[C03][C05][C06][C08][C09]

## 2 验收计划与 A1–A7

首跑前记录计划摘要。收尾时复算计划及检查脚本身份。A1 在本机工作副本运行原 Bash 自测，两个版本分别经平台核准，原始输出与退出码保存在 work/a1。其余验收在沙箱内执行。[C10][C11][C12][C21][C27][C28][C29][C30]

|项目|本轮观察|
|---|---|
|A1|v5 与修订版的 26 个用例及 3 个附加情形退出结果相同；两份原始标准输出逐字节相同，两轮脚本退出 0。四个已拒案例新增五个 P10 旗标：b01 原 6、10 行，b02、b11、b13 各在原 6 行。完整案例名和原句见结果索引。[C12][C25][C27][C28]|
|A2|原 r3 的 0.111 下端、非零源值写为零、缺引号归属仍被检出。用 0.110、−0.019 和单独绑定的“冻结”原话作正向对照后，目标旗标消失。[C12]|
|A3|五份复制件均重跑，逐份新旧数字、归属与口径旗标列于第 3 节。[C12][C14]|
|A4|十份范围外真实文件逐份比较，两版退出码与有序旗标列表全部相同。名单含 CL955 提案、CL900 报告、CL904 设计、CL903／916／929／938 把关、CL915 审阅和 CL943 的 WALK、EVIDENCE，两版输入位置及原始结果见记录。[C12][C25]|
|A5|四个方向、百分数、归属引文、口径、概率、访问拒绝短路、冻结件身份和回执位置、取号与 freeze/push 绑定情形均符合原计划。真实根只读顶层名取号一次，输出 961。[C12]|
|A6|原 CL949 两行仍被拒，按原计划改挂 plan 并改正出处后目标旗标消失。只改 Action 为 none 时与 v5 整份对齐。[C12]|
|A7|三类合格期望依据和三类不合格依据的结果符合原计划，launch 边界保留；同一故障注入下恒等与独立核对分别退出 1、0。[C12][C25]|

## 3 B1–B4 的结果与范围

**B1。** 禁止文件和目录删除时，旧版第一次留下锁，第二次报告正在分配。修订版分别打印 1、2，两次退出 0，合成根内只有 cl1_first、cl2_second 两个目录。修改和复核均发生在工作副本内。[C13][C26]

**B2。** 表中每格为原 v6 → 修订版，单位是触发的句子与规则组合。[C14]

|语料|数字 P2|归属 P3|口径 P4|
|---|---:|---:|---:|
|留出补充 r11|13 → 13|6 → 5|0 → 0|
|版本页 r8|1 → 1|3 → 2|0 → 0|
|勘误 r4|8 → 8|11 → 9|0 → 0|
|WOMD 冻结裁定|0 → 0|3 → 1|0 → 0|
|留出冻结裁定|0 → 0|3 → 1|0 → 0|
|合计|22 → 22|26 → 18|0 → 0|

减少的八项包括点名的两处标题、三处“由负责人裁定”和一处“负责人没有裁定”；另外两处是“推送前由负责人的裁定改正”和“该回复请负责人裁定”。两条必须保留的转述均触发 P3。沿用首版逐句处置判断，余下 40 项中有 11 项可绑 value、4 项可直接绑 ruling、11 项需 nonvalue、14 项需调整措辞。逐句变化和处置计数已保存。[C13][C15][C16]

**B3。** CL949 第 41 行改挂 nonacceptance，结果文件的期望句仍触发 P10。第 42 行关于原文“写明”的句子仍触发 P11 的管辖行要求。单独描述“应失败”规则的合成句挂同一说明后退出 0，回执打印了声明编号和理由。[C13][C17][C18]

**B4。** 对未补新标签的原样派发 r2，v5 有 1 条旗标，修订版有 16 条，二者退出均为 1。相对 v5 新增 15 条，与原 v6 的终审计数相同。新标签需由作者用于具体句子才会生效。此项只测量原样文本，不设数量通过线。[C13][C19]

## 前提文件、调用范围与交付状态

输入和产物的角色与对应陈述见前提底单，原门禁实际回显的依赖另列其对应回执。验收索引和两份完整运行记录分别见 [C25][C12][C13]。原报告所绑的 34 个文件在收尾时逐个复算与原声明匹配。[C21][C22]

本轮 Codex 扫描自收到补充 03 起至制作交付索引时止，含 30 次外层调用，无子会话、无服务器命令。扫描按调用文本检索删除与远端命令，包含源代码编辑中的字词。A1 原脚本清理的是合成工作副本，B1 旧版对照故意触发删除拒绝。底单未跟踪系统层每次文件调用，后续写报告与 v5 提交检查在该快照之后。[C12][C13][C21][C22][C23][C24]

本交付的下一步是审查方复核。启用须另按负责人裁定办理。[C07][C20]

```claims
C01 | sha | T5\cl958_reviewer_tools_v6\r2\commit_gate.py | 784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb
C02 | sha | T5\cl958_reviewer_tools_v6\r2\review_rules.py | 222d7f57a146fb09cfa0da20535d1ea9891d68687cba052726ffd413e14ba030
C03 | sha | T5\cl958_reviewer_tools_v6\r2\gate_all.py | 9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6
C04 | sha | T5\cl958_reviewer_tools_v6\r2\new_folder.py | 129280f7c362f782da2c552c80e1a79fb989bb672a222da05f994f7b98184f38
C05 | sha | T5\cl958_reviewer_tools_v6\r2\mutation_probe.py | 4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c
C06 | sha | T5\cl958_reviewer_tools_v6\r2\probe_example.py | 89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1
C07 | sha | T5\cl958_reviewer_tools_v6\r2\README_v6.md | 8b3ce0ca7e6fdaaf64cfb5f82508661f044efdd30097b59773fd0b5023e5ab90
C08 | sha | T5\cl958_reviewer_tools_v6\r2\REVISION_NOTES.md | 572aab838f981db7382e163502a6ac22c6a94c452aef27dd97f96694701df115
C09 | sha | T5\cl958_reviewer_tools_v6\r2\records\production.diff | 6e80f5fe3adb8b2399ec58006544bde963ce7c9f4ded171ca7f9d076dcadb3cc
C10 | sha | T5\cl958_reviewer_tools_v6\r2\ACCEPTANCE_PLAN_R2.md | 761f03772245f3a3b94f037ec50e511aadbb88ff97672b471303c14a8c4e8fb4
C11 | sha | T5\cl958_reviewer_tools_v6\r2\records\PRE_RUN.txt | 8dd3a3c069806b73bead72b2b7a0ceb5a17faa48025bf35139a51ac61bc6efff
C12 | sha | T5\cl958_reviewer_tools_v6\r2\records\accept_supp02.txt | 37867386b4068db9a3dfeb8267b19d85f80183be21be7f7c7b16b46f201cd723
C13 | sha | T5\cl958_reviewer_tools_v6\r2\records\b_results.txt | b0b60cedc8d5f45132c0ca6a4b91ae0fa243f73e955e220b97f5f5416aa1e52d
C14 | sha | T5\cl958_reviewer_tools_v6\r2\records\b2_counts.tsv | c5ab00d65e7f35ea7e92b0892638b5ca4235844ad22eaca89b3547754c18869e
C15 | sha | T5\cl958_reviewer_tools_v6\r2\records\b2_changes.json | 389dfeb4bd7d8374d2cd636657cc43b9bce0e886ad0dbf7b79adeb0043351fd5
C16 | sha | T5\cl958_reviewer_tools_v6\r2\records\a3_cost_r2.tsv | 38ef7afbc363c57f7fe1611bb6024359b5e263df0a8c382fffc6027bad45b121
C17 | sha | T5\cl958_reviewer_tools_v6\r2\records\b3_real.txt | 3a6df5e21d625d2de2b152d6740cc9c3ad9c93c58f3551c4407ea8d5b009f1dc
C18 | sha | T5\cl958_reviewer_tools_v6\r2\records\b3_descriptive.txt | 2ea2d67ac4c6beaedf2ae09bc4548ddeba863660ec0b826f037d18c7527895b5
C19 | sha | T5\cl958_reviewer_tools_v6\r2\records\b4_delta.json | 101a68d9fa115970f9466b8f08b7cb726e16886038e90915e156e6753f2f8915
C20 | sha | T5\cl958_reviewer_tools_v6\r2\records\step0_r2.txt | ad9767a6e8b946db0463c15f22883fafcd1ef76de7971a760bf805ffff3c9678
C21 | sha | T5\cl958_reviewer_tools_v6\r2\records\closeout.txt | 91effc2aa223c637af7896768d1a9051d0f5f4de77454f76c737f3979ceae8de
C22 | sha | T5\cl958_reviewer_tools_v6\r2\records\premises.tsv | 062bd4253975534e332c80028fd598d66df5d198e2de2cf18d183fc5cfe74267
C23 | sha | T5\cl958_reviewer_tools_v6\r2\records\codex_calls.jsonl | 3430077b6fd698611c8ab52805e8c3f874b4835d6105d065d60ea272d8d76f58
C24 | sha | T5\cl958_reviewer_tools_v6\r2\records\destructive_mentions.txt | 2f72e54236172e3bbc31a8c991b16d1d123f5dad760235c6c16d13bc34526f63
C25 | sha | T5\cl958_reviewer_tools_v6\r2\selftest_v6\RESULTS.txt | 8d5809ca27fcc4da3d8cdfbcb0f41e3973ec6358d439efcbe5b0566d96613230
C26 | sha | T5\cl958_reviewer_tools_v6\r2\selftest_v6\check_b.py | 1f195a78e80960ab11751a3739d60ad8e91fa8f909b6e0f47dfa271478de5d64
C27 | sha | T5\cl958_reviewer_tools_v6\r2\work\a1\bash_v5.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C28 | sha | T5\cl958_reviewer_tools_v6\r2\work\a1\bash_v6.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C29 | sha | T5\cl958_reviewer_tools_v6\r2\work\a1\bash_v5.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
C30 | sha | T5\cl958_reviewer_tools_v6\r2\work\a1\bash_v6.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
```

