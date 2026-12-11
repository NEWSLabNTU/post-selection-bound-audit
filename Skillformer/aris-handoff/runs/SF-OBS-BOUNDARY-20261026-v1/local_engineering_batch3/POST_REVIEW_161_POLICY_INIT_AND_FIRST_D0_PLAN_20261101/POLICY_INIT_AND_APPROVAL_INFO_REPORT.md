# 复审 161 后的 policy 初始化与批准信息

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`LOCAL PREPARATION COMPLETE / BOTH ENTRIES FULLY LOCKED / NO SERVER ACTION AUTHORIZED`

## 1. 复审绑定

- Claude cross-family 重审 161：`PASS`，0 blocking；会话不是 fresh。
- canonical response SHA-256：
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`。
- review request SHA-256：
  `b62a4071e5be669833d40d70eca430aac2b15d51ba3b435fb60afce49532effb`。
- trace：
  `.aris/traces/experiment-bridge/2026-10-27_run02/161-full-scale-tools-rchar-v4-repair-v3-claude-cross-model-rereview.*`。

该 PASS 只关闭本地工具复审阻塞，不授权上传、服务器连接、GPU 查询、真实批次或实验。

## 2. 真实 policy 初始化结果

初始化前 policy SHA-256：
`37e9e7c99edff9321555ea5ee2282829d68b52ccb7da7e1eb20fde7a1f4ae5d6`。

按固定 gate 依次新增：

1. `scaleout_batch_rcharv4tools`
   - init JSON SHA：`cc629e471b7c1bd6dcb704b35a64f9b70cf68c8347ec57620cf7489e05d4af72`
   - gate audit SHA：`42b7ec048643f24995a2c75b0399c8905aae548fd75585d8bec1557c5fa937f3`
   - 写入后 policy SHA：`d94bdd035140d57d48287119265c31fb77f5f0fb9bf11e5c4f264b1327d62681`
   - 57 个原有条目相等；新增条目的授权开关全为 false，
     `execution_forbidden=true`，`active_action=null`。
2. `readonly_gpu_status_v2`
   - init JSON SHA：`38a086b40764defc797c1224b087f13c5f52c71ba9cedc0e3c4a8e2f2459bf72`
   - gate audit SHA：`6cd77c9f333390738f6d78ce3b5d02a718ac1a9d468e4562bb144a4ec2af5be3`
   - 写入后 policy SHA：`ae922865474185f7a76a984f481ec7ae1f072eb30ec6f149ef32827a6ce471af`
   - 58 个非目标条目相等；新增条目的授权开关全为 false，
     `execution_forbidden=true`，`active_action=null`，`attempts_started=0`。

两个 audit 都写明 `server_connection_performed=false`。本轮没有连接服务器。

## 3. rchar-v4 工具上传批准所需固定信息

- 请求：`FULL_SCALE_RCHAR_V4_TOOLS_UPLOAD_EXECUTION_REQUEST_V2.md`
- 请求 SHA-256：
  `cebbf994718fe31fc21c03b7070a17f8a7d291affaa5655f3f50724b5b04d0ba`
- policy 条目：`scaleout_batch_rcharv4tools`
- runner SHA-256：
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`
- upload-only plan SHA-256：
  `a0320113c4e863f590ea3ad0d4a140936e0cc00533c0a6fb85c8b43e09f9de41`
- upload manifest SHA-256：
  `f8bf004b5ef5bf391e9bef7b9457d71a68448303c7d1f33285c8c06ff1428f3c`
- gate SHA-256：
  `febc3bd389309b985c5ae2b2811de5186733d2dcf0fa3c8755963a9cf94bd9a6`
- Claude PASS response SHA-256：
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`

未来经用户单独逐字批准后，唯一 runner 命令为：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'rcharv4tools' 'control-upload'
```

只有这条 runner 命令可请求 `sandbox_permissions=require_escalated`；gate open/close 不
提权。上传失败或证据不符即停止，不重试、不清理。`plan.json` 是 upload-only 绑定，
`batch-extract` 不在这次批准范围内。

## 4. 同一占用窗口中的独立 GPU 批准信息

固定请求 `READONLY_GPU_STATUS_EXECUTION_REQUEST_V1.md` 的 SHA-256 为：
`55d6d2d362c20c1e1552d8e3add8237246ef5b668d4d4475039f9a7a52e47881`。

本轮操作前后该 SHA 完全相同；没有修改状态行，也没有另存新版。复审 161 的 SHA **只可
写入未来的 approval JSON**，不得写进请求文件。

- policy 条目：`readonly_gpu_status_v2`
- runner SHA-256：
  `31b9d0fc52994fac2dc808a67a4f015c661ce5452375044266a64b87eb57ac13`
- script SHA-256：
  `61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c`
- gate SHA-256：
  `444b351d4835d9d9277a1d17b6115c2813d9251fe4af5ac9bf7d55583d337041`

未来经用户单独逐字批准后，唯一 runner 命令为：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\readonly_gpu_status_runner_v2.py'
```

## 5. 两个动作共同和各自需要的占用事实

批准文本必须重新确认：

1. 另一主线当前没有服务器动作；其下一次 preflight/launch 至少在 20 分钟以后。
2. 占用由用户本人担保；从上传启动前开始，直到全部获批动作结束并作出释放判断，用户
   不给另一主线新的服务器批准行；时间到不自动释放。
3. 失败、断线或状态不明时停止并继续占用，不重试、不清理、不自动连接；是否释放由用户
   决定。
4. VPN 已连接，本机在动作及验收期间保持唤醒。

GPU 查询必须与上传处于**同一个仍有效且尚未释放的占用窗口**，但仍需单独批准。GPU
approval JSON 还必须有非空 `occupancy_window_id`、hold=true、released=false、
`attempt_number=1`，并绑定本请求、runner、script 和复审 161 的完整 SHA，
`review_status=PASS`。上传 PASS 不自动批准 GPU；若上传后已释放占用，GPU 不能再运行。

本报告本身不构成任何执行批准。
