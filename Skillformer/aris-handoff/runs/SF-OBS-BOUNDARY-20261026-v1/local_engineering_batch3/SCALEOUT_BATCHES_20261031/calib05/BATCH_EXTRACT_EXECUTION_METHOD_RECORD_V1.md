# calib05 batch-extract 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_ENGINEERING_PASS_RESULT_RECORDED`。

- 用户只批准 `batch-extract` attempt 1；不覆盖重试、自动重连或其他服务器动作。
- 特定请求 v1 SHA：`237a4433b532982a2ec6c0b3a5a585e8659d9d807bdb241846da86613a68f986`。
- 本地 gate open/close/record-result 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib05' 'batch-extract'
```

- 用户确认：动作一已工程 PASS 且占用未释放；另一主线当时没有服务器任务；占用由用户本人担保，另一主线没有自己确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接；本机在动作及验收期间保持唤醒。
- `21:30` 只是 plan 占位，不记为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 提取后没有读取排除文件内容，没有打开 `.npy`；工程验收 PASS 后只做已固定的本地五点 rchar 重估。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际启动一次并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试或自动重连。
- gate open 成功后，本地打印校验脚本因误用 PowerShell 只读常量名 `$true` 报错；错误发生在 gate 已成功写入 audit 之后，没有执行服务器动作，也没有改动 gate 状态。open audit 已明确记录正确的六开关集合；随后只启动了上述唯一 runner。
- gate close：runner 返回后先 close，再读证据；close audit SHA `b272e435ad446bc32bf92e80a00dd574b34c87d4f0001f1e51f55d5502d69ac2`，close 后 policy SHA `44697cc6862f21a845d0b0b966c69e18dec3c40e453e9c4bbf1195d7e67de8a2`，全部授权开关关闭。
- 工程验收：PASS；验收报告 SHA `026e031cb0d105d66858b3404a4c2bbc550420bc967fe0fb5d69432656414d01`。
- record-result audit SHA `237f0cc0d4fc9295e4a6262511050e9c893ba78f3c416462cefc7d2e1be2d824`；最终 policy SHA `1be6b45ebc6125338f2e1a789a6c868c4ae621d16852cea71cfb454225209745`，全部授权开关关闭，动作二为 `RESULT_PASS_RECORDED`。
- 释放判断：通用请求 v4 第 5 节三项正常释放条件全部满足；最终答复发出释放通知，不建立额外服务器连接。
