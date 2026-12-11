# calib08 batch-extract 执行方式记录

状态：`COMPLETE_RUNNER_EXIT_0_GATE_CLOSED_ENGINEERING_PASS_RESULT_RECORDED`。

- 用户一条批准覆盖请求 v2 第 7 节两条 runner 命令各一次；control-upload 已先工程 PASS 并登记，本动作才启动。特定请求 v2 SHA：`192fa631119443c41e28a9599316744fcc2a24664f84b541a56f36645d204492`。
- 本地 gate open/close/record-result 不请求提权或网络权限。
- 只对以下 runner 命令请求 `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v1.py' 'calib08' 'batch-extract'
```

- 用户确认：另一主线当时没有服务器动作；下一次 preflight/launch 至少在 60 分钟以后；本批占用由用户本人担保，从 control-upload 启动到提取结束并完成释放判断，不给另一主线新的服务器批准行；VPN 已连接，本机保持唤醒。
- 用户接受最晚开始 `20:30`、driver 截止 `20:25`、时钟记录 `23:06:26` 到期；`21:30` 只是 plan 占位。worker SSH 实际于 `16:49:38.771648+08:00` 启动，GO 时距截止线 `12,889.147 s`。
- 提权请求是否发出：是，只针对上述 runner 命令。
- 宿主是否允许执行：是；命令实际启动一次并返回。
- 是否看到宿主界面确认：无法确定；工具结果没有提供独立界面证据。
- runner 是否启动及退出码：已启动一次，exit 0；没有第二次尝试、清理或自动重连。
- gate open audit SHA `e2972a87ce96fbb369c7527de9bb398369ec79820cd8816fa6106eebd8e4afe2`。
- runner 返回后先 close 再读证据；close audit SHA `14049948649a85e6f8f8de783f414ed56ec3889b78795e5efd356c6a0954c2d7`，close 后 policy SHA `31e16210a60197cf1bfb66a4c5e6773219931d27e8c267478e6ca37e63c8c6bb`，全部授权开关关闭。
- 工程验收：PASS；验收报告 SHA `e73ecbb614d581153cb7df983d5838578f84771dc9a72aa11689616acc4831b4`。验收没有打开排除文件内容或 `.npy`，没有运行 loader、过滤器、K、A4、模型或 GPU 查询，也没有作科学分析。
- record-result audit SHA `d7aae1b9a97be41538ead9fe8de96e13d59b81e5d5c9df4caba0b65714791bf5`；最终 policy SHA `72163d2f23743f6790c757c9e9dfb0fa74858d41407d7b2645d6d854331b03aa`，两个动作均为 `RESULT_PASS_RECORDED`，全部授权开关关闭，`execution_forbidden=true`。
- 释放判断：通用请求 v4 第 5 节三项正常释放条件全部满足；本轮最终答复发出释放通知，不建立额外服务器连接。实际恢复另一主线批准行的时刻，以用户后续说明为准。

