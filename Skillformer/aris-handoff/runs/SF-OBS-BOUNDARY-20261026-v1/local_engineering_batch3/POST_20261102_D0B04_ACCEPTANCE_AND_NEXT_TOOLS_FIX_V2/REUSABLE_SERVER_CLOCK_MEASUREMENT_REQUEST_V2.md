# 可重复使用的服务器时钟测量请求 v2（模板；未批准）

状态：`LOCAL_PREPARED / NOT_APPROVED / NO_POLICY_ENTRY_INITIALIZED`。

每次测量必须创建新的 `scaleout_clock_remeasure_<id>` 条目；`<id>` 只允许 1–9 个小写
字母、数字或下划线，完整条目名最多 34 字符。对应证据根固定为本目录下
`REUSABLE_CLOCK_RECORDS/<entry>`。旧条目和旧证据不得复用、覆盖或清理。

## 固定动作

唯一 runner 命令语义为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v5.py <ENTRY> <ABSOLUTE_RECORD_ROOT> clock-measure
```

gate 固定为 `update_scaleout_clock_gate_v4.py`。只对上述 runner 命令申请
`sandbox_permissions=require_escalated`。runner 只运行一次 `ssh.exe`，`shell=False`，远端
仅执行 `/usr/bin/date -u +%s.%N`；不写服务器、不重试、不清理、不自动重连。runner 返回
或提权被拒后必须先 close，再读取证据。

## 门禁、占用与验收

批准时必须确认 VPN、本机唤醒、占用尚未释放及另一主线事实；下一次新
preflight/launch 至少 20 分钟以后。批准记录完成后 4 分钟内启动。失败、断线、超时或
状态不明时停止并继续占用。

`clock_measurement.json` 只含时钟工具七个字段；真实 driver 必须接受记录并满足
`offset - ceil(round_trip) - 30 >= -300`。记录在整批期间须处于 24 小时有效期，建议在
批次启动前 17 小时内测量。本文不授权服务器动作、数据、GPU、训练或任何批次。
