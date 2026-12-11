# CL750 补充 02 交付报告

**P1b、P2、P3、P4、P5 全部通过。**

本次快照从 2026-11-29T00:51:07+08:00 至 2026-11-29T00:57:59+08:00，耗时 411.562 秒，共 358,665 个文件、17,317,030,802 字节。摘要缓存命中 345,405 个文件，新算 81 个。

## 分层与表规模

|层|文件数|字节数|
|---|---:|---:|
|doc|182,286|11,670,166,714|
|bulk|26,741|843,130,076|
|mirror|136,459|4,598,492,400|
|protected|13,179|205,241,612|

|索引表|数据行（不含表头）|字节数|
|---|---:|---:|
|[INVENTORY.csv](out/INVENTORY.csv)|358,665|91,710,122|
|[CATALOG.csv](out/CATALOG.csv)|90,521|21,743,192|
|[EDGES.csv](out/EDGES.csv)|10,992|4,293,725|
|[SUPERSEDES.csv](out/SUPERSEDES.csv)|4,082|4,662,850|
|[MENTIONS.csv](out/MENTIONS.csv)|7,459|1,256,942|
|[HEX_INDEX.csv](out/HEX_INDEX.csv)|722,100|108,402,895|
|[DISPLACED_DOC_DIRS.csv](out/DISPLACED_DOC_DIRS.csv)|11,588|973,055|
|[problems\duplicate_digest_groups.csv](out/problems/duplicate_digest_groups.csv)|123,724|21,434,767|
|[problems\latest_receipt_not_pass.csv](out/problems/latest_receipt_not_pass.csv)|75|10,625|
|[problems\missing_or_mismatched_edges.csv](out/problems/missing_or_mismatched_edges.csv)|164|14,327|
|[problems\root_files.csv](out/problems/root_files.csv)|217|9,775|
|[problems\unreadable_or_changed.csv](out/problems/unreadable_or_changed.csv)|15|1,159|

本轮没有可索引的台账导出文本。

## 五处调整

1. 新的顶层目录名保护条件实际覆盖 4 个名称含 judgement 的目录，共 9 个文件。P5 用独立的顶层路径判断检查完整清单与五张表。
2. 根目录散件共 217 个，其中 doc 217 个，protected 0 个。
3. CL 页首分别列出 other 与 .nowfill 数量，两类可重叠。可浏览的文件行省去这两类；完整的问题明细仍可从 CSV 查询。完整清单有 310 个 .nowfill。按负责人澄清，文档目录继续收录原范围的文本。
4. CSV 的原文摘录字段在写出时移除 Unicode Cc、Cf 控制和格式字符，并将制表符转为空格。
5. 查询输出有“层”列，doc 优先，同一优先级内按路径排列。[查询工具](out/find_t5.py) · [使用说明](out/README_HOW_TO_FIND.md)

## 验收记录

|性质|结果|首次原始输出|
|---|---|---|
|P1b|PASS|[P1b.txt](out/records/supp02/P1b.txt)|
|P2|PASS|[P2.txt](out/records/supp02/P2.txt)|
|P3|PASS|[P3.txt](out/records/supp02/P3.txt)|
|P4|PASS|[P4.txt](out/records/supp02/P4.txt)|
|P5|PASS|[P5.txt](out/records/supp02/P5.txt)|

P1b 正例 `rows=358665 unique=358665 independent=358682 inventory_only=0 filesystem_only=17 unexplained=0`。

|P5 出处表|检查行数|顶层 judgement 出处命中数|
|---|---:|---:|
|CATALOG|90,521|0|
|HEX_INDEX|722,100|0|
|MENTIONS|7,459|0|
|SUPERSEDES|4,082|0|
|EDGES|10,992|0|

本轮只扩充了 P5 的验收性质。P2 在打开样本文件前同步了顶层目录保护条件。[验收计划](out/ACCEPTANCE_PLAN_supp02.md) · [运行前摘要](out/records/supp02/PLAN_BEFORE_RUN.txt)

## 超过 2 MiB 的 Markdown 页面

0 个。本轮最大的分组页为 [out/by_cl/CL286.md](out/by_cl/CL286.md)。

## 来源与输出清单

派工及回执已核对，C01、C02 的文件摘要相符。规模来自本次 RUN_LOG、INVENTORY 与发布文件。P1b 和 P2–P5 的范围及反例见各自原始输出。[运行日志](out/records/supp02/RUN_LOG.txt) · [本会话工具记录](out/records/supp02/SESSION_SCAN.txt)

[输出清单](out/OUTPUT_FILES_supp02.csv)逐项记录 757 个文件的 T5 相对路径、字节数和 SHA-256，包括索引、分页、缓存和保留的验收记录。清单自身 80,122 字节，SHA-256 为 `ea98f0f2482c614588bcea64c532c614313f3002578f5b36f99436e5c7410a8d`。本报告在快照和验收之后生成，其 SHA-256 随聊天交付。
