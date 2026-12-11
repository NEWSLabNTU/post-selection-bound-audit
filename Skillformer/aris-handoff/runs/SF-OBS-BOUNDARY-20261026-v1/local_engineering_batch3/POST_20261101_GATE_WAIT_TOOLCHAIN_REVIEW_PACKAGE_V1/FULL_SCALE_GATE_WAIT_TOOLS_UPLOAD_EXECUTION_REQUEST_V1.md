# 全量 gate-wait 工具上传执行请求 v1（未批准）

状态：`NOT_APPROVABLE_UNTIL_CLAUDE_PASS_AND_LOCKED_POLICY_INIT`。

本请求只准备未来一次 `rcharv4tools03 / control-upload`。它不授权服务器连接、上传、提取、真实数据、mini、GPU、训练或真实 bundle 生成。

## 1. 固定对象

- contract：`SF-OBS-BOUNDARY-20261026-v1`；
- batch：`rcharv4tools03`；
- 新目录：`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v4_v2`；
- 旧目录 `scaleout_rchar_v4_v1` 不覆盖、不清理；
- runner v3：`b8d0f995d1d8bddf6b35889271a5e5cc1d53471887aa8bdfacbbcf581aa8f68c`；
- plan：`1055ea709292da136a8aa3db36ac7b8d1928866b276f4ce3bc65c91a46fab1fd`；
- control script：`875854d3e54d4ed1d6c0f46f143747e4d418269d57d86e80698e60e2445ad101`；
- manifest：`919cbba1cbf1d979e0c806dd2284b470651a37aeaa4e214441ac260597ba3923`。

上传 8 个文件及 SHA 以 plan/manifest 为准：公式 v4、worker v13/v12/v11、supervisor v10/v9、receipt v4/v3。runner 必须逐条核对服务器回读 SHA、mode 400、nlink 1，且 stderr 必须为空，才可进入工程验收。

## 2. 服务器第一次写入前的固定等待

脚本每 30 s 重采样，最多 1,800 s；四项硬门槛严格为：load1 `<=24.0`、MemAvailable `>=8 GiB`、I/O PSI some `<=10.0`、full `<=5.0`。阈值未放宽。

`read_pressure` 在第一次 `mkdir` 之前。持续不满足、压力文件读取失败、格式错误、远端 1,920 s timeout、本机 1,980 s timeout、SSH 断线、目标已存在或任一 SHA/mode/nlink 不符：均停止，保留证据，不重试、不清理、不改阈值。超限到 1,800 s 时，该脚本不得创建目标目录或 `.partial`。

## 3. 未来批准必须重新确认

1. Claude 对本复审包判 PASS、0 blocking；
2. 真实 policy 以本请求 SHA 初始化全锁条目，打开前全部开关仍 false；
3. 用户明确批准一次，并提供当时 policy SHA、占用窗口、VPN/唤醒状态、另一主线事实；
4. 因最长等待加传输上界超过 20 分钟，用户担保窗口应覆盖至少 40 分钟；到时不自动释放；失败/断线/状态不明继续占用，由用户决定释放；
5. 只对下一节固定 runner 命令申请 `sandbox_permissions=require_escalated`，另写执行方式记录。

## 4. 固定命令（现在不得运行）

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v3.py' 'rcharv4tools03' 'control-upload'
```

runner 返回或宿主权限被拒后，必须先 close 上锁，再读取证据。上传 PASS 也不授权 batch-extract；`rcharv4tools03` 的 plan 明确 `batch_extract_authorized=false`。

