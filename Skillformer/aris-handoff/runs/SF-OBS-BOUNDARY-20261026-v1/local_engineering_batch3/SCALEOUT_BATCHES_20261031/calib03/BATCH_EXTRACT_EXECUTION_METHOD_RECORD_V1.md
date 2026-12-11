# calib03 batch-extract 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_ENGINEERING_PASS_RESULT_RECORDED`。

- 用户只批准 `batch-extract` attempt 1；不覆盖重试、自动重连或其他服务器动作。
- 特定请求 v2 SHA：`2cb6d8cf85a60471da1d24f3f05b39541121677fcd42b7b37b11baebc63e0975`。
- HOLD_TEXT SHA：`441de51dcfbb81ff70f934629920986d8f85ce563b258b30619bcdcb1f62de4e`。
- 本地 gate open/close 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib03' 'batch-extract'
```

- 用户确认：另一主线现在没有服务器动作；占用仍由用户本人担保，另一主线没有自行确认；距下一次 preflight/launch 至少 60 分钟；VPN 已连接；本机在动作及验收期间保持唤醒。
- `21:30` 只作为 plan 占位字段，不记为另一主线真实安排；用户接受最晚开始 `20:30` 和代码截止线 `20:25`。
- 验收时记录数加排除数只与提取器网格比较，不与 `grid_points` 比较；数量不符只报告原因，不推断具体被排除点；不读取排除文件内容。
- 结束后按通用请求 v4 第 5 节判断释放；失败或状态不明则继续占用，不重试、不自动连接。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际启动一次并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试或自动重连。
- gate close：runner 返回后先 close，exit 0；close 后 policy SHA `e27652bf753895efa4ecf285992670e824cf83ea4cd013d3bdb133a1fc457b8f`，全部授权开关关闭。
- 工程验收：PASS；验收报告 SHA `a35d588390c8d9bfefc8923ab3011c5c6ceb0951a1d4de0439c777c848b95fe7`。
- record-result audit SHA `a197c3a6e62969f233e6978c0cb071c27d959470b5e8e1063a83f9cc1ebcee1b`；最终 policy SHA `a7266f34b5c88d40a36a9548c3c8ce015937007258a1187f45d71112ab23bfa9`，全部开关关闭。
- 释放判断：通用请求 v4 第 5 节三项正常释放条件全部满足；本轮最终答复发出释放通知，不建立额外服务器连接。
