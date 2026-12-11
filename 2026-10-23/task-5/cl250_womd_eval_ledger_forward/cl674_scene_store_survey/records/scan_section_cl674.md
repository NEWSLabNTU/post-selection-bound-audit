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

**扫描之后的调用（手工补齐）：** 新建本节文件；用 `assemble_report.py` 组装最终报告；对最终报告运行一次 `check_quotes.py`；写 SHA 清单。均为新建文件，没有删除、移动、覆盖或信号。

**未覆盖的范围同扫描所述：** 其他会话、Codex，以及 SSH 包装器内的输出范围。#117、#118 各自的全部输出即 `phase_b\ssh_log\0117_10.4.42.241\stdout.txt`、`0118_10.4.42.241\stdout.txt` 整个文件。
