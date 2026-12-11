# 首批 8 个 D0 control-upload attempt 1 执行方式记录

合同：`SF-OBS-BOUNDARY-20261026-v1`  
动作：`scaleout_batch_full_d0_batch01_runtime_v2 / control-upload / attempt 1`

## 1. 批准与时间条件

- approval JSON：`CONTROL_UPLOAD_approval.json`，SHA-256
  `c1e0468e33d9b8950d027ebdf300b9e2f1c2e019fff164ea25c3b85faf5a55d6`。
- approval JSON 写入时间：`2026-11-01T20:39:11.4610870+08:00`。
- 用户对请求 v2 时间文字的更改原文为：

> 时间条件的更改由我本人决定：另一主线原定 21:00 的状态读取已提前到约 20:30 完成，所以我取消请求 v2 中“不早于 21:05 启动”的下限和 20:55 至 21:05 的禁入段，这条批准现在就可以启动。请把这项更改原文写进 approval JSON 和报告，并写明请求 v2 文件本身未修改、其中的旧文字由这条批准取代。

- `FIRST_8_D0_FULL_BATCH_EXECUTION_REQUEST_V2.md` 没有修改，SHA-256 仍为
  `bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`；
  其中“不早于 21:05”和 `20:55–21:05` 禁入段的旧文字由上述用户批准取代。
- gate open 时间：`2026-11-01T20:39:20.519683+08:00`；SSH 步骤开始时间：
  `2026-11-01T20:39:28.792202+08:00`。从批准记录写入到 SSH 步骤开始约
  `17.331 s`，满足 4 分钟内启动且早于 `21:20`。
- 本次 SSH 在 `20:39:29.747115+08:00` 结束，没有覆盖仍有效的
  `22:25–22:35` 禁入段。

## 2. 唯一获批 runner

实际只启动一次：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'full_d0_batch01_runtime_v2' 'control-upload'
```

- 仅该 runner 命令使用 `sandbox_permissions=require_escalated`。
- 提权/宿主网络请求已发出；runner 实际启动并创建本地证据目录，因此宿主执行结果记为
  `ALLOWED`。是否向用户显示了单独确认界面：`无法确定`。
- runner SHA-256：
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。
- runner 内唯一 SSH 步骤从 `2026-11-01T12:39:28.792202+00:00` 到
  `2026-11-01T12:39:29.747115+00:00`，耗时 `0.953 s`，returncode `1`。
- SSH 使用 `shell=false`，stdin payload 为固定 `control_upload.sh` 原始字节，
  `164,365 B`；脚本 SHA-256 为
  `218ea8c9beebb991b3bc00efa737736df9bec8ae8b0a563b517334bcfbcb75c4`。
- 没有重试、清理、自动重连或额外服务器连接。

## 3. policy 开关时序

- open 前 policy SHA-256：
  `1f07d5816753927f8f15156bd3a3066a6634911d07784000898dd8cb33195c46`。
- open audit SHA-256：
  `3a859e454dd2389e83040c3c084d70d456782104a81994d84e1560334496e75c`。
- open 后 policy SHA-256：
  `9b6db76ff29b9d06d0c242b238ec66cfdd4a0a0f2d3ffb8154d7e788f83961ba`。
- open 后只打开 control-upload 所需开关；batch-extract、真实数据读取、正式提取、
  GPU、loader、模型、数值数组与科学分析仍为 false。
- runner 返回后，在读取任何运行证据前，以 `execution-started=yes` close。
- close audit SHA-256：
  `fa2fbd0741740a629c723554ba62327a2a739784a8ac2f5151be26a3e41b6525`。
- close 后 policy SHA-256：
  `d2115062d6c352be86b258d1686cc7b5630d968dfcf75db1c3b6d5c934ab7e7c`；
  所有授权开关均为 false，`execution_forbidden=true`。

## 4. 停止与占用

- control-upload 预检失败后，未创建 batch-extract approval JSON，未打开 batch-extract
  gate，也未启动 batch runner 或任何父日志 SSH。
- 没有重试、清理、自动重连或门槛放宽。
- `first8-d0-t7-coexist-hold` 继续保持，尚未释放；T7 继续运行，本记录不改变用户已确认的
  共存条件。
- 本记录不包含私钥路径，也不授权后续动作。

