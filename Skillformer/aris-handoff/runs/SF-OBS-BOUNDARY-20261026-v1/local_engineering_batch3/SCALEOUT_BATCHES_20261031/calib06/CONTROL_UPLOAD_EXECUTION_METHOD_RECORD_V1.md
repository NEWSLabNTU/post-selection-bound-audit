# calib06 control-upload 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_RESULT_PASS_RECORDED`。

- 用户只批准 `control-upload` attempt 1；未批准 `batch-extract`。
- calib06 动作一请求 v1 SHA：`fcd8c5fff3f0a7dacf9d491a59af46db2a4e7f265b9ef68bf09b3a841dd8963c`。
- 本地 gate open/close/record-result 未请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib06' 'control-upload'
```

- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际运行并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立的界面显示证据。
- runner 是否启动及退出码：启动一次，exit 0；没有第二次尝试。
- runner 启动距批准记录写入 `17.902` 秒，满足 4 分钟门槛。
- gate close：runner 返回后先 close，再读证据；close audit SHA `478095557410a40052df6f954c5b023e830635985722ab5f4ebf2289e0978876`，close 后 policy SHA `3283bf23db0a0c9b97009193c3effc2997eb132a665851bfbfc06e19b096da96`。
- 工程验收：PASS；验收报告 SHA `bab42e2545935f55a75e1bd6b9b01f2228cf2b125a610be3f5733756c3bad0d8`。
- record-result audit SHA `533ae0af567e450ddde2035172128ca54e11f872f1a3320262a3f1d08879e8a9`；最终 policy SHA `f28bdf472b54f2c0fc1e5dec0b803b91ac416d8fdf67b33e5a219534cefe4e2f`。control-upload 为 `RESULT_PASS_RECORDED`；batch-extract 仍为 `NOT_STARTED`；全部授权开关为 false，`execution_forbidden=true`。
- `21:30` 只作为 plan 占位，不是另一主线的真实安排；用户确认的是下一次 preflight/launch 至少 60 分钟以后，并以本人担保维持本批占用。
- 释放通知：未发送。动作一通过后占用继续，直至 calib06 提取结束并按通用请求 v4 第 5 节作出释放判断，除非用户另有决定。
