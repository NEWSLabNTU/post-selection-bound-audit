# calib07 动作一：control-upload 确切执行请求 v1

状态：`UNAPPROVED_DO_NOT_EXECUTE`。本文件只准备请求，不授予服务器连接或写入权限。

## 1. 固定绑定

- batch：`calib07`；V0 父日志 `2021.06.12.11.48.53_veh-35`。
- plan：`6625b32d9bcb1fef7cac562a04940379e43a7162591d2210bd96352d7ffa8432`。
- control-upload 脚本：`2da2032741d64bd7f0fa645226985b842473a3d36b76842b776d03ff688f513d`。
- manifest：`493b217bd74c4f4e386b4333a95cac8e579bdf3493e8ddb41db743044adee25d`。
- runner v1：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226`。
- driver v11：`49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d`。
- gate v8：`febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- 通用执行请求 v4：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d`；cross-family 复审 131 回复：`3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。
- 本地资源风险报告：`3546f31654b8977f7e0a8593991a296563a4c18a43a42e6d2468818488233c90`。
- 当前全锁 policy：`c20fe99e135040813fde9b0c0d0c746a8a9e561ad35412e4067a20f146e7af36`。

## 2. 动作范围

只把 3 个已固定 SHA 的控制 JSON 写入：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib07/2021.06.12.11.48.53_veh-35/`

本动作不打开任何 nuPlan DB、地图、数组或标签；不访问 `data/h5`、`runtime`；不用 GPU；不安装。只写本科研线目录。目标已存在、符号链接、SHA 回读不符、预检不通过或任何步骤失败时停止，不重试、不清理。

## 3. 用户批准前必须逐项确认

1. 另一主线当前没有服务器动作。占用由用户本人担保、另一主线自行确认或其他来源，必须按**本次批准时的事实**逐字记录，不能沿用任何旧批次。
2. 从本次占用开始到 calib07 提取结束并按通用请求 v4 第 5 节作出释放判断，用户不给另一主线新的服务器批准行；时间到了不自动释放。
3. 距离另一主线下一次 preflight/launch 至少 60 分钟。该下限用于覆盖最坏 48 分钟闸门加父任务窗口和时钟余量。
4. 批准记录完成后必须在 4 分钟内启动下面的 runner；超过 4 分钟不得启动，须重新取得用户确认和批准。
5. 接受本地保守计划：最晚开始 `2026-11-01 20:30:00`，驱动截止线 `20:25:00`。plan 中的 `21:30:00` 只是构建所需占位，不代表另一主线的真实安排。
6. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26` 过期；本动作启动时仍有效。
7. VPN 已连接，本机在动作完成和后续验收期间保持唤醒。

批准只覆盖动作一的一次尝试，不覆盖 batch-extract、重试、时钟重测或其他服务器动作。

## 4. 确切命令

本地 gate open/close 不提权；只对以下一条 runner 命令请求 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 calib07 control-upload”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib07' 'control-upload'
```

runner 返回后，无论成功与否，先用 gate v8 close 重新上锁，再读证据，并另写执行方式记录。宿主网络/提权被拒、SSH 断线或任何失败均保留证据并停止，不绕过、不重试。

## 5. 验收、占用和释放

按通用请求 v4 第 4 节验收；runner exit 0 不自动等于 PASS。动作一成功后**不释放占用**，占用保持到动作二提取结束并按 v4 第 5 节判断。动作一停止或失败时，也只依据 v4 第 5 节已有的连接、退出和提取证据判断，并立即告诉用户；不使用“残留查询”，不自动新增服务器动作。动作二仍须另行批准。
