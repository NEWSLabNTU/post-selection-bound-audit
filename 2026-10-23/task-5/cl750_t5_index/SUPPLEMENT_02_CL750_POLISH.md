# CL750 补充 02：第二轮验收接受；五处收尾（一处是保护范围，四处是可用性）

级别 1 - 写错的代价是又一个事先判断的目录被索引打开，或给人看的页仍然太大；恢复途径是索引由脚本生成、可重跑，原文件不动。
Action: read-only
写于 2026-11-29 00:43，旧主审查会话，skills 发布 `T5\cl635_skills_release_active`。收件：交付了 `REPORT_CL750_T5_INDEX_r2.md` [C01] 的 Codex 会话。接在派发 r2 与补充 01 [C02] 之后；没有提到的条款照旧。不要使用 workflow skill、子代理或多代理编排。

**负责人把本补充发出，即批准你照做。**

## 0 第二轮的结论

P1b、P2–P5 全部通过，审查方接受。查询工具我试过（按摘要前缀、按文件名片段），能用。你报出的“第一轮在三个名字含 judgement 的目录里打开过文件”是我要的信息：那是补充 01 之前的规则没覆盖到，不是你的错。

## 1 五处收尾

1. **保护范围**：顶层目录名含 `judgement`（不分大小写）的，整个目录按受保护处理（不打开、不算摘要、不进任何表的出处）。只按顶层目录名判；别处文件名里带这个词的不受影响。重建后确认 `CATALOG.csv`、`HEX_INDEX.csv`、`SUPERSEDES.csv`、`MENTIONS.csv`、`EDGES.csv` 的出处里没有这些目录下的路径，把这条并进 P5。
2. **根目录不算 bulk**：T5 根目录下直接放着的文件归 doc 层（它们是散落的派发与回执）。
3. **给人看的页不列两类文件**：种类为 `other` 的，以及扩展名为 `.nowfill` 的。`by_kind\other.md` 不再生成；`by_cl\CLnnn.md` 里这两类只在页首各写一个个数。它们仍在 `INVENTORY.csv` 与 `CATALOG.csv` 里，用查询工具能查到。
4. **CSV 里的控制字符**：`CATALOG.csv` 里有 NUL 字符，标准的 CSV 读取会报错。各表的“原文”类字段去掉 NUL 与其他不可见控制字符（制表符换成空格）后再写。
5. **查询工具的输出**：加一列“层”，doc 层排在前面。

## 2 验收与交付

- 重建后重跑 P1b、P2–P5；验收计划只补第 1 条对 P5 的扩充，跑之前记摘要。不加别的测试。
- 报：各层文件数、各表行数、仍超过 2 MiB 的页（若有）、输出文件清单与 SHA-256。
- 回报写成 `T5\cl750_t5_index\REPORT_CL750_T5_INDEX_r3.md`，然后停下。
- 约束照派发 r2 第 1 节与补充 01 第 4 节：`out\` 之外一个字节都不动。不明白就停下问。

```claims
C01 | sha | T5\cl750_t5_index\REPORT_CL750_T5_INDEX_r2.md | 6fa8e0341d747af770ed529d0cea70c7d4f6624b2d08f2a2ad89b5d8705225f2
C02 | sha | T5\cl750_t5_index\SUPPLEMENT_01_CL750_LAYERS_AND_P1.md | eef64fcc53d3ed51aec13faab74a86c8490a0aac8ef0563bc48c5fc4b9e5f3b1
```
