# 可重复使用的服务器时钟测量请求 v3（通用共存草案；未批准）

状态：`LOCAL_PREPARED / NOT_REVIEWED / NOT_APPROVED / NO_POLICY_ENTRY_INITIALIZED`。

这是后续时钟实例的草案，不替代、修改或初始化已经由
`prepare_reusable_clock_instance_v2.py` 生成的
`scaleout_clock_remeasure_20261102a`。每次未来测量仍须创建一个新条目和新记录目录。

## 固定工具

- gate：`update_scaleout_clock_gate_v5.py`，SHA-256
  `21cf4cfd08024ef903d71360a65b8589d8983beda264a5e805cafdb8a0c25b2c`；
- runner：`scaleout_clock_runner_v6.py`，SHA-256
  `d1169459b03982564e94b794f98558351afe3c2f4fd5dd4452e10941ef48d817`；
- 固定记录根：本目录的 `REUSABLE_CLOCK_RECORDS_GENERIC_V1/<entry>`；
- 条目名仍为 `scaleout_clock_remeasure_<id>`，`<id>` 为 1–9 个小写字母、数字或下划线。

未来唯一 runner 命令语义为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v6.py <ENTRY> <ABSOLUTE_RECORD_ROOT> clock-measure
```

只可对这条 runner 命令单独申请 `sandbox_permissions=require_escalated`。runner 仍只启动
一次 `ssh.exe`、`shell=False`，远端只执行 `/usr/bin/date -u +%s.%N`；不写服务器、
不重试、不清理、不自动重连。runner 返回或提权被拒后，须先 close 再读取证据。

## 通用共存批准

批准必须遵守同目录 `GENERIC_COEXISTENCE_DECISION_FORMAT_V1.md`。另一主线有作业正在运行
时，批准绑定一个固定 SHA 的共存决定文件，并逐字重复其中的作业名、用户决定原文和另一
主线回复 SHA；三项任一不一致均拒绝。另一主线没有作业运行时，五个共存字段必须全部为
JSON `null`。这不改变 VPN、本机唤醒、占用未释放、下一次新动作至少 20 分钟等原门槛。

`clock_measurement.json` 仍只含时钟工具七个字段；真实 driver 必须接受记录并满足
`offset - ceil(round_trip) - 30 >= -300`。记录在整批运行期间须处于 24 小时有效期。
本文不授权服务器动作、数据、GPU、训练或批次，也不得在复审 PASS 前初始化真实条目。
