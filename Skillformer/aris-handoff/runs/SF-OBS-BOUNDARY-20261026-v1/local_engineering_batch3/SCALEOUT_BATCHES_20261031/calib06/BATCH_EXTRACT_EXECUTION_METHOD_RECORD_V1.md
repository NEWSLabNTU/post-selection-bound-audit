# calib06 batch-extract 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_ENGINEERING_PASS_RESULT_RECORDED`。

- 用户只批准 `batch-extract` attempt 1；不覆盖重试、自动重连或其他服务器动作。
- 特定请求 v1 SHA：`9a4111afde4026b7e0b1f17f264dd169c54cc11f507dfbc1ad80dc47c183f95e`。
- 本地 gate open/close/record-result 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib06' 'batch-extract'
```

- 用户确认：动作一已工程 PASS 且占用未释放；另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接；本机在动作及验收期间保持唤醒。
- `21:30` 只是 plan 占位，不记为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际启动一次并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立界面证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试或自动重连。
- gate open audit SHA `05b4113a3e14e82b9fb55e0cac9de04d78ea518b85dd75a014e0abd1998955c8`。
- runner 返回后先 close 再读证据；close audit SHA `7552741926ad6a178342198f2275f9f330730825ec42c431f8d7613d543da9c8`，close 后 policy SHA `2cbb38c58938c3b470d5b7b21fb89d8382b1fa4fe6dd7cb98b5a302428daebd2`，全部授权开关关闭。
- 工程验收：PASS；验收报告 SHA `e4f3348639d7a3c7cb90054df04ebe51b1a91638c79ed5397825426e22c68d99`。验收没有读取排除文件内容或 `.npy`，没有运行 loader 或作科学分析。
- 本地六点重估第一次因旧五点基数保护 exit 1，未生成输出；修正本地装载逻辑后成功。公式没有改变，服务器没有再次连接。六点报告 SHA `05feeb7ab3675c715fe34fa67f3245521aa995013834efa521a2c88b37526a45`。
- record-result audit SHA `1495966d148bec315dfc60626b6027a815b44fdc4c5be00f79322155b84db824`；最终 policy SHA `0d3152b54112a6e0d5274da79e74f625b20629e868df7e72fa801cee00216512`，两个动作均为 `RESULT_PASS_RECORDED`，全部授权开关关闭，`execution_forbidden=true`。
- 用户要求登记的 Claude 动作一核对只记录已给出的边界：只读本机证据、未连接服务器、会话不是 fresh；没有独立 verdict、模型或回复 SHA 时不补造。
- 释放判断：通用请求 v4 第 5 节三项正常释放条件全部满足；最终答复发出释放通知，不建立额外服务器连接。

