# 可重复使用的服务器时钟测量请求 v1（模板；未批准）

状态：`LOCAL_PREPARED / NOT_APPROVED / NO_POLICY_ENTRY_INITIALIZED`。

本模板固定同一套 runner、gate、时钟工具、driver 公式和 SSH 行为；每次测量必须使用一个
新的 `scaleout_clock_remeasure_<id>` policy 条目和一个新的、同名的证据根目录：

```text
D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261102_D0B04_ACCEPTANCE_AND_NEXT_TOOLS_V1\REUSABLE_CLOCK_RECORDS\<entry>
```

旧条目和旧证据目录不得复用、覆盖或清理。init、open、close、record-result 均只改用户
明确指定的 policy 文件；生产使用前仍须把新条目以完全上锁状态写入真实 policy，再由用户
以包含完整 SHA、占用窗口和有效期的原文逐次批准。

## 固定动作

唯一 runner 命令语义为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v4.py <ENTRY> <ABSOLUTE_RECORD_ROOT> clock-measure
```

只对这一条 runner 命令申请 `sandbox_permissions=require_escalated`。runner 只运行一次
`ssh.exe`，`shell=False`，远端只执行 `/usr/bin/date -u +%s.%N`；不写服务器、不重试、
不清理、不自动重连。runner 返回或提权被拒后必须先 close，再读取证据。

## 门禁与占用

批准时必须确认 VPN、本机保持唤醒、占用尚未释放，以及另一主线事实。另一主线没有动作
时，共存字段必须为 null；若有已明确接受的 T7 共存，只接受 gate 中固定的用户原文和回复
SHA。下一次新 preflight/launch 至少 20 分钟以后。批准记录完成后 4 分钟内启动；失败、
断线、超时或状态不明时停止并继续占用，由用户决定是否释放。

## 验收和有效期

`clock_measurement.json` 必须仅含时钟工具的七个字段；派生公式只允许写在 `SUMMARY.json`。
真实 `formal_scaleout_driver_v13.py` 必须接受该记录，并满足：

```text
offset - ceil(round_trip) - 30 >= -300
```

计划生成和整批运行期间，测量都必须在 driver 的 24 小时有效期内；因此建议在预计批次
启动前 17 小时内测量。工程验收与独立复审 PASS 前不得 record-result PASS。本模板本身
不批准服务器、数据、GPU、训练或任何批次动作。
