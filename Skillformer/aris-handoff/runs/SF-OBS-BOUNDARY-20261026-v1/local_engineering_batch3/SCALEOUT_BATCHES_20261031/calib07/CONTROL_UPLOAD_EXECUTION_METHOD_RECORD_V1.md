# calib07 control-upload 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_RESULT_PASS_RECORDED`。

- 用户只批准 `control-upload` attempt 1；未批准 `batch-extract`。
- calib07 动作一请求 v1 SHA：`e884bdcd4e151d4b1cf601b6e6e7e5fda86db1362c79a3bf95e5d455ebcad450`。
- 本地 gate open/close 未请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib07' 'control-upload'
```

- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际运行并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：启动一次，exit 0；没有第二次尝试。
- runner 启动距批准记录写入 `12.109` 秒，满足 4 分钟门槛。
- gate close：runner 返回后先 close，再读证据；close audit SHA `1fd4e5269b2bf6da6ac61be5b46142110e813048b3747898134f4e4452858630`，close 后 policy SHA `e7f913fb77fbb253522d3d8d17479d00e5e21a611699153b82f5a007aabcf731`。
- 工程验收：PASS；验收报告 SHA `93ab19cf035e90c2d3a6547a5e19b89933236cfd7ca4849e4dbad19f43a51622`。
- record-result audit SHA `5dcad93f1022da5f87ecf90959fa0bd6fe81029b9ca4e172ec020f54c17aac8f`；最终 policy SHA `b3bc4d4965ff86bc6d6a7bf08087cbd91bf96e13581261fa97baa8404bb20571`。control-upload 为 `RESULT_PASS_RECORDED`；batch-extract 仍为 `NOT_STARTED`；calib07 全部授权开关为 false，`execution_forbidden=true`。
- `21:30` 只作为 plan 占位，不是另一主线的真实安排；用户确认的是下一次 preflight/launch 至少 60 分钟以后，并以本人担保维持本批占用。
- 用户已知 I/O PSI 只在提取开始前检查，运行中没有持续 I/O 压力门禁；本批共享磁盘保护主要依靠独占窗口。
- 释放通知：未发送。动作一通过后占用继续，直至 calib07 提取结束并按通用请求 v4 第 5 节作出释放判断，除非用户另有决定。
