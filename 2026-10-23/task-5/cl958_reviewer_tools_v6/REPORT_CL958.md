# CL958 r2 审查工具 v6 终审交付

级别 1 - 工具对冻结类文本或派发的误判会增加审查负担或漏过错误；可在本地修订，启用由负责人另行裁定。
Action: none

## 交付结论

本机完成 A1 至 A7。A2 检出了 r3 的下端向内取整、非零点值写成零、转述冒作负责人裁定。A6 检出了 CL949 的两处期望依据问题。十份范围外文件的退出码与有序旗标列表均与 v5 相同。五份 M1 语料触发 48 项，其中 22 项需作者改写归属或措辞。交付状态为待终审，现行入口仍为 v5。[C10][C11][C12]

提交入口及规则模块 [C01][C02]、统一入口 [C03]、目录取号 [C04]、变异探针及合成示例 [C05][C06]、使用说明含逐文件代价表 [C07]、验收计划 [C08]、验收脚本与结果索引 [C09][C10][C11][C19] 均在本交付目录。两个 v5 来源的既有检查和交付摘要按派发路径由统一入口调用。[C03]

## 1 第 0 步、授权与验收计划

r2 旁第二份回执绑定转发的派发字节且末行为 PASS。19 个绑定输入的摘要逐项符合，验收后的复算也符合。[C14][C15]

首次停点是 A1 名称保护与整目录复制冲突，补充 01 放行原版合成自测目录。第二次停点是 Git Bash 在 Windows 沙箱内启动被拒，补充 02 放行逐次经平台核准的 A1 Bash 运行。沙箱内以原验收脚本准备副本、核对脚本摘要和实际目录。两次沙箱外 Bash 分别测试 v5 与 v6；其余验收在沙箱内执行。原始合流输出与两个退出码保存在工作副本 [C31][C32][C33][C34]。补充包装器及先于首跑的计划摘要记录在 [C19][C09]。

计划按 P0 至 P12 和真实语料项目逐项给出脚本身份、判据来源、通过及违反情形。A3 是描述性测量。首跑后的计划与检查脚本摘要见回读记录；受测程序和原版用例在两轮之间按计划切换。两轮 A1 的工作目录均在本交付的 work/a1 内。[C08][C09][C10][C15]

## 2 验收结果

|项目|观察|证据|
|---|---|---|
|A1|26 个原案例加 3 个附加情形，两版脚本均退出 0；29 行标准结果与保存的 v5 基线一致。四个原本被拒的案例新增五个 P10 旗标。|[C10][C26][C27][C31][C32]|
|A2|下端源值 0.11092149，lower 保留三位得 0.110，稿写 0.111；第三系统源值 −0.01878722，稿写汉字“零”；原归属无引文。三个目标都被拒。改写为 0.110、−0.019 并单独引用负责人对 r3 的“冻结”原话后，三个目标旗标消失。|[C20][C21]|
|A5 数值与归属|point、lower、upper、exact 和百分数的正反例退出与预定一致。异口径等同比较、与原行不符的引语、冻结概率不符或缺声明分别拒绝。|[C10]|
|A5 统一入口|访问拒绝时未生成提交回执；真实 05 冻结件副本按 CL910 四项通过，单字节改动及同目录回执分别拒绝。取号与重号、保护名检查在合成根执行。真实 T5 仅取号一次，观测值为 960。freeze 和 push 的缺件情形均检出。|[C10][C25][C28]|
|A6|CL949 原 41 行只挂 sha、42 行只挂 nocode 均触发目标旗标；改用 plan 并改正应失败情形的出处后，两行的 M2 旗标消失。只改 Action 为 none 时，整份副本的退出与旗标和 v5 相同。|[C10][C22][C23][C24]|
|A7|期望句挂 output、plan、管辖 line 分别过关；sha、普通 line、nocode 分别拒绝。应失败句的计划与引用规则、launch 例外均符合计划。相同注入 6 → 0 作用于生产中间量，恒等核对打印 check did not fail、退出 1，独立核对打印 check failed、退出 0。|[C10][C11]|

A2、A6 的正向对照针对点名的句子。完整旧稿上其余归属、数字或旧版时间旗标保留在原始回执。A2 修正副本中的“冻结”是另一句确有依据的表述；读取器处置已改归审查方建议。[C20][C21][C22][C23]

**A1 新增旗标逐例。** 其余案例的旗标列表相同。[C10][C11]

|原案例|新增的 P10 触发行|原因|
|---|---|---|
|b01_no_claims.md|6、10|无合法 claims 块，正文期望和失去声明块边界的 exactly 行均缺合格依据 [C10]。|
|b02_invented_tag.md|6|期望句使用不存在的 C999 [C10]。|
|b11_only_untagged.md|6|含 only 的期望句缺标签 [C10]。|
|b13_glob_protected.md|6|期望句的绑定不能提供合格的 output 或 plan 或管辖 line [C10]。|

## 3 A3 逐文件负担

下表按句子与规则的组合计数。前三列为新增旗标。后四列为对实际触发句的人工处置估计，保留原文、原行、分类理由与汇总程序供终审复算。[C12][C13][C29]

|语料|数字|归属|口径|value|直接 ruling|nonvalue|需改写|
|---|---:|---:|---:|---:|---:|---:|---:|
|留出补充 r11|13|6|0|5|1|8|5|
|版本页 r8|1|3|0|1|1|0|2|
|勘误 r4|8|11|0|5|2|3|9|
|WOMD 冻结裁定|0|3|0|0|0|0|3|
|留出冻结裁定|0|3|0|0|0|0|3|
|合计|22|26|0|11|4|11|22|

11 个数值项和 4 个已有引文的归属项可补相应声明。11 项按定义条件、裸节号或旧稿错值的引用作 nonvalue 说明。其余 22 项需处理标题、将来裁定、间接引语或混合说话者；其中有的改为原话后还需 ruling。给同一句的多项实测数逐个绑源时，作者的声明数可能超过表中的句数。此次没有在五份原文中实施这些处置。[C12][C13]

## 4 A4 范围外的十份文件

两版读入相同的整文件字节，逐份比较退出码和有序旗标。两份都通过的文件是 CL900 原报告和 CL915 审阅；其余八份均在两版得到相同的拒绝与旗标。工作副本保留已填写的时间文字，A4 比较时未放宽时间规则。完整源位置（含归档成员）和逐份结果在 [C10][C11]。

1. PROPOSAL_CL955_ERROR_ARCHITECTURE.md
2. REPORT_CL900.md
3. DESIGN_CL904_DISPLACEMENT_SHARE_20261204.md
4. GATE_CL903_CL900_DELIVERY.md
5. REVIEW_CL915_HELDOUT_SUPPLEMENT.md
6. GATE_CL916_REVIEW_HELDOUT_SUPPLEMENT.md
7. GATE_CL929_CHECK_OF_CL928_v2.md
8. GATE_CL938_WHOLE_DOCUMENT_CHECK.md
9. WALK_CL943_HELDOUT_V1_1_FREEZE_PUSH_20261205.md
10. EVIDENCE_CL943_HELDOUT_V1_1_20261205.md

## 前提、范围与待办

前提底单按陈述 1 至 4 标注。来源包括本 Codex 会话的调用底单、原版门禁回显的依赖、验收运行记录和逐句处置表。复核时从 selftest_v6/RESULTS.txt 可定位到全量输出。[C11][C13][C15][C16][C17][C30]

本任务无子会话、无 SSH。Codex 扫描截至写交付索引时的会话序号 581，含 82 次外层工具调用；源码编辑中有命令名的文本命中，原样列于扫描结果。实际 A1 原脚本在副本内清理并重建其工作文件，P8 在合成根内释放自己的取号锁。扫描未逐次记录操作系统底层文件调用；写本报告与其最后的 v5 提交检查晚于该快照。已绑定工具按自身设计读取引用的文件，底单以其实际回显补录。[C10][C15][C16][C17][C18]

本报告交审。工作区使用现行 v5 验证交付报告；v6 的启用与环境说明更新留待终审后的负责人裁定。[C07][C10]

```claims
C01 | sha | T5\cl958_reviewer_tools_v6\commit_gate.py | aa980c6b32780f2d0a95f80d6cfb52b7d04775cd70eb56b0c624c9fd462d9dfd
C02 | sha | T5\cl958_reviewer_tools_v6\review_rules.py | cb3cca411d474d7b95c304e70c3aa627601fa6679ab064f71aaccd711e6b4dcd
C03 | sha | T5\cl958_reviewer_tools_v6\gate_all.py | e2c5f1eafecc4b81cfea34694c2a1e41f99f6e6b8b7743fce1ef29275ad3f7e6
C04 | sha | T5\cl958_reviewer_tools_v6\new_folder.py | 8c0f28c0deb328b00233344817506da888e43714a27e26b5c7d3763e4b76f434
C05 | sha | T5\cl958_reviewer_tools_v6\mutation_probe.py | 4a6166128ff9f4d9b1a055bb5c62beabade9a8818ab2fba32c7a5595c29ce10c
C06 | sha | T5\cl958_reviewer_tools_v6\probe_example.py | 89fd5252b8187bf4ace4d91fc8d2698dd9c922481416d20e15d471f58cbe3dc1
C07 | sha | T5\cl958_reviewer_tools_v6\README_v6.md | ae44b35625e4f8f3cb587ccfff6f3157808c1c279631cf9b5dbedbaec214a55d
C08 | sha | T5\cl958_reviewer_tools_v6\ACCEPTANCE_PLAN.md | 5e0a971a18a28eda3ce1375986513cd234053db2bcb33ffac97f5b56cca67606
C09 | sha | T5\cl958_reviewer_tools_v6\records\supp02_pre_run.txt | 994d5f2859bd2a0f3982703feee01c19998120bcd1666e1bc5a6742b3e1bd4f0
C10 | sha | T5\cl958_reviewer_tools_v6\records\accept_supp02.txt | f51b35b82a695578744c01b892bb79c7b84085cfde9217e9a56f0c4e0bd7a2f3
C11 | sha | T5\cl958_reviewer_tools_v6\selftest_v6\RESULTS.txt | 16e3fd0109f2c0c5c8c718ac87a03f73f2d0c8508e9a88e11957bb5b8c077292
C12 | sha | T5\cl958_reviewer_tools_v6\records\a3_cost.txt | 3c03318a005841164df5e09e4c4725d4ed574a8058f2d32572a76fdfb5ea271e
C13 | sha | T5\cl958_reviewer_tools_v6\records\a3_dispositions.tsv | fd2269341ff24222eff66c029be242afa328e6b97f0a9f377d7d395ad5f113c3
C14 | sha | T5\cl958_reviewer_tools_v6\records\step0.txt | bba718f4ca5d9597d1830b868ae0b4021a126723286062e758746b9a504a9191
C15 | sha | T5\cl958_reviewer_tools_v6\records\postrun_readback.txt | 074b07016d4d265217fb993ac811479c49d41efc1df5e3b19e0dfe449c6d209d
C16 | sha | T5\cl958_reviewer_tools_v6\records\premises.tsv | 82b7a0c1c9ae7825041cff463cfef4d99d71522b82590bf3be5fb743dd3f0d73
C17 | sha | T5\cl958_reviewer_tools_v6\records\codex_call_scan.jsonl | a930f5dcee4dba17e927a83e8ab1650cc99dca03ce069afbad18ac2d0c1fcc04
C18 | sha | T5\cl958_reviewer_tools_v6\records\codex_command_mentions.txt | 3cd2655156e26ff0d6ea658ade37642bb74b33d3173cd929afc876aefe6cc489
C19 | sha | T5\cl958_reviewer_tools_v6\selftest_v6\accept_supp02.py | 4b64107228040d97b4b7a1fd9b8592d23019c44b9af9a7ec72faebe8676d52fe
C20 | sha | T5\cl958_reviewer_tools_v6\records\a2_bad.txt | 2a0dd47be2e07223e6ee16c1df2b1454f3943e9e617a3df58a03168a715a62f3
C21 | sha | T5\cl958_reviewer_tools_v6\records\a2_corrected.txt | d14df6d1825d8b73fa84fdc7a46cdd2fc2d802fc2b0f23e210cb130e897c59c7
C22 | sha | T5\cl958_reviewer_tools_v6\records\a6_bad.txt | 01ee3d4931a0ad9b97027f80ecf116e20095bedfb3f1873b5d854e623495c214
C23 | sha | T5\cl958_reviewer_tools_v6\records\a6_plan.txt | dec05163cbbfc9d29997e785e0c6be53391933d795222b0055c929e6dd5fa277
C24 | sha | T5\cl958_reviewer_tools_v6\records\a6_none_v5.txt | d6a85ebf89321fe574eefffdebd3d6590a61f365bdb67a1f5f7225cbff1c6e41
C25 | sha | T5\cl958_reviewer_tools_v6\records\a5_frozen_ok.txt | 25e39fbca12b1cc786ccfd6a261e5aa275e0da39125c732bb0c17f80b90030af
C26 | sha | T5\cl958_reviewer_tools_v6\records\a1_v6.txt | 6da356077f8cc52ca241296f40c4e127eef5104be9a8cd930afd00aa968af0f5
C27 | sha | T5\cl958_reviewer_tools_v6\records\a1_v5.txt | 6da356077f8cc52ca241296f40c4e127eef5104be9a8cd930afd00aa968af0f5
C28 | sha | T5\cl958_reviewer_tools_v6\records\a5_real_number.txt | d1a7379533b471f8f70c7d931f4528f46dd07e95d01dbeec6599cded7cb57624
C29 | sha | T5\cl958_reviewer_tools_v6\selftest_v6\a3_cost.py | 011ecbf158db14e885f9f47ac0080657c332aad5794be08c13c90cd33ee1a391
C30 | sha | T5\cl958_reviewer_tools_v6\selftest_v6\delivery_index.py | 4991cadabb3f32ab88257618b732916bb56482fa4f1d1048e82602b3cb3361e6
C31 | sha | T5\cl958_reviewer_tools_v6\work\a1\bash_v5.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C32 | sha | T5\cl958_reviewer_tools_v6\work\a1\bash_v6.out | 596a64f31f95275be0993f32781e101f85f9f012921d79b8df2fbfc72ed468b9
C33 | sha | T5\cl958_reviewer_tools_v6\work\a1\bash_v5.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
C34 | sha | T5\cl958_reviewer_tools_v6\work\a1\bash_v6.exit | 5feceb66ffc86f38d952786c6d696c79c2dbc239dd4e91b46729d73a27fb57e9
```

