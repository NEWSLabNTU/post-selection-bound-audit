# calib05 control-upload 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_RESULT_PASS_RECORDED`。

- 用户只批准 `control-upload` attempt 1；未批准 `batch-extract`。
- calib05 动作一请求 v1 SHA：`5cb969efa478960ba69902abdecab69c19087f3c98555be882dd523a72b1b089`。
- 本地 gate open/close/record-result 未请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib05' 'control-upload'
```

- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际运行并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：启动一次，exit 0；没有第二次尝试。
- runner 启动距批准记录写入 16.499 秒，满足 4 分钟门槛。
- gate close：runner 返回后先 close，再读证据；close audit SHA `832db7e648dcf533bad315ab098fc758d1f79fcd538dd11841d153b75931c2bd`，close 后 policy SHA `b347b6c699b277e3c7bc48cb90cf6c0f7a65d3876f4f3913c54b70f0757bebeb`。
- 工程验收：PASS；验收报告 SHA `4227c9f11fbebe49dccf1142cf59a3e667ead333e926cae84eceb44b8ee607bc`。
- record-result audit SHA `378ed53b82f0749800935ff09ec3255941166bea4cb62e044ab2b062cdfd9d7a`；最终 policy SHA `e67c703c2455dd2a57228f7e57279a85f353dbc111d4e62e390a2c76884aea11`。control-upload 为 `RESULT_PASS_RECORDED`；batch-extract 仍为 `NOT_STARTED`；全部授权开关为 false，`execution_forbidden=true`。
- `21:30` 只作为 plan 占位，不是另一主线的真实安排；用户确认的是下一次 preflight/launch 至少 60 分钟以后，并以本人担保维持本批占用。
- 释放通知：未发送。动作一通过后占用继续，直至 calib05 提取结束并按通用请求 v4 第 5 节作出释放判断，除非用户另有决定。
