# ACCEPTANCE_PLAN_CL739 补充 10 r2（e5f475f1…）

运行前写定，摘要记于 `records/acceptance_plan_digest_r11.txt`。依据：补充 10 r2 第 1 节；把关记录 `GATE_CL781_SUPP09_DELIVERY_r2.md`（a711e253…）第 2 节第 11 行。

- 不改 r5 的任何代码、检查或包；不碰 241；不打开任何真实收益或标签表。只读本任务目录里已取回的标准错误文件。
- 新文件 `FREEZE_RECORD_v1_3_FINAL_DRAFT.md`：由 `FREEZE_RECORD_v1_3_CANDIDATE_r5.md`（42199902…）复制，只改第 6 条，并在其后加一行勘误。不签字。

| # | 性质 | 检查（运行前 SHA 见摘要文件） | 期望与来源 | 必须通过 | 必须失败 |
|---|---|---|---|---|---|
| 1 | 第 6 条的每个第 3 节时长，都是同一次运行两行标记的累计时间之差，由脚本从原始标准错误读出；比值照新数 | `tools/s3_durations.py`：不带参数时打印表；`--check 定稿稿 --expect-fail r5 稿` 时做检查 | r4、r5 各次运行（补充 08 `s08_r4_G/P`，补充 09 两次运行的 `s09_r5_G/P`、`s09_r5b_G/P`）取 `section 3 start` → `section 3 complete`。补充 07 的 r3 没有这两行，阶段夹在 `report written` → `supp07 readings written` 之间，取这两行（原始输出 `rehearsal_r3_fetch/.../try01/stderr.log` 还在）。定稿稿第 6 条要包含全部 8 个时长（保留一位小数，后跟 “ s”），且不得出现任何一次运行的累计结束时间（补充 10 r2 第 1 条） | 定稿稿 | 把 8 个累计结束时间当时长写成的第 6 条（脚本内构造）；以及 r5 稿本身的第 6 条（538、527、566 都是累计时间） |
| 2 | 勘误一行：`run_planted.py:48` 注释的 538 s 与“约 6.7 倍”是按累计时间算的；代码本轮不改，在最终部署包里改正 | 由第 3 行的检查确认这一行存在且紧跟第 6 条 | 补充 10 r2 第 1 节第 2 条 | 定稿稿 | 同第 3 行 |
| 3 | 其余不改：与 r5 稿的 diff 只有第 6 条被替换、勘误一行被加入 | `tools/diff_final_vs_r5.py r5 定稿稿` | 删 1 行（旧第 6 条）、加 2 行（新第 6 条加紧随其后的勘误）（补充 10 r2 第 1 节第 3 条） | 定稿稿 | 在定稿稿副本的“种子表”标题里加一个空格（脚本内构造）：范围检查必须报不合 |

运行顺序：(1) 不带参数跑 `s3_durations.py`，输出存到 `records/s3_durations_run1.out`；(2) 按输出写定稿稿第 6 条与勘误；(3) 跑 `--check` 与 `diff_final_vs_r5.py`，输出存到 `records/s3_durations_check_run1.out`、`records/diff_final_vs_r5_run1.out`。
