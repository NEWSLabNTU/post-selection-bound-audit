# calib04 动作一：control-upload 确切执行请求 v1

状态：`UNAPPROVED_DO_NOT_EXECUTE`。本文件只准备请求，不授予服务器连接或写入权限。

## 1. 固定绑定

- batch：`calib04`；D0 父日志 `2021.09.13.13.20.43_veh-45`。
- plan：`4e8feed1d6ee91655536781f6599deb41e9bdaee7c44e2ea34f2428e6bf8541c`。
- control-upload 脚本：`299d387da2963abca7b3244ee693fae037581aa2c192d184e805bd852c70fd4b`。
- manifest：`184464a4b1f6d38f10469c1fcd4c37862a25eb453d0d36d8ef03c03c644865d7`。
- runner v1：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226`。
- driver v11：`49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d`。
- gate v8：`febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- 通用执行请求 v4：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d`；cross-family 复审 131 回复：`3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。
- 当前 policy（只新增全锁的 calib04 条目）：`0c6d339d2f1b3fae2e7b89115ccb592e37e2ec0e035dfeaeda4adedfb5032ddc`。

## 2. 动作范围

只把 3 个已固定 SHA 的控制 JSON 写入：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib04/2021.09.13.13.20.43_veh-45/`

本动作不打开任何 nuPlan DB、地图、数组或标签；不访问 `data/h5`、`runtime`；不用 GPU；不安装。只写本科研线目录。目标已存在、符号链接、SHA 回读不符、预检不通过或任何步骤失败时停止，不重试、不清理。

## 3. 用户批准前必须逐项确认

1. 另一主线当前没有服务器动作；从本动作 gate 打开到执行者明确通知释放，用户不给另一主线新的服务器批准行。本次占用由谁担保、另一主线是否自行确认，须按批准时的事实写入记录，不能沿用 calib03 的旧确认。
2. 距离另一主线下一次 preflight/launch 至少 20 分钟。
3. 接受本地保守计划：最晚开始 `2026-11-01 20:30:00`，驱动截止线 `20:25:00`。`21:30:00` 只是构建 plan 所需的占位边界，不代表另一主线的真实安排；批准时仍须给出当时确认。
4. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26` 过期；本动作启动时仍有效。
5. VPN 已连接，本机在动作完成前保持唤醒。

批准只覆盖动作一的一次尝试，不覆盖 batch-extract、重试、时钟重测或其他服务器动作。

## 4. 确切服务器命令

本地 gate open/close 不提权；只对以下一条 runner 命令请求 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 calib04 control-upload”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib04' 'control-upload'
```

runner 返回后，无论成功与否，先用 gate v8 close 重新上锁，再读证据。宿主网络/提权被拒、SSH 断线或任何失败均保留证据并停止，不绕过、不重试。

## 5. 验收和释放

按通用请求 v4 核对 runner exit、SUMMARY、逐文件回读 SHA、目标路径/权限及单次尝试记录；runner exit 0 不自动等于 PASS。全部通过并完成记录后才可登记动作一工程 PASS。正常完成且残留查询满足 v4 时，是否释放还按用户在批准时给出的占用安排处理；状态不明时占用继续，先报告用户。动作二仍须另行批准。

