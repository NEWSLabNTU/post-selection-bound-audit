# CL447：0019 事件时照做的步骤（裁定 bb23d777 第 2 节；运行前审读，之后冻结）

`B` = 本任务目录；`WOUT` = 退出的 v7 那次后台任务的输出文件；`S` = EVENT 轮次的时间戳；`RUN` = `B/records/watch_v8/event_S`。

1. v7 以 3 退出后，只运行放行脚本一次，输出存成新文件：
   `python -B code/watch_v8/<release> B T5 BASH WOUT records/watch_v8/pins.sha256 RUN > RUN.txt 2>&1`
2. 末行不是 `RELEASE READY_TO_START`：不启动、不重跑、不补建文件，保存输出，立即报告。
3. 是 READY：后台启动，只用 `bash code/watch_v8/<start> B RUN.txt RUN/release.sha256`。
4. 第一轮结束后：
   `check_start_v3.py B T5 records/watch_v8/pins.sha256 RUN/release.sha256 RUN.txt <第一轮前缀> <v8 输出>`
   `first_poll_v3.py <第一轮前缀> <放行输出里的 LAST_CLEAN> <中转日志> running code/watch_v6/relay_cases_v1.py`
   空档里有新 PASS 的，逐批跑回执核对。任何一项不过：保存输出，报告。
5. 报告：三项核对、演练原始输出、diff、新文件 SHA、启动后核对、扫描。
6. v8 以 0 退出（PROGRESS）：核回执后用同一启动脚本重启。其他退出码的处理与 v7 相同；自身故障（4、6、7、8）不自动重启。
7. 0019 PASS：回执核对，R2 是对这次放行的事后确认。R2 不过：立即报告。
