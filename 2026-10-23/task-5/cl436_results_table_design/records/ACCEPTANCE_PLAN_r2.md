# CL436 本地修订验收与前提 r2
Tier 1 - 文档与替身验收设计可在正式读取前更正。
Action: read-only

本版取代同目录 ACCEPTANCE_PLAN.md。受检版本为 r2 主稿、r2 逐量索引与 r2 发布字段白名单。K 为本目录 `check_design_r2.py`，S 为 `scan_codex_session.py`。计划先记录摘要，再运行门禁、K 和 S 并保存原始输出。[C01][C02][C03][C04][C05][C06]

## 1 第 0 步与改动缘由

1. 裁定摘要、回执绑定以及末行 PASS 匹配。原索引的门禁拒绝精确指向 218、221 的句内标签，五个来源摘要匹配。新生成器把这两处标签移到分号前，科学句子全文与原规格对照。原文、原脚本与原回执留存。[C01][C07][C08][C09]
2. 非引用差异清单。标题和导语标 r2 及取代关系。093–095 和 113–115 六格的输出键后缀由小写改成实际写出的 `VEHICLE/PEDESTRIAN/CYCLIST`。第 145 行的释义和四组发布映射在新主稿与白名单，索引的科学定义、比较范围和结果空格沿用首版。[C02][C03][C04][C08][C10]
3. 第 145 行按新裁定列出全体重抽框、可替换支持、排除计数。现有候选将全体数传给小格函数，留作访问前差异。其余四组没有新授权的运行时汇集器。对裁定理由的静态核对未发现抵触，明确差异已按裁定在白名单留案。[C01][C04][C11]

## 2 文档验收计划

以下每行使用 K，具体版本由其摘要绑定。合成例用小型内存记录检验文档口径。只有正式候选的字段和绑定得到复核后，才能验证生产行为。[C05]

| 项 | 来源和检查 | 正例 | 单字段负例 |
| --- | --- | --- | --- |
| A1 | 核 A–I 九组及对应比较，原派工要求每张表回答问题 | 用 CV 为模型可用性对照 | 问题删去 CV |
| A2 | 核数量全集、列宽、唯一性、行 129 指向及 218/221 的文义和引用，v0.3、r3 和裁定 | 129 对 N1 | 129 改为 N1b |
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
| 重测见证，Addendum 04 §7 | 已定义负上端即使伴有缺带仍可留见证 | 改唯一负上端为缺失 |
| 终点和预测，Addendum 04 §7 | 官方 A95，预测 AF | 预测改为 A95 |
| 解释层级，Addendum 04 §7 | 两颗合并附限定语，噪声读法不适用 | 删去限定语 |
| S1 遮蔽，r3 §3 | 四个支持场景的动作数为 null | 动作数改为整数 |
| S1 算术，v0.10 §§0–5 | L 分母损失侧，K 分母绝对超阈值 | L 分母改为绝对超阈值 |

## 4 前提、生成和扫描

旧计划 §前提文件与原始范围继续适用于主稿，其原样归档。以下为 r2 新增或重核范围。编号为本文件 §1 的交付陈述。[C01][C07][C12]

| 角色 | 范围 | 支撑 |
| --- | --- | --- |
| 前提 | 新裁定、回执及 C03 全文，research-core 已安装副本。原范围裁定继续适用 | 1、3 |
| 前提 | 首版主稿、原索引及其回执，v0.3 数量表、Addendum 04 §7，r3 输出修订 | 1、2、3 |
| 前提 | dev33 写出段落：joint_main/readings、seed_main/items18、noise、item12、wrappers、writers，以及规格引用的 CL197 statistics_core | 2、3 |
| 背景 | CL308 两波依据、原登记与投影符号沿革，见首版主稿和计划 | 2、3 |
| 工具 | `build_design_r2.py` 从原主稿生成 r2 主稿，`build_field_index_r2.py` 从原索引生成器沿用 v0.3、r3、旧执行行表生成新索引。两者运行方式为 Python 本地逐个执行 | 1、2 |
| 工具 | K、S、审查工具 v4、同一 Codex 会话 transcript。原门禁拒绝与其日志、首版的范围偏离保留 | 1、2、3 |

扫描用本会话精确路径下的 JSONL，运行 S 输出 `SESSION_SCAN_r2.txt`。S 按工具输入清点字面文件路径与直接命令，变量展开和生成/写出方向以上表及首版计划补充。末次回执核对和收尾只打开本任务输出。正式候选的执行态、受保护输入及结果均未读取。若支持或 G 级公开层级无法确认，空位随原因保留。没有新增应有却缺的本地治理输入。首版未解析的补充报告名见旧计划。[C01][C06][C07][C12]

```claims
C01 | sha | RULING_CL436_TABLE_REVISION_02.md | 175727fa042c899824a29f71cd284a86715abadeeb11302da4fd5f0d5d06ae15
C02 | sha | cl436_results_table_design/DESIGN_CL436_RESULTS_TABLES_r2.md | 54ae8cebef0a565377abb7617b8e11b967d9ca44c4bc01f32c8e5246f04f1d36
C03 | sha | cl436_results_table_design/FIELD_INDEX_CL436_r2.md | b5c4d0c2aa398382885bb03d30329f198cb7dcb2e9e347e91c37cf489788a782
C04 | sha | cl436_results_table_design/PUBLICATION_FIELD_ALLOWLIST_r2.md | 71ccf99ac2cf81268bc7fedebae9a3176d4798be6d4f6dfd0faa0c6a73766431
C05 | sha | cl436_results_table_design/records/check_design_r2.py | e855a93c66d81128f283e8471361015422cc45514246437efd8a6221ee07a10b
C06 | sha | cl436_results_table_design/records/scan_codex_session.py | ff08a3296e97fc09c11ac57e59406842fa817248d4cb55a5b15bc0bbeec902ea
C07 | sha | cl436_results_table_design/CLAIMS_FIELD_INDEX_CL436.txt | f7e4ae73f492f3ed513101688f5b4ae891f53dcb28bc3118a9d179e7b09c1e2c
C08 | sha | cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md | 6c92681d478f87df574c718c68883c38b176617af53fe08ccdb86e640e6c12
C09 | sha | cl436_results_table_design/records/build_field_index_r2.py | 0d830eb22c0f06b613179091a6a6e4b141f3af3dfef6ad47c658554d9344d3df
C10 | line | cl436_womd_reader_implementation/s12/stage/dev33/womdr/items18.py | 120 | contains "VEHICLE"
C11 | sha | cl436_womd_reader_implementation/s12/stage/dev33/womdr/joint_main.py | 56159620316be455e9347e7748f5f9604cefbfdf50a37b4ca6d74ea0d186d348
C12 | sha | cl436_results_table_design/records/ACCEPTANCE_PLAN.md | a37fca113d1140e4bdfe756f5f44c18cad9581ff764e907b323d3e356e05331b
```
