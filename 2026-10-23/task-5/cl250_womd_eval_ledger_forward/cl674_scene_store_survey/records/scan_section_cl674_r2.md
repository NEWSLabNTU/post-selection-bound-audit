扫描输出原样在 `records\scan_session_cl674_run1.txt`。范围：本会话记录中，自起点标记起到扫描本身为止的 59 次工具调用，无子代理记录。标记了 30 次，逐类说明：

| 扫描序号 | 标记 | 实际内容 |
|---|---|---|
| 006、019、025、029、031–033、035–037、039、043、046、047、049、052、054、055、057 | `write:` | 新建本任务的脚本、计划、裁定记录与报告正文（19 个新文件，均在 `cl674_scene_store_survey\` 下） |
| 012、014、016 | `cmd:>/` | `2>/dev/null`，丢弃 grep 的错误输出 |
| 015 | `cmd:>/` | `2>/dev/null`；这条命令里夹带了多余的 `python -I -B -c "pass"`（见第 11 节第 1 条） |
| 038 | `cmd:> /`、`cmd:> r` | 新建 `records\script_shas_before_standin.txt`；`> /dev/null` |
| 041 | `cmd:> c` | 新建 `records\s01_out_run1.txt`（#117） |
| 042 | `cmd:> r` | 新建 `records\make_cases_v_real.txt` |
| 048 | `cmd:> c` | 新建 `records\s02_out_run1.txt`（#118） |
| 050 | `cmd:> r` | 新建 `records\make_cases_v_r2.txt` |
| 056 | `cmd:> r` | 新建 `records\make_cases_q_final.txt` |
| 059 | `cmd:> /` | 扫描本身，`> /dev/null` |

**扫描列为 ssh 的五条：** 只有 041（#117）与 048（#118）是远端调用；012、016 是命令文字中排除 `/ssh_log/` 路径的 grep；059 是扫描本身。

**扫描之后的调用（手工补齐，按顺序）：**

1. 新建 `records\scan_section_cl674.md`（第一版本节，已被本文件取代；原样保留）。
2. 组装报告第 1 稿，对它运行 `check_quotes.py`，输出 `records\check_quotes_final_report.txt`。
3. 查看扫描前几行与当前时刻。
4. 复制 `report_body_cl674.md` 为 `report_body_cl674_r2.md`。随后两次 Edit 因"文件尚未读取"被工具拒绝，没有改动；这是编辑工具对我自己文件的前置要求，不是守卫拒绝。
5. **`rm` 删除报告第 1 稿**（本会话新建、摘要未记、未交付的草稿，纪律 B 准许），重新组装（文字未变），检查输出 `records\check_quotes_final_report_r2.txt`，diff 输出 `records\diff_report_body_r1_to_r2.patch`（0 行）。
6. 读取 r2 正文，两次 Edit 成功：改开头时刻，在第 2 节加时刻更正。
7. **`rm` 删除报告第 2 稿**（同上），重新组装，检查输出 `records\check_quotes_final_report_r3.txt`，diff 输出 `records\diff_report_body_r1_to_r2b.patch`（3 行）。
8. 新建本文件；Edit r2 正文第 14 节的措辞。
9. **`rm` 删除报告第 3 稿**（同上），用本文件重新组装最终报告，检查输出 `records\check_quotes_final_report_r4.txt`。
10. 写 SHA 清单。

除上面三次删除本会话自己未交付的报告草稿外，没有删除、移动、覆盖或信号。

**未覆盖的范围同扫描所述：** 其他会话、Codex，以及 SSH 包装器内的输出范围。#117、#118 各自的全部输出即 `phase_b\ssh_log\0117_10.4.42.241\stdout.txt`、`0118_10.4.42.241\stdout.txt` 整个文件。
