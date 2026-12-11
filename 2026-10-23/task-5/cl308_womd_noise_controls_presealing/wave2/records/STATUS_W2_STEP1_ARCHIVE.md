# CL477 第二波 — 第 1 步状态：归档完成

写于 2026-11-22 10:37（+08:00）。

**启动条件，都已满足：**
- 20261007 的封存 PASS（10:06:28）、验收 PASS（10:31:37）；
- 第一波最终回报 `REPORT_CL308_WAVE1_RESUME4.md`（`6a7b7282…`）10:36:03 交付；
- 10:36:12 重新列 gates 清单（ssh_log #1410）：23 个文件，正是计划第 1 节的 20 个加 20261007 的封存清单、封存与验收三份；多出 0、少了 0，计划第 1 节的 20 个摘要全部不变。

**归档**（#1411，10:36:23–10:36:28）：
- `work/gates/` 的 23 个文件字节复制到 `work/gates_wave1/`，逐文件核摘要，全部相等。复制后整个目录设为只读。
- 第一波钉住的三个文件复制到 `work/gates_wave1/code_wave1/`，摘要等于第一波代码钉（`7704c4ad…`、`e713eff6…`、`83e468ad…`）。
- 从 `work/gates/` 移到 `work/gates_wave1_moved/`（`mv`，不删除）的五份：`CODE_PIN.json`、`GATE_K.json`、`GATE_PSEUDOTRUTH.json`、`GATE_ROSTER.json`、`IDENTITY_MAP.jsonl`。
- `work/ktest` 改名为 `work/ktest_wave1`（41,238,418 B）。
- 留在 `work/gates/` 的 18 份，即第 3.4 节的"原样留下"一类。
- 归档记录 `work/ARCHIVE_WAVE1.json`：SHA-256 `034c80588aa1608846393d0f7016ae79dca715e560524242d7ed9d4e693099bc`，本机副本 `wave2\records\ARCHIVE_WAVE1.json`，`all_equal: true`，`code_wave1_equals_wave1_pin: true`。

**下一步：** 第 2 步部署第二波代码。
