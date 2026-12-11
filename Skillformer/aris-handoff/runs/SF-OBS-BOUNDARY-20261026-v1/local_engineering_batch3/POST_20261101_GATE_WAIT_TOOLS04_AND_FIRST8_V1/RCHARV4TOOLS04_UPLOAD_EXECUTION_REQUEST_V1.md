# rcharv4tools04 工具上传执行请求 v1（未批准）

状态：`LOCAL_PREPARED / UNAPPROVED / PENDING_CLAUDE_REVIEW / DO_NOT_EXECUTE`。

本请求只准备未来一次 `rcharv4tools04 / control-upload`。当前没有服务器连接，也没有修改或初始化真实 policy。旧批次、失败证据和 `scaleout_rchar_v4_v1` 均保留。

## 1. 固定对象与有限差异

- contract：`SF-OBS-BOUNDARY-20261026-v1`；
- batch：`rcharv4tools04`；
- 目标目录仍为 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2`；
- runner v3 SHA-256：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- driver v13 SHA-256：`630d26c4579c48c8ddb9b6179bd125eabb2ec7d4b9bda11de2a6185e1137fad9`；
- plan SHA-256：`f270cce22b38b423342b7a2d3f7df370124df9bbf4eb790dc8ed106b616c32bf`；
- control script SHA-256：`875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`；
- manifest SHA-256：`56ba84e79a861d4b9b9eb8cb486be9c8b81f75bd6a3f3ca756e30a9879378ad8`。

`control_upload.sh` 与 rcharv4tools03 逐字节相同；8 个服务器文件、各自 SHA 和目标目录不变。相对 tools03 只改 plan/manifest 中的批次编号及 plan 绑定。上传后逐条核对 8 条 FINAL 的路径、SHA、mode `400`、nlink `1`，stderr 必须为空。

## 2. 门槛、时间和依赖

脚本在服务器首次写入前每 30 秒重采样，最多 1,800 秒。硬门槛不变：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some `<=10.0`、full `<=5.0`。远端 timeout `1,920 s`，本机 timeout `1,980 s`。持续不满足、读取/格式失败、SSH 断线、目标状态或验收不符，均停止、保留证据、不重试、不清理、不放宽；门槛未通过时不得创建服务器目录。

未来执行不得早于 `2026-11-01 23:00:00+08:00`。本上传必须在 `2026-11-01 23:20:00+08:00` 前完成并工程验收 PASS，首批控制文件上传和提取才可继续；否则首批 bundle 不启动并永久弃用，不自行改时间。

未来批准还必须给出：Claude PASS、初始化后全锁的 policy SHA、尚未释放的占用窗口、VPN/唤醒和另一主线事实。只对固定 runner 命令请求 `sandbox_permissions=require_escalated`，并写执行方式记录；返回后先 close 再读证据。

## 3. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'rcharv4tools04' 'control-upload'
```

本请求不授权首批控制上传、batch-extract、数据、GPU、训练、K、A4 或其他服务器动作。
