# CL739 r2 补充 10 r2 交付：冻结记录定稿稿，第 6 条时长依据重算

## 第 0 步

- 补充 10 r2 `cl781_cl739_supp09_gate_review\PROMPT_CL739_r2_SUPPLEMENT_10_r2.md`（e5f475f1…）：原名回执以 `RESULT: PASS` 结尾，记的摘要等于收到的字节。
- C01–C11 我逐个核过，都相符：C10 在交付第 8 行，C11 在 `run_planted.py` 第 48 行。
- 读了把关记录 `GATE_CL781_SUPP09_DELIVERY_r2.md`（a711e253…）及两份作废说明。
- 有据的矛盾：无。审查方指出的错是我的：冻结记录 r5 第 6 条和代码注释里的 538、527、566 s 是 `section 3 complete` 那一行的进程累计时间，不是第 3 节时长；“约 6.4 倍”（记录）与“~6.7x”（注释）也由此算错。审查方给的重算值与我脚本的输出一致。
- 没有改 r5 的任何代码、检查或包；没有碰 241；没有打开任何真实收益或标签表，只读了本任务目录里已取回的标准错误文件。没有用子代理或工作流。

## 验收计划

`ACCEPTANCE_PLAN_CL739_SUPP10.md`（eeb56385…），摘要 `records/acceptance_plan_digest_r11.txt`（00:56:22）。脚本 `tools/s3_durations.py`（f3008307…）、`tools/diff_final_vs_r5.py`（88277cf0…）的 SHA 在首次运行前记下。

## 重算结果（`records/s3_durations_run1.out`）

| 运行 | 标准错误 | 起止标记（累计 s） | 第 3 节时长 |
|---|---|---|---|
| 补充 07 演练链 G | `rehearsal_r3_fetch/runs/chain_r3/groups/F1_d00_G_direct_main_k00/try01/stderr.log` | report written 674.9 → supp07 readings written 873.3 | 198.4 s |
| 补充 07 演练链 P | 同上 `F1_d00_P_del_del_k00` | 117.7 → 142.9 | 25.2 s |
| 补充 08 `s08_r4_G` | `fetch_r4/files/logs/s08_r4_G.stderr` | section 3 start 324.2 → complete 537.8 | 213.6 s |
| 补充 08 `s08_r4_P` | `fetch_r4/files/logs/s08_r4_P.stderr` | 108.0 → 132.3 | 24.3 s |
| 补充 09 第一次 `s09_r5_G` | `fetch_r5/files/logs/s09_r5_G.stderr` | 312.8 → 527.3 | 214.5 s |
| 补充 09 第一次 `s09_r5_P` | `fetch_r5/files/logs/s09_r5_P.stderr` | 226.2 → 251.0 | 24.8 s |
| 补充 09 第二次 `s09_r5b_G` | `fetch_r5b/files/logs/s09_r5b_G.stderr` | 387.9 → 566.1 | 178.2 s |
| 补充 09 第二次 `s09_r5b_P` | `fetch_r5b/files/logs/s09_r5b_P.stderr` | 85.1 → 118.4 | 33.3 s |

- 补充 07 的原始输出还在。r3 没有 `section 3 start/complete` 两行，因为 07 在 `DONE.json` 之前算，紧接在 `report written` 之后。所以取 `report written` → `supp07 readings written`，得 198.4 s，与演练摘要里的 198 s 一致。
- 最大实测值 214.5 s，3600 s 约为它的 16.8 倍。

## 检查（三条性质）

- 性质 1（`records/s3_durations_check_run1.out`，rc 0）：
  - 定稿稿第 6 条含全部 8 个时长，不含任何累计结束时间：PASS。
  - 必须失败一：r5 稿第 6 条，8 个时长都缺，含 538、527、566：照预期失败。
  - 必须失败二：把 8 个累计结束时间当时长写进第 6 条：照预期失败。
- 性质 2：勘误一行紧跟第 6 条，由性质 3 的检查确认。
- 性质 3（`records/diff_final_vs_r5_run1.out`，rc 0）：
  - 与 r5 稿相比删 1 行、加 2 行，即第 6 条被替换、勘误加在其后：PASS。
  - 必须失败：在“种子表”标题里加一个空格，范围检查报不合，照预期失败。
  - 这份输出由 Windows 控制台按 GBK 写出，中文在 UTF-8 下显示为乱码；同一 diff 的可读版本另存为 `records/FREEZE_FINAL_DRAFT_vs_r5.diff`（`diff -u`，按原字节）。

## 交付物

| 文件 | SHA-256 / 说明 |
|---|---|
| `FREEZE_RECORD_v1_3_FINAL_DRAFT.md` | 96ff3a33811bedb0e547689cb0dd893becc0d7452160c23676280bedb0789cd9。由候选 r5（42199902…）复制，只改第 6 条并加勘误一行；不签字。按“其余各节不改”，首行标题与开头的取代说明仍是 r5 的原文；这份是定稿稿，以文件名区分 |
| `records/FREEZE_FINAL_DRAFT_vs_r5.diff` | 与 r5 稿的 diff |
| `tools/s3_durations.py`、`records/s3_durations_run1.out`、`records/s3_durations_check_run1.out` | 重算脚本与原始输出 |
| `tools/diff_final_vs_r5.py`、`records/diff_final_vs_r5_run1.out` | 范围检查与原始输出 |
| `records/scan_session_supp10.md` | 会话扫描（起点为本补充的文件名，22 次工具调用）。标记项只有写新文件的重定向（都先 `test ! -e`），没有 rm、mv、kill。#006 是在本任务目录的 `rehearsal_r3_fetch/` 里做的递归 `grep`，属核对纪律 D 条默认点名的范围 |

## 前提文件

- 前提：
  - 补充 10 r2、把关记录 a711e253。
  - 候选 r5（42199902）：它若不同，diff 范围检查就不成立。
  - 上表 8 份标准错误：第 6 条的每个数都从它们读出。
- 工具：`tools/s3_durations.py`、`tools/diff_final_vs_r5.py`、`diff`。
