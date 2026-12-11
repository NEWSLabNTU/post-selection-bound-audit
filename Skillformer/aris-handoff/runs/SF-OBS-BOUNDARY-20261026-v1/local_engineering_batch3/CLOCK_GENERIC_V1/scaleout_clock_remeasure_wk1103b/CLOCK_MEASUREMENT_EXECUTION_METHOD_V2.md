# WK 时钟测量执行方式记录 V2

状态：`RUNNER_EXECUTED_ONCE / POLICY_CLOSED / ENGINEERING_ACCEPTANCE_PASS_PENDING_RECORD_RESULT`。

## 重开判断

- 当前 gate 状态：全部开关 false，`execution_forbidden=true`，`attempts_started=0`，`result_status=NOT_STARTED`。
- `CLOCK_MEASURE_ATTEMPT1` 不存在。
- gate v5 固定要求新的批准仍填写 `attempt_number=1`；未启动后 close 的状态允许重新 open，不需要新建 `wk1103c`。

## 本次固定命令的逐参数实际值

1. 解释器：`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
2. 参数：`-I`
3. 参数：`-B`
4. runner：`D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py`
5. `ENTRY`：`scaleout_clock_remeasure_wk1103b`
6. `RECORD_ROOT`：`D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_wk1103b`
7. action：`clock-measure`

完整命令：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' -I -B 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py' 'scaleout_clock_remeasure_wk1103b' 'D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_wk1103b' 'clock-measure'
```

只允许这条 runner 命令申请宿主网络权限并启动一次；返回后先 close，再读取证据。执行结果在返回后追加记录。

## 执行结果

- runner 仅启动一次，exit 0，返回 `CLOCK_MEASURE_PASS_PENDING_ACCEPTANCE`。
- 唯一 SSH step returncode 0，elapsed 0.75 秒，stderr 0 B，stdout 21 B；无重试、清理或自动重连。
- 返回后先以 `execution-started=yes` close，再读取 attempt 证据；close 后全部授权开关 false、`execution_forbidden=true`。
- 本机夹时：`2026-11-03T11:14:40.854169+00:00` 至约 0.75 秒后；服务器原始输出：`1793704238.649325241`（UTC epoch 秒）。
- 固定 driver v13 的 `validate_clock_measurement` 接受该记录；offset `-243 s`，round trip `0.75 s`，公式 `offset - ceil(round_trip) - 30 = -274 >= -300`，PASS。
