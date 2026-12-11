# 可重复使用的服务器时钟测量请求：T8 共存 v2（草案；未批准）

状态：`LOCAL_PREPARED / CLAUDE_REREVIEW_PENDING / NOT_APPROVED / NO_POLICY_ENTRY_INITIALIZED`。

本草案替代同目录 v1 草案用于未来审批；v1 原样保留。它不修改已经生成但尚未初始化的
`scaleout_clock_remeasure_20261102a`，也不授权任何服务器动作。

## 固定 T8 共存证据

- 作业名：`T8`；
- 用户原文文件 `USER_T8_COEXISTENCE_DECISION.md`，SHA-256
  `cc26f2b66d0a7343d34a85b10e7d63d5b9ff1f0a4886b90b22477850848c4269`；
- 另一主线回复副本 `REPLY_SKILLFORMER_DURING_T8.md`，SHA-256
  `4dc50e13b6bb3fca2ec121140a76d041a921e1fa1525dc8a7b56efda4321697f`；
- 审计用决定 JSON `T8_COEXISTENCE_DECISION_V1.json`，SHA-256
  `7d2a41b15444397e08a16d88d9bda30cb6cb1ac23eae54bf29536de260e51f67`。

当 `other_mainline_server_action_running_user_confirmed=true` 时，批准 JSON 必须逐项写入
`coexistence_other_mainline_job_name=T8`、上述用户原文 SHA 和上述回复 SHA。gate 在打开前、
runner 在 SSH 边界前，均重新读取并哈希两个固定证据文件，三项任一不符即拒绝。当
running=false 时，这三个共存字段必须全部为 JSON `null`。旧 T7 专用版本保留但不再用于
本链。

## 固定工具和短记录根

- gate v6：`update_scaleout_clock_gate_v6.py`，SHA-256
  `4ce42d5132412ef33199a8abf58b622ca69b06d1f62d7ad97a5e4803cd0828eb`；
- runner v7：`scaleout_clock_runner_v7.py`，SHA-256
  `6040f3c119a2f187b6b41ab50823053892c21ec0bf9978106a9e5427a1d6202b`；
- 共存校验模块 v2：`generic_coexistence_evidence_v2.py`，SHA-256
  `e1b6eb6358cef6c454729be5ad428a4aefb761a000aac4df870ba8ed48e0d215`；
- 记录根：`aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/CLOCK_GENERIC_V1/`；
- 条目名仍是 `scaleout_clock_remeasure_<id>`，`<id>` 为 1–9 个小写字母、数字或下划线。

未来唯一 runner 命令语义为：

```text
C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_clock_runner_v7.py <ENTRY> <ABSOLUTE_RECORD_ROOT> clock-measure
```

只可对该 runner 命令单独申请 `sandbox_permissions=require_escalated`。runner 仍只启动一次
`ssh.exe`、`shell=False`；远端只执行 `/usr/bin/date -u +%s.%N`，不写服务器、不重试、
不清理、不自动重连。runner 返回或提权被拒后须先 close，再读证据。

原 VPN、本机唤醒、用户占用担保、至少 20 分钟窗口、批准后 4 分钟内启动、一次性 attempt、
24 小时时钟有效期和 `offset - ceil(round_trip) - 30 >= -300` 均不变。SkillFormer 不在
GPU 上运行进程，不写 T8 部署目录、写域或数据根；未来实际动作须记录服务器动作起止时间。
本文不授权服务器、数据、GPU、训练或其他动作，Claude 重审 PASS 前不得初始化真实条目。
