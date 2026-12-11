# calib03 动作一：control-upload 确切执行请求 v2

状态：`CONFIRMATIONS_RECORDED_APPROVAL_PENDING_DO_NOT_EXECUTE`。本文件只记录条件并准备审批，不授予服务器连接或写入权限。v1 原样保留。

## 1. 用户已确认、但尚未批准的事实

用户原话已逐字写入 `HOLD_TEXT.txt`，SHA-256：
`441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`。

> 我确认：另一主线现在没有服务器任务。这次占用由我本人担保，另一主线没有自己确认，请如实记入 HOLD_TEXT。在你通知释放之前，我不给另一主线任何服务器批准行，到时间也不算释放。它下一次 preflight 或 launch 至少在 60 分钟以后。这些只是确认，还不是批准。先按我上一条的要求改好 v2 请求并发来新 SHA，我再批准动作一。

如实披露：占用由用户本人担保，另一主线没有自行确认；这不同于通用请求 v4 第 2 节所写的“另一主线明确确认”。用户已明确要求按本事实记录。当前 60 分钟窗口强于 control-upload 的最低 20 分钟要求，但本段确认不是执行批准。

## 2. 固定绑定

- batch：`calib03`；D0 父日志 `2021.09.30.20.55.20_veh-44`。
- plan：`74ee017554b719508c48466428454ce7af33fda2c71ecfcb8d4240ec86a7dc73`。
- control-upload 脚本：`cfd4b0f94c12a14b0fef27f896c1b973f4e495bb96a012f73c930adb08bdd2b2`。
- manifest：`d2c78f6e22918dba914b50a4a85d7212048598e0a59adc8a2b4bdebc87043296`。
- runner v1：`8ef4cc3ac1dc127a236ea346d0335b6d29fd6e153fab027584bfc9f404d87226`。
- driver v11：`49ea0bb4c962fb7adddb65622d07b545a3faa2fd8bcd91891900bbd6faf3d32d`。
- gate v8：`febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`。
- 通用执行请求 v4：`6afd0ce54bedf2817dc53f34df371c0b1ade6b84bd4224cd800024dbb075e56d`；cross-family 复审 131 回复：`3474a7030d6a40af4c0f84085091cddadc09f9b23bca6b23ec8b7008c832b9d3`。
- 当前 policy：`bb6e53edf1e262522c1a3a5641bb49493b3aeea03563b423a75a8e06ec2b2610`；`scaleout_batch_calib03.execution_forbidden=true`，授权开关全为 false。

## 3. 动作范围和资源预检

只把 3 个固定 SHA 的控制 JSON 写入：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/requests/calib03/2021.09.30.20.55.20_veh-44/`

本动作不打开 nuPlan DB、地图、数组或标签；不访问 `data/h5`、`runtime`；不用 GPU；不安装；只写本科研线目录。预检固定检查 load1、MemAvailable、IO PSI some/full avg60：load1 ≤ 24、MemAvailable ≥ 8 GiB、some ≤ 10.0、full ≤ 5.0。远端脚本上限 60 秒，本机 SSH 上限 120 秒。

目标已存在、符号链接、SHA 回读不符、预检不通过或任何步骤失败时停止，不重试、不清理。

## 4. 动作一批准必须绑定的条件

用户下一条明确批准须同时绑定本 v2 请求及其 SHA，并确认：

1. 第 1 节的当前状态与个人担保仍然有效；若状态改变，先停下更新。
2. 接受 plan 已固定的时间：最晚开始 `2026-11-01 20:30:00`，下一主线边界 `21:30:00`，代码截止线 `20:25:00`；超过截止线不执行。第 1 节的“至少 60 分钟”本身不等于已经确认 `21:30:00`，因此须在批准动作一时明确接受这一 plan 时间。
3. 时钟记录 SHA `5f711ef40d3d561151bcfcd441e4659d005130f23fc69560ed729d05fdaa9bb9` 于今晚 `23:06:26` 过期；本动作启动时仍有效。
4. VPN 已连接，本机在动作完成和验收前保持唤醒。

按照通用请求 v4，批准/确认后 4 分钟内启动 runner；超过 4 分钟、状态变化或窗口不足时必须重新确认。批准只覆盖动作一的一次尝试，不覆盖 batch-extract、重试、时钟重测或其他服务器动作。

## 5. 确切服务器命令

本地 gate open/close 不提权；只对以下一条 runner 命令请求 `sandbox_permissions=require_escalated`，理由为“仅用于用户已批准的 calib03 control-upload”：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib03' 'control-upload'
```

runner 返回后，无论结果如何，先用 gate v8 close 重新上锁，再读证据。宿主网络/提权被拒、SSH 断线或任何失败均保留证据并停止，不绕过、不重试。

## 6. 验收和释放

按通用请求 v4 核对 runner exit、SUMMARY、逐文件回读 SHA、目标路径、mode 400、单硬链接及单次尝试记录；runner exit 0 不自动等于 PASS。全部通过并记录后才登记动作一工程 PASS。

释放严格按 v4 第 5 节：每条 SSH 都须有正常结束证据。正常结束并满足条件时才通知用户释放；状态不明时占用继续，不自动查询服务器。动作二仍须另行批准和重新确认其当时的 60 分钟窗口。
