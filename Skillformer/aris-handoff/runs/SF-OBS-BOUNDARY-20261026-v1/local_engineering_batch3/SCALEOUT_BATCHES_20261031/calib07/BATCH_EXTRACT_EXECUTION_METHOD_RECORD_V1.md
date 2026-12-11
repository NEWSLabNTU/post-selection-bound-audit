# calib07 batch-extract 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_ENGINEERING_PASS_RESULT_RECORDED`。

- 用户只批准 `batch-extract` attempt 1；不覆盖重试、自动重连或其他服务器动作。
- 特定请求 v1 SHA：`152b46056c2fd7007a55980db6b849df4913e7c0f3e625e0e392e146863866de`。
- 本地 gate open/close/record-result 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib07' 'batch-extract'
```

- 用户确认：动作一已工程 PASS 且占用未释放；另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接；本机在动作及验收期间保持唤醒。
- `21:30` 只是 plan 占位，不记为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际启动一次并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立界面证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试或自动重连。
- gate open audit SHA `46a446e7919f241ebe0e7e2ad929b98131db63c25b063e504dbf5a16c5556a7c`。
- runner 返回后先 close 再读证据；close audit SHA `849e7ba299ef46ca896fe4a883c0b410570c733bc74fc096334e4cd5a77a94b5`，close 后 policy SHA `e5ddbfbf37b910dbbb59f48b1f2019dc4566d1ae8ad0978c6b8061dd3fbe17e6`，全部授权开关关闭。
- 工程验收：PASS；验收报告 SHA `d0057f3d63fe664034b4340ed41b6185104534176761b512c236bbc3fb813716`。验收没有读取排除文件内容或 `.npy`，没有运行 loader 或作科学分析。
- 七点 rchar 重估一次成功；固定公式没有改变，服务器没有再次连接。七点报告 SHA `74cb6e3d8a60b720f577daf1e8d085b0bbca75f1d126ce792d1c1b75d5dbc410`。
- record-result audit SHA `0dda198a06fca409b1774db1091370ae580ca9f7ea486410c745514d323214c2`；最终 policy SHA `d4b1ae0c359bfe38ba17d04c639a5ae466799b39c64cb0104a6f91a48be6c81d`，两个动作均为 `RESULT_PASS_RECORDED`，全部授权开关关闭，`execution_forbidden=true`。
- 用户要求登记的 Claude 动作一核对只记录已给出的边界：只读本机证据、未连接服务器、会话不是 fresh；没有独立 verdict、模型或回复 SHA 时不补造。动作一上传耗时 2.390 秒、门禁 I/O PSI some/full 均为 0.42，比前几批高，来源未查。
- 释放判断：通用请求 v4 第 5 节三项正常释放条件全部满足；最终答复发出释放通知，不建立额外服务器连接。是否实际恢复另一主线批准行，以用户后续说明为准。
