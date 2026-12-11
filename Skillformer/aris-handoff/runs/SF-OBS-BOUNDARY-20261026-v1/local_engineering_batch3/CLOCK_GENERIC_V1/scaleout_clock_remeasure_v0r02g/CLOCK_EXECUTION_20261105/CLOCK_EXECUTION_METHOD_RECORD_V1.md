# v0r02g 时钟测量执行方式记录

- 动作：`clock-measure`，最多且仅运行一次。
- occupancy window：`v0r02g-clock-hold`，用户担保且尚未释放。
- 共存状态：`running=false`；五项共存字段全部为 `null`。
- VPN：先对不带参数的 `rasdial` 单独申请宿主权限；输出必须包含 `NEWSLAB442`，否则不 open gate。
- policy 的 `init/open/close/record-result` 均为本地动作，不申请宿主网络权限。
- runner 是唯一获准连接服务器的命令；远端动作仅为 `date`。
- runner 返回或权限被拒后，先 close gate，再读取证据。
- 不重试、不清理、不自动重连。

## 固定 runner argv（执行前记录）

1. `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe`
2. `-I`
3. `-B`
4. `D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v8.py`
5. `scaleout_clock_remeasure_v0r02g`
6. `D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\CLOCK_GENERIC_V1\scaleout_clock_remeasure_v0r02g`
7. `clock-measure`

执行结果、时间和宿主授权结果将在动作结束后补记到独立结果记录，不回写本文件。
