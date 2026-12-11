# 把关 CL873：AutoBot WOMD 讨论材料 r2 与 B 派发草稿

级别 1 - 判断写错的代价是负责人按不完整的材料裁定读取前的规则；恢复途径是正式访问前按冻结原文重核，本记录不放行运行、访问或派发。
Action: none
写于 2026-12-04 12:07，统筹会话「科研（2）」。research-core 按负责人 12-04 12:02 所指的最新版执行 [C10]；提交检查 v5。交付方：会话「AutoBot WOMD读真值审查」。[N01]

## 结论

- 讨论材料 r2 [C01]：D、F 两项的写法与执行方 A–F 第 6 版的读法一致，可以交负责人裁定。[C03][N01]
- 讨论材料 r2 有三处要改后再裁定：受保护路径存在检查一项漏了来源与代价；CL176 一项没有写明主终点的损失；A 的扰动幅度在各场景相同。出 r3。[N01]
- B 派发草稿 [C02]：与第 6 版 B 段逐项相符，范围限于本机准备；建议补一个按窗的合计后发出。[C03][N01]

## 核对表

| 项 | 出处 | 结果 |
|---|---|---|
| r2 与 B 草稿的摘要、回执 | [C01][C02]，两份回执末行 PASS，回执内摘要与设备端重算相同 | 已核 [N01] |
| 五项待裁定都已单列，各有决定、理由、风险、备选 | r2 正文五个小节 [C01] | 已核 [N01] |
| 次序一：B 的暴露数不为 0 时先裁定再做 A | 第 6 版 A 段末句 [C03]；r2 准备顺序一段 [C01] | 相符 [N01] |
| 次序二：采纳 D 须先重建，再在新字节上做 A | 第 6 版“先看这五条”之 3 [C03]；r2 同段 [C01] | 相符 [N01] |
| 241 同机占用与 A 前的现场读数 | r2 第二段 [C01] | 已写；现场余量属执行方读数，未测 [N01] |
| 各结果区间与论文权重 | 补充说明 04 状态表与读法表 [C05]；r2 末节 [C01] | 甲至戊五档条件与读法相符；重抽行数一句沿用旧统筹 11:19 在同一摘要上的核对 [N01] |
| D 与 F 共用分界 | 第 6 版 D、F 两段及其照录的规格条文 [C03] | r2 取第 6 版“我的读法”；反方理由第 6 版已写，r2 未展开 [N01] |
| D 草图只管首次状态写入之前 | 草图 r2 的 (a)(b)(c) [C04] | 已核，与 r2 的表述相符 [N01] |
| CL176 停步先于 W 读法 | [C06][C07][C08] | 已核：见下文第 1 点 |
| 存在检查的现行位置 | [C11][C12][C13][C14][C15] | 已核：见下文第 2 点 |
| 存在检查现行位置的来源 | CL436 补充 03 第 1 项 [C09] | 已核：r2 未引用 |
| B 草稿三个计数、四个合成用例、逐窗表留在 241、脚本 SHA 另批 | 第 6 版 B 段 [C03]；B 草稿 [C02] | 相符 [N01] |
| B 草稿的访问清单 | B 草稿 access 块 [C02] | 本机读写，241 侧为禁止项；与“发出后先交脚本”一致 [N01] |

## 三处要改

**1. CL176：要写明损失的是主终点。** joint 在各种子对的循环里调用 CL176 [C06]，正并列在该函数末尾抛出停止 [C08]，W1 至 W4 的读法在其后才汇总 [C07]。所以三颗读完之后一次正并列会使 W4、W2 都出不来；按 F 的建议又不重来。r2 把 D 与 F 说成最影响访问机会的两项，这个排序不对：后果最重的是 CL176 与 F 叠加。r3 在 CL176 一项写明这一点，并写出 B 非零时拿来讨论的候选办法（读取前修订，使停步的范围限于 CL176 所属的登记行），供负责人届时裁定，现在不定。[N01]
另：不同轨迹得到同一 ADE 而在最大值处并列，在 float64 下的概率极小，这是推断；B 为零时剩余风险可以接受。[N01]

**2. 存在检查：漏了来源与代价。** 现行次序是审查方 11-21 的补充 03 第 1 项有意造成的：把文件存在性检查与数据集构造提到访问记录之前，目的是不让记录之后才暴露的停止白花一次访问 [C09]。代码照此实现：标注文件的存在检查 [C11] 与数据集构造 [C12] 都在提供者构造里，种子在写 access 状态之前构造提供者 [C14][C15]，持久登记在扫描开头 [C13]。r2 建议把它们移到登记之后，却没有引用补充 03，也没有写移后的代价：路径或环境问题会在登记之后才发现，按 D 的分界即消耗该颗并终止整次运行。r3 要把两条路并列写清：(甲) 移到登记之后，同时裁定“登记后、打开前发现文件不在”算不算已消耗；(乙) 位置不动，读取前修订规格，写明对放行已点名路径的存在检查不算查找，并记入启动记录。补充 03 是审查方的约束，不是负责人的裁定；规格第 49 行是管辖原文。[C03][N01]
统筹的看法（推断）：存在检查不透露标签信息，白花访问却不可恢复，倾向 (乙)；数据集构造是否触及标签须先由执行方走读构造器代码再定。[N01]

**3. A 的扰动：各场景幅度相同。** r2 写的是 1 m/s、线性累积、3 秒末 3 m，每个场景一个方向 [C01]。这样被取作基底的那颗种子在这些场景上的 S0 误差几乎是同一个数，场景间的差别只剩舍入。第 6 版要演练覆盖的正是随量级变化的数值路径与依赖过闸的分支 [C03]；幅度恒定会使这部分不像真实数据，这是推断，没有算过。r3 让幅度在场景间变化（分布、种子在生成前写定），1 m/s 可以作为中心值；这个数用于演练，不是登记阈值，不必为它问询。[N01]

## B 草稿的一处补充

三个计数都是“对”数，一个窗里 k 条相同轨迹记 k(k−1)/2 对 [C02]。CL176 的停步按窗发生 [C08]，所以每颗另报“至少有一对暴露的窗数”，同样是合计、不出逐窗内容。由该会话出草稿新版后发出。[N01]

## 未核与未读

- 241 现场内存与磁盘余量、B 的实际暴露数：未测，属执行方读数。[N01]
- 规格 v0.3 全文没有读；第 49、61、243、503 行读的是第 6 版照录的原文与规格文件中第 61、243 两行。[C03][N01]
- 补充说明 04 读了第 385–398、411–462 行，其余未读。[C05]
- r2 的 C02 至 C22 所绑文件没有逐份重读；它们支撑的进度事实旧统筹 11:19 已在相同摘要上核过。[N01]
- 交接第 1 节的受保护文件夹与两个访问日志没有打开；reviewer_prior_01 没有打开。[N01]

```claims
C01 | sha | T5\cl871_handoff_autobot_womd_access_review\DISCUSSION_AND_DESIGN_r2.md | 316c109dd3ffd05847861a5c3d2eb2f2dc621f3124ab01af25695165c497bde5
C02 | sha | T5\cl871_handoff_autobot_womd_access_review\DRAFT_B_LABEL_FREE_TIE_EXPOSURE.md | 6ad4c54d40cb71305a40999d733972debfb77a5095ee4f8b71ccefdf2395424c
C03 | sha | T5\cl436_womd_reader_implementation\s12\src\SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C04 | sha | T5\cl436_womd_reader_implementation\s12\src\SKETCH_D_dev33_not_applied_r2.diff | 19f352043a4cc7a87f7893a17a1a4396d97800f66fe07b13ef4888ae294f1c25
C05 | sha | T5\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 73428a8be8abca0d708f350f9ef86357b6471e2892d2de9a6e0eae95bb88acff
C06 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\joint_main.py | 249 | contains "WR.cl176_run("
C07 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\joint_main.py | 290 | contains "out = assemble("
C08 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\wrappers.py | 422 | contains "cl176_positive_tie"
C09 | line | T5\cl461_cl436_supplement_03\PROMPT_CL436_SUPPLEMENT_03.md | 27 | contains "文件存在性检查"
C10 | sha | T5\cl858_handoff_wayformer_review_4\research_core_revision_20261204\research-core\SKILL.md | 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2
C11 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\provider.py | 247 | contains "os.path.isfile"
C12 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\provider.py | 266 | contains "ST.Stage0Dataset"
C13 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\provider.py | 282 | contains "consume_attempt("
C14 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\seed_main.py | 168 | contains "prov = select_provider"
C15 | line | T5\cl436_womd_reader_implementation\s12\stage\dev33\womdr\seed_main.py | 169 | contains "W.seed_state(seed, 'access')"
N01 | nocode | 审查方的核对结果、判断、推断与建议，以及交付与阅读范围的说明；不是对未读代码行为的断言
```
