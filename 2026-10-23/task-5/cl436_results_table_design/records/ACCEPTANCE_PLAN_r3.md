# CL436 本地修订验收与前提 r3
Tier 1 - 文档与替身验收设计可在正式读取前更正。
Action: read-only

本版取代同目录 ACCEPTANCE_PLAN_r2.md。受检版本为 r3 主稿、r3 逐量索引与 r3 发布字段白名单。K 为本目录 `check_design_r3.py`，S 为 `scan_codex_session_04.py`。[C18][C19]计划先记录摘要，再运行门禁、K 和 S 并保存原始输出。[C01][C02][C03][C04][C05][C06]

## 1 第 0 步与改动缘由

1. 裁定摘要、回执绑定以及末行 PASS 匹配。原索引的门禁拒绝精确指向 218、221 的句内标签，五个来源摘要匹配。新生成器把这两处标签移到分号前，科学句子全文与原规格对照。原文、原脚本与原回执留存。[C01][C07][C08][C09]
2. 非引用差异清单。标题和导语标 r2 及取代关系。093–095 和 113–115 六格的输出键后缀由小写改成实际写出的 `VEHICLE/PEDESTRIAN/CYCLIST`。第 145 行的释义和四组发布映射在新主稿与白名单，索引的科学定义、比较范围和结果空格沿用首版。[C02][C03][C04][C08][C10]
3. 第 145 行按新裁定列出全体重抽框、可替换支持、排除计数。现有候选将全体数传给小格函数，留作访问前差异。其余四组没有新授权的运行时汇集器。对裁定理由的静态核对未发现抵触，明确差异已按裁定在白名单留案。[C01][C04][C11]

4. 第三次裁定的两份拒绝分别为 v0.3 摘要录入、seed 写出位置或局部引用标签问题。白名单和计划另存，规格摘要直接读取原文件计算，引用由定点文本绑定。r2 主稿及索引保留字节，r3 更新组合引用和盲态说明。不更改科学定义。[C18][C19][C20][C21]
5. 两次偏离的工作目录均为项目根目录。第一次命令为 `rg --files --hidden -g '! .git' -g '*CL436*' -g '*C03*' -g '*research-core*' -g 'AGENTS.md'`，返回跨任务的匹配文件名。第二次命令为 `rg -n '^Each row identifies|quantity table contains|propriate diagnostic for|Count excluded scenes|129 ·'`，因漏路径而检索正文，可见为历史规格与检查文档片段，工具输出截断，触及范围未知。只保留原会话记录，未重放输出。独立语义复审由统筹承担。[C19]

## 2 文档验收计划

以下每行使用 K，具体版本由其摘要绑定。合成例用小型内存记录检验文档口径。只有正式候选的字段和绑定得到复核后，才能验证生产行为。[C05]

| 项 | 来源和检查 | 正例 | 单字段负例 |
| --- | --- | --- | --- |
| A1 | 核 A–I 九组及对应比较，原派工要求每张表回答问题 | 用 CV 为模型可用性对照 | 问题删去 CV |
| A2 | 按 v0.3 逐量合同及 S1 r3 扩展核数量全集、列宽、不重复、方法键和句内引用。列宽是文档检查，218/221 核全文。[C08][C13][C14][C18] | 登记量 129 接 N1。[C15] | 试把 129 的方法改为 N1b，违背其 N1 定义。[C15] |
| A3 | 核五个 joint 写出名称、标识字段与发布白名单，dev33 写出、裁定 | 原始源到 eps1 | 目标改为原始 |
| A4 | 核 28 个主表空格、逐量索引结果空白，原派工 | □ | 改一个索引结果格为数字 |
| A5 | 核对照和支持字段，Addendum 04 与 v0.3 | donor 分子为有池方，分母为全体 | 分母改成有池方 |
| A6 | 核状态、区间与遮蔽标签，Addendum 04 §7 及 r3 | 缺 A98 保留 A95 读法，标副带不可用 | 标两个水平一致 |
| A7 | 核主稿风险、来源、未核范围，裁定和代码 | 145 的风险带准确的字段名 | 字段置空 |
| 145 | v0.3、Addendum 04 §7、新裁定；核候选与合成展示 | 全体 9、可替换 5、排除 0 时带可见 | 可替换改为 4，隐藏带；另验支持未知与串 seed |
| 索引变更 | 新裁定、索引首版与 r2 | 差异是两个句内引用、六个输出键和标题导语 | 删除一行，行集不符 |
| 首版保留 | 新裁定与首版摘要 | 首版两文档及拒绝回执摘要一致 | 任何一个摘要不符 |

## 3 原计划替身正反例

以下按原计划逐行在 K 的内存合成例执行。例子核验验收逻辑与发布设计，正式候选的替身入口及原始输入仍属于后续授权。[C01][C05]

| 来源 | 正例 | 单字段反例 |
| --- | --- | --- |
| 资格与门，v0.3 005–008 | F=cap 可进；CV 上端负通过 | F 超 cap 或上端等于零，分别变更 |
| 共享重抽，Addendum 04 §7 | W1/W2/W4 共享抽样身份 | W4 内交换两个 draw 索引 |
| 两波绑定，CL308 §6、CL641 §3 | V 用 08、P/T/U 用第一波 | V 换 07 |
| 前缀控制，v0.3 129–140 | N1 每槽 32、N1b 每窗 448 | N1 由每槽改为每窗 |
| 方向和弃权，v0.3 058–069、142–153 | 明确弃权贡献零，目标为受扰 | 目标改回原始 |
| 重测见证依 Addendum 04 与 v0.3，先满足第 1 步、清除完整性问题。[C16][C17] | 已定义负上端即使伴有缺带仍可留见证。[C16][C17] | 把唯一已定义负上端改为缺失，原有其他缺带保留，读法回到只报数值。[C16][C17] |
| 终点和预测，Addendum 04 §7 | 官方 A95，预测 AF | 预测改为 A95 |
| 解释层级，Addendum 04 §7 | 两颗合并附限定语，噪声读法不适用 | 删去限定语 |
| S1 遮蔽，r3 §3 | 四个支持场景的动作数为 null | 动作数改为整数 |
| S1 算术，v0.10 §§0–5 | L 分母损失侧，K 分母绝对超阈值 | L 分母改为绝对超阈值 |

## 4 前提、生成和扫描

旧计划 §前提文件与原始范围继续适用于主稿，其原样归档。以下为 r2 与本轮新增或重核范围。编号为本文件 §1 的交付陈述。[C01][C07][C12]

| 角色 | 范围 | 支撑 |
| --- | --- | --- |
| 前提 | 新裁定、回执及 C03 全文，research-core 已安装副本。原范围裁定继续适用 | 1、3 |
| 前提 | 首版主稿、原索引及其回执，v0.3 数量表、Addendum 04 §7，r3 输出修订 | 1、2、3 |
| 前提 | dev33 写出段落：joint_main/readings、seed_main/items18、noise、item12、wrappers、writers，以及规格引用的 CL197 statistics_core | 2、3 |
| 背景 | CL308 两波依据、原登记与投影符号沿革，见首版主稿和计划 | 2、3 |
| 工具 | `build_design_r2.py` 从原主稿生成 r2 主稿，`build_field_index_r2.py` 从原索引生成器沿用 v0.3、r3、旧执行行表生成新索引。两者运行方式为 Python 本地逐个执行 | 1、2 |
| 工具 | K、S、审查工具 v4、同一 Codex 会话 transcript。原门禁拒绝与其日志、首版的范围偏离保留 | 1、2、3 |

扫描用本会话精确路径下的 JSONL，运行 S 输出 `SESSION_SCAN_04.txt`。S 增加了第二次越界的命令定位，过滤为工具调用输入和审计元数据，不复述工具输出。[C06][C19]S 按工具输入清点字面文件路径与直接命令，变量展开和生成/写出方向以上表及首版计划补充。末次回执核对和收尾只打开本任务输出。本轮未另行打开正式候选执行态、受保护输入及结果。历史检索的触及范围有未知。[C19]若支持或 G 级公开层级无法确认，空位随原因保留。首版未解析的补充报告名见旧计划，相应依赖仍待核。[C01][C06][C07][C12]

本轮新增前提为第三、第四次裁定及对应回执，v0.3 数量合同与重测分支，S1 修订的继承声明，登记的重测见证段，以及 seed 写出调用，支撑 §1 第 1、4、5 项。生成与工具证据为同目录 build_citations_04.py、固定来源脚本、K、S 及同一会话工具输入。K 输入为本计划和三份 r3 草案的 PASS 回执、首版及 r2 保留件、v0.3 与 S1 r3 数量合同、dev33 的 joint_main.py 和 items18.py。K 比较首版与 r3 索引的逐行差异，以及 r2 到 r3 三份草案的变动行。保留既定测试及预期和两个计数边界。原始验收输出为 DESIGN_CHECK_04.txt。[C02][C03][C04][C05][C06][C13][C14][C16][C17][C18][C19][C22][C23]

```claims
C01 | sha | RULING_CL436_TABLE_REVISION_02.md | 175727fa042c899824a29f71cd284a86715abadeeb11302da4fd5f0d5d06ae15
C02 | sha | cl436_results_table_design/DESIGN_CL436_RESULTS_TABLES_r3.md | 7df01d2d701b80322b8acd3a58fedfe2f89841f263aa9cf6db8c8d4eb46f351d
C03 | sha | cl436_results_table_design/FIELD_INDEX_CL436_r3.md | ad4abca5867617a0fc68269f4fd83b349460b892aba6c2d0bc711f866de1973c
C04 | sha | cl436_results_table_design/PUBLICATION_FIELD_ALLOWLIST_r3.md | 8a77938f32c2e0196ae57f68486c5382906e3d9d448b29a3e33f99ceba5b55bb
C05 | sha | cl436_results_table_design/records/check_design_r3.py | c824ef013fb17e7cc5aa3d52f993b380c075135732cd60b3a2fbaa50f7b23fd5
C06 | sha | cl436_results_table_design/records/scan_codex_session_04.py | 0a221b62d874fc4b581129447ba9830bfbe020e98f75dd59a3318233587d1227
C07 | sha | cl436_results_table_design/CLAIMS_FIELD_INDEX_CL436.txt | f7e4ae73f492f3ed513101688f5b4ae891f53dcb28bc3118a9d179e7b09c1e2c
C08 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176be617af53fe08ccdb86e640e6c12
C09 | sha | cl436_results_table_design/records/build_field_index_r2.py | 0d830eb22c0f06b613179091a6a6e4b141f3af3dfef6ad47c658554d9344d3df
C10 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/items18.py | 120 | contains "VEHICLE"
C11 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348
C12 | sha | cl436_results_table_design/records/ACCEPTANCE_PLAN.md | a37fca113d1140e4bdfe756f5f44c18cad9581ff764e907b323d3e356e05331b
C13 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 159 | contains "Each row identifies one statistic"
C14 | line | cl436_womd_reader_implementation/s12/stage/dev33/governing/projection_sign/SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md | 20 | contains "Rows 001–272 of v0.3 are unchanged"
C15 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 290 | contains "129 · 9 · N1"
C16 | line | cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md | 282 | contains "没有已知负上端而所需输入缺失时，只报数值"
C17 | line | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 121 | contains "With no witness, any missing required band gives numbers only"
C18 | sha | RULING_CL436_TABLE_CITATIONS_03.md | 37e9606bfd3c04f88771d4bd168fbafd85335d363ec6f41f9c324c574aa4773b
C19 | sha | RULING_CL436_TABLE_SCOPE_04.md | d3ec265b15de5c5c2ed167f0e55267b8c066162fb36d32fde5371ff56d5c2e6f
C20 | sha | cl436_results_table_design/CLAIMS_PUBLICATION_FIELD_ALLOWLIST_r2.txt | 67313502871190d90d14799fa170a5d53866b1d2bd20acd42b38034abc532953
C21 | sha | cl436_results_table_design/records/CLAIMS_ACCEPTANCE_PLAN_r2.txt | 8d7b6073d1dcf6d4992ca73726b9c71cee4ce890dda986e2cebc7c666aebcf5d
C22 | sha | cl436_results_table_design/records/find_citation_04.ps1 | 9b1c0d23ad2c8b051171891d55b7704bd635f8e3c455b315f17c1e4700cd04a2
C23 | sha | cl436_results_table_design/records/build_citations_04.py | 9306125b30fbff3e1304b154d71b6632dd66bbf72b874d75eb2767b68f214185
```
