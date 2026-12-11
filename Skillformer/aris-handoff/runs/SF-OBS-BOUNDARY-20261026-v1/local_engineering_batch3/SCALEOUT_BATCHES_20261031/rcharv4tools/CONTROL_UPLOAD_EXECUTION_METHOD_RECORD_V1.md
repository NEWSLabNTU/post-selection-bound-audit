# rcharv4tools control-upload attempt 1 执行方式记录

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：`scaleout_batch_rcharv4tools / control-upload / attempt 1`

## 1. 唯一获批 runner

实际只启动一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'rcharv4tools' 'control-upload'
```

- 仅该 runner 命令使用 `sandbox_permissions=require_escalated`。
- 提权/宿主网络请求已发出；runner 实际启动并创建证据目录，因此宿主批准结果记为
  `ALLOWED`。是否向用户显示了单独确认界面：`无法确定`。
- 外层 runner exit code：`1`；宿主调用墙钟约 `1.584 s`。
- runner 内部唯一 SSH 步骤从 `2026-11-01T10:02:55.899708+00:00` 到
  `2026-11-01T10:02:56.817237+00:00`，耗时约 `0.922 s`，returncode `1`。
- `shell=false`，stdin payload 为固定 `control_upload.sh` 原始字节，151,653 B。
- 没有重试、清理或自动重连；没有启动任何其他服务器动作。

## 2. policy 开关时序

- open 前 policy SHA：
  `ae922865474185f7a76a984f481ec7ae1f072eb30ec6f149ef32827a6ce471af`。
- approval JSON SHA：
  `0965e6dd02cce77040ca3d4eceaa951c9ae3835c539aeb4d4f0f901eeeb2aa9b`。
- open audit SHA：
  `194d59d7c6f91b5cc4a35e965be167a6e6138b285e82c6d84be8fac7e9149847`。
- open 后仅四个开关为 true：`control_upload_authorized`、
  `runner_action_execution_authorized`、`server_connection_authorized`、
  `server_write_authorized`；提取、真实数据、GPU、安装、loader、模型等开关保持 false。
- runner 返回后，在读取任何证据前，以 `execution-started=yes` close。
- close audit SHA：
  `e4e168f705d5ba5d6b7b5ed5f19c63356058c02eb4ba1c511cc42e39397a0e70`。
- close 后 policy SHA：
  `f6e273cd7f1a71b939cab9a1880d1f5b4ccb16bcfb88d104d9304d91cff255e3`；
  新条目所有授权开关均为 false，`execution_forbidden=true`。

## 3. 占用状态

用户担保的占用继续保持，**没有释放**。本记录不批准重试、GPU 查询、batch-extract、
时钟重测、首个 D0 导入、全量批次、calib04、K、A4 或训练。

本记录不包含私钥路径。
