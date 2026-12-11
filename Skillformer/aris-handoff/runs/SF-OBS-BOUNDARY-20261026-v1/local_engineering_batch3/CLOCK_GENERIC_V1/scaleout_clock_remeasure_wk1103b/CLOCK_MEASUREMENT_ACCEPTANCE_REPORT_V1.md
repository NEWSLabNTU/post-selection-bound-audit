# WK 时钟测量工程验收报告 V1

结论：`PASS`，仅为工程时钟证据，不是科学结果。

- entry：`scaleout_clock_remeasure_wk1103b`
- action：`clock-measure`
- runner status：`CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`
- SSH connections：1
- 远端命令：仅 `/usr/bin/date -u +%s.%N`
- returncode：0；timed_out=false；transport_error=null
- stderr：0 B；stdout：21 B
- retry/cleanup/server write：均 false
- `clock_measurement.json` SHA：`31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`
- `SUMMARY.json` SHA：`41edbe9b463da39de51a20b370d7a8abdfdfdaa281456abed054676cfd903304`
- local_before_utc：`2026-11-03T11:14:40.854169+00:00`
- measured_at_utc：`2026-11-03T11:14:41.229169+00:00`
- server raw output：`1793704238.649325241`
- round trip：`0.75 s`
- server offset：`-243 s`
- driver v13 fixed SHA：`630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`
- 公式：`offset - ceil(round_trip) - 30 = -274 >= -300`，PASS
- 正式 `validate_clock_measurement`：PASS

runner 返回后已经先 close，再读取上述证据。验收时 policy 全锁；本报告不释放 `wk1103b-clock-hold`。
