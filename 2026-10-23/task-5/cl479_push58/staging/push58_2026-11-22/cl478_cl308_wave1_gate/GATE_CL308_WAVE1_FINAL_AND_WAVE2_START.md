# 闸门记录 — CL308 第一波最终回报与第二波第 1–4 步

写于 2026-11-22 11:20（UTC+08:00，审查方查过时钟）。

交付：
- `cl308_womd_noise_controls_presealing\REPORT_CL308_WAVE1_RESUME4.md`（`6a7b7282…`）；
- `wave2\records\` 下 `ARCHIVE_WAVE1.json`（`034c8058…`）、`STATUS_W2_STEP1_ARCHIVE.md`（`94564ff8…`）、`STATUS_W2_STEP2_DEPLOY.md`（`a4bc1923…`）、`manifest_w2.sha256`（`069cfdaa…`）、`DEVIATION_WAVE2.md`（`06e8668a…`）；
- 执行方对话里的进度汇报。

## 结论

1. 第一波接受：两颗种子的封存、验收均 PASS，h5py 计数全为 0，15 条偏离照录。
2. 第二波第 1、2 步（归档、部署）照 CL477 与裁定执行，没有问题。第 4 步链 W2A 已于 10:37 启动。
3. 发现一处衔接问题，不是 CL308 的错：读取器正式配置仍指向第一波原路径。已发 CL436 补充 07 改指归档目录。
4. 第 58 次时间戳推送须在 `pincheck_w2` 之前完成，审查方今天做。

## 核对表

| # | 项 | 来源 | 结果 |
|---|---|---|---|
| 1 | 交付 SHA | 设备端重算：报告 `6a7b7282…`、清单 `492f42d0…`；各记录文件 SHA 与执行方所报一致 | 已核 |
| 2 | 20261007 封存 | 本机取回的 `wave1\fetched\final\gates\SEED_SEAL_20261007.json`（`88735d96…`）：`passed` true，51,532 个文件，10 个分区 failures 全 0，manifest `9069d6b8…`，code_pin `4da65dcd…`，identity_map `844bae60…`，checkpoint sha `980bb3dc…` | 已核；checkpoint 与 `cl308_common.py` 的 `CHECKPOINT['20261007']` 相同 |
| 3 | 封存里的闸门摘要等于各闸门文件 | 同上 `gate_receipts_sha256` 对照本机取回的 GATE_*.json 重算：K `e72a4b20`、P `1756636c`、PSEUDOTRUTH `b8aec954`、ROSTER `284c31d2`、R_07 `9128af79`、T `166b758b`、U `0d236145`、V_07 `118c61a3` | 已核，8 项全等 |
| 4 | 20261007 验收 | `ACCEPT_20261007.json`（`0b1efe94…`）：`passed` true，failures 0，列出文件 51,532，manifest 同封存；10 个分区行数 N1/N1b 2,344,300、N2 2,427,836 | 已核 |
| 5 | h5py 计数 | `wave1\fetched\final\status\H5GUARD.jsonl`：31 行，`h5py_file_calls` 合计 0，`h5_open_refused` 合计 0 | 已核 |
| 6 | 用时账算术 | 报告第 8 节：8.79 / 2 = 4.395；4.395 + 23.44 = 27.835 ≈ 27.84；4.395 + 19.06 = 23.455 ≈ 23.45；合计 51.29 | 已核，在每颗 40 h、合计 80 h 的报告线内 |
| 7 | 归档 | `ARCHIVE_WAVE1.json`：`all_equal` true，`code_wave1_equals_wave1_pin` true，逐文件 archived = source；本机取回的 `w2_step1\gates\` 与 `final\gates\` 同名文件摘要相同 | 已核 |
| 8 | 第二波部署清单与第一波钉住记录 | `manifest_w2.sha256` 对照第一波 `all_code_sha256`（`wave2_plan\REMOTE_PIN_FIELDS_ssh1291.txt` 第 5 行） | 已核：13 个非种子文件全等；`stage.sh` 为 `0e88a38b…`（裁定 2 准许）；三个种子文件等于拟议的 `6918ead2…`、`d6fb7357…`、`c43347ad…` |
| 9 | 偏离记录写全了 CL477 要求的五项 | `DEVIATION_WAVE2.md` 第 1–4 节 | 已核：方案 A 内容、common 的两个完整摘要、`stage.sh` 两个摘要的来历、ROSTER/K/伪真值三颗重做与 P/T/U 沿用、归档位置 |
| 10 | `roster_w2` 回执 `c2995711…`；08 账本 5,858 个窗口、2,505,514 个动作，逐片全过；新身份图 `baa343d7…` 保留 06/07 全部条目 | 执行方汇报 | 未核：回执和身份图没取回本机。请执行方在下次状态里一并取回 |
| 11 | 第 9 节 15 条偏离 | 报告第 9 节 | 已读，没有碰数值、批大小、随机流或闸门判据的条目；是否都已在以前的续跑回报里报过，未逐条对照 |
