# 查询 task-5 文件快照

- INVENTORY.csv 查四层全部文件的路径、摘要、大小和时间。CATALOG.csv 查 doc 层文档原文、种类、状态和回执。
- EDGES.csv 查 claims 的目标、存在性及摘要比对。SUPERSEDES.csv 查取代或作废的原文行。
- MENTIONS.csv 查 doc 层 Markdown 对长度至少 12 且全清单出现至多 3 次的结果文件名的引用。HEX_INDEX.csv 按完整摘要查文档行号。
- 有台账导出时，LEDGER_LINKS.csv 按十六进制前缀查导出行号与候选路径。
- BY_KIND.md、BY_CL.md 按种类或编号浏览 doc 层；CL 页首另列 other 与 .nowfill 数量。BULK_DIRS.md 查 bulk 目录。FROZEN_AND_SIGNED.md 查冻结用词、裁定及其引用出处。
- PROBLEMS.md 查缺失目标、摘要差异、重复文件、根目录散件、回执及快照异常。RUN_LOG.txt 查规模与时间。
- 在本目录运行 `python -B find_t5.py CL750`；也接受摘要前缀、文件名片段和种类。
- 在本目录运行 `python -B build_index.py` 重建；摘要缓存支持中断续跑。
