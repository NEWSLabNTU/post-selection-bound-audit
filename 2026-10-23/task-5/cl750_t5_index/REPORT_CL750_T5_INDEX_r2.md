# CL750 分层索引与 P1b 验收

**P1b、P2、P3、P4、P5 全部通过。**

第二次快照从 2026-11-29T00:37:50+08:00 至 2026-11-29T00:39:50+08:00，共 358,585 个文件、17,316,661,488 字节。第二次重建耗时 2.00 分钟，摘要缓存命中 345,322 个文件。

## 1. 两次连续重建

|本轮顺序|开始（UTC+08:00）|结束（UTC+08:00）|秒|文件数|命中已有摘要|新算摘要|文档缓存命中|
|---|---|---|---:|---:|---:|---:|---:|
|第一次|2026-11-29T00:32:12+08:00|2026-11-29T00:37:49+08:00|336.797|358,495|344,965|357|49,247|
|第二次|2026-11-29T00:37:50+08:00|2026-11-29T00:39:50+08:00|119.703|358,585|345,322|90|90,272|

该耗时来自本机连续两次运行。每日重跑所需时间还取决于目录变化和新增文档。[第一次日志](out/records/supp01/RUN_LOG_1.txt) · [第二次日志](out/records/supp01/RUN_LOG_2.txt)

## 2. 四层规模与索引表

|层|文件数|字节数|
|---|---:|---:|
|protected|13,172|205,221,676|
|mirror|136,459|4,598,492,400|
|bulk|26,938|845,077,892|
|doc|182,016|11,667,869,520|

|CSV|数据行|字节数|
|---|---:|---:|
|[INVENTORY.csv](out/INVENTORY.csv)|358,585|91,693,066|
|[CATALOG.csv](out/CATALOG.csv)|90,271|21,678,387|
|[EDGES.csv](out/EDGES.csv)|10,173|4,005,893|
|[SUPERSEDES.csv](out/SUPERSEDES.csv)|4,046|4,649,580|
|[MENTIONS.csv](out/MENTIONS.csv)|7,390|1,247,218|
|[HEX_INDEX.csv](out/HEX_INDEX.csv)|718,603|107,980,008|

本轮无可索引的台账导出文本。

## 3. 原 P1 与本次验收

原 P1 要求两个时刻的路径集合完全相等，首次为 FAIL。[首次原始输出](out/records/P1.txt)

Expected independently enumerated files=358329; observed CSV rows=358137; unique paths=358137; equal=False

原清单独有 0 个路径，独立枚举独有的 192 个路径全部已在当轮记录为 ADDED_DURING_RUN。P1b 继续要求清单独有为零，并对独立枚举独有的每个路径核对新增记录或创建、修改时间。

|性质|结果|证据|
|---|---|---|
|P1b|PASS|[首次原始输出](out/records/supp01/P1b.txt)|
|P2|PASS|[首次原始输出](out/records/supp01/P2.txt)|
|P3|PASS|[首次原始输出](out/records/supp01/P3.txt)|
|P4|PASS|[首次原始输出](out/records/supp01/P4.txt)|
|P5|PASS|[首次原始输出](out/records/supp01/P5.txt)|

P1b 正例 rows=358585 unique=358585 independent=358630 inventory_only=0 filesystem_only=45 unexplained=0

删去一个旧文件后的反例 rows=358584 unique=358584 independent=358630 inventory_only=0 filesystem_only=46 unexplained=1

计划 [out\\ACCEPTANCE_PLAN_supp01.md](out/ACCEPTANCE_PLAN_supp01.md) · [运行前的摘要记录](out/records/supp01/PLAN_BEFORE_RUN.txt)。旧脚本及首次 P1 原始输出均已保留。

## 4. 指定顶层目录与首轮打开记录

|顶层目录|本次快照文件数|首轮清单数|首轮实际算过摘要|首轮进入 CATALOG|首轮曾打开|
|---|---:|---:|---:|---:|---|
|cl644_third_model_judgement|3|3|3|2|是|
|cl712_batch_position_own_judgement|2|2|2|2|是|
|cl719_planted_zero_seeds_own_judgement|1|1|1|1|是|
|cl752_supp07_judgement_s|3|0|0|0|否|
|cl758_seal_transfer_s|1|0|0|0|否|

首轮打开记录依据覆盖前保存的旧清单与文档目录统计。[历史元数据统计](out/records/supp01/prior_metadata.json)

## 5. 被划入 bulk 或 mirror 的文档目录

bulk 目录按直接文件数排列，并列出字节数与三个最常见扩展名。[out\\BULK_DIRS.md](out/BULK_DIRS.md)

按文件名可识别 11,589 个待查看目录。候选目录至少有一份命名规则识别的 Markdown/文本文件，或其中至少半数文件是 Markdown/文本。完整目录表列出各项计数。[全部候选](out/DISPLACED_DOC_DIRS.csv)

其中有 3,160 个目录至少半数文件为 Markdown/文本，并有至少 3 份可识别种类的文档。按命名文档数列出前 20 个，分类沿用派工规则。

|目录|层|直接文件|Markdown/文本|命名文档|
|---|---|---:|---:|---:|
|.|bulk|217|204|195|
|cl308_womd_noise_controls_presealing\wave2\records|bulk|385|330|55|
|cl141_timestamp_repo\repo\rulings|mirror|43|43|43|
|cl141_timestamp_repo\verify\rulings|mirror|43|43|43|
|cl148_timestamp_push2\verify\rulings|mirror|43|43|43|
|cl161_timestamp_push3\verify\rulings|mirror|43|43|43|
|cl171_timestamp_push4\verify\rulings|mirror|43|43|43|
|cl177_timestamp_push5\verify\rulings|mirror|43|43|43|
|cl180_timestamp_push6\verify\rulings|mirror|43|43|43|
|cl186_code_backup_repo\repo\task-5\cl141_timestamp_repo\repo\rulings|mirror|43|43|43|
|cl186_code_backup_repo\verify\task-5\cl141_timestamp_repo\repo\rulings|mirror|43|43|43|
|cl190_backup_increment\verify\task-5\cl141_timestamp_repo\repo\rulings|mirror|43|43|43|
|cl191_timestamp_push7\verify\rulings|mirror|43|43|43|
|cl195_timestamp_push8\verify\rulings|mirror|43|43|43|
|cl198_timestamp_push9\verify\rulings|mirror|43|43|43|
|cl199_timestamp_push10\verify\rulings|mirror|43|43|43|
|cl200_timestamp_push11\verify\rulings|mirror|43|43|43|
|cl201_timestamp_push12\verify\rulings|mirror|43|43|43|
|cl203_timestamp_push13\verify\rulings|mirror|43|43|43|
|cl210_timestamp_push14\verify\rulings|mirror|43|43|43|

## 6. 问题与超过 2 MiB 的页面

|问题|数量|
|---|---:|
|缺失或摘要不同的引用|163|
|doc 层内部重复摘要组|9,385|
|根目录散文件|217|
|最新回执末行异常|59|
|读取失败或快照期间变化的路径|43|

引用目标缺失 162 条，摘要不同 1 条。[out\\PROBLEMS.md](out/PROBLEMS.md)

本次输出目录中超过 2,097,152 字节的 Markdown 文件共 6 个。
- [out\\by_kind\\other.md](out/by_kind/other.md) · 51,525,931 字节
- [out\\by_cl\\CL286.md](out/by_cl/CL286.md) · 20,536,910 字节
- [out\\by_cl\\CL447.md](out/by_cl/CL447.md) · 8,088,721 字节
- [out\\by_cl\\CL417.md](out/by_cl/CL417.md) · 7,521,142 字节
- [out\\by_cl\\CL534.md](out/by_cl/CL534.md) · 3,868,794 字节
- [out\\by_cl\\CL131.md](out/by_cl/CL131.md) · 3,152,188 字节

## 7. 种类与 other 开头

|种类|全部文件|doc 层|CATALOG 文档|
|---|---:|---:|---:|
|addendum|3,724|1,039|800|
|derivation|13|8|5|
|dispatch|8,839|1,198|945|
|gate|932|342|281|
|handoff|161|34|23|
|other|321,451|174,563|84,585|
|plan|634|168|155|
|push|3,008|111|111|
|receipt|603|462|462|
|registration|2,326|123|110|
|report|5,688|1,334|1,199|
|review|2,796|1,201|290|
|ruling|6,984|495|470|
|signed_page|1,313|880|785|
|void|4|4|4|
|walk_evidence|109|54|46|

|全清单 other 开头|文件数|doc 层 other 开头|文件数|
|---|---:|---|---:|
|`historical`|12,966|`state`|5,577|
|`expected`|11,145|`stdout`|5,539|
|`sample`|11,120|`stderr`|5,481|
|`identities`|9,084|`meta`|5,087|
|`poll`|8,953|`0`|4,632|
|`w`|7,957|`header`|4,624|
|`rows`|6,048|`request`|4,522|
|`state`|5,830|`1`|4,487|
|`stdout`|5,598|`2`|4,487|
|`stderr`|5,481|`3`|4,482|
|`meta`|5,099|`5`|4,480|
|`index`|4,933|`4`|4,478|
|`test`|4,856|`index`|4,003|
|`0`|4,715|`historical`|3,243|
|`header`|4,712|`event`|3,137|
|`request`|4,711|`expected`|3,112|
|`1`|4,600|`sample`|2,798|
|`5`|4,598|`pending`|2,731|
|`2`|4,592|`tick`|2,729|
|`3`|4,584|`done`|2,613|

## 8. 前提、工程记录与交付清单

- 第 1 至 3 节依据 r2 派工、补充 01、配套回执、两个构建日志及各项原始验收输出。收件时两份被引文件摘要、C03 指定行与回执均已核对。
- 第 2、4 至 7 节依据旧索引的元数据统计、本次 INVENTORY、EDGES、QUERY 和 RUN_LOG。首轮 358,137 行；含嵌套 task-5 或 .git 的旧路径有 101,555 个，含至多 200 个文件的 699 个顶层目录共 13,815 个文件。
- 旧 CATALOG 含两个 NUL 字节。历史统计的第二版读取器仅替换进入 CSV 解析器的内存字符，路径和源文件字节保持原样。首次错误与字节计数见 [out\\records\\supp01\\prior_metadata_first.txt](out/records/supp01/prior_metadata_first.txt) 和 [out\\records\\supp01\\prior_metadata_diagnostic.txt](out/records/supp01/prior_metadata_diagnostic.txt)。构建器源码分两段写入以适配 Windows 单条命令长度。
- 本次受保护文件只取元数据，历史打开记录只从旧索引提取。报告在两次快照和验收之后写入。首次会话扫描未识别当前记录格式的用户消息，已依据记录的 response_item/message/user 字段重新定位本补充的起点。工具调用扫描见 [out\\records\\supp01\\SESSION_SCAN_v2.txt](out/records/supp01/SESSION_SCAN_v2.txt)。
- T5 外已知本机研究位置为 `C:\Users\12254\.codex\skills\research-core`。

[完整输出清单](out/OUTPUT_FILES_supp01.csv)列出 738 个文件的 T5 相对路径、字节数和 SHA-256，包括每个分页、问题明细、缓存及验收记录。清单文件自身为 78,113 字节，SHA-256 为 `f8b95ac87f84d5bd37bf053a84735dea69148a448196518200e909f2d18e0b36`。

本报告的字节数为 8,872，完整文件 SHA-256 随聊天交付。
