# rcharv4tools02 control-upload 执行方式记录

记录日期：`2026-11-01`（Asia/Shanghai）。

## 授权与执行边界

- 用户只批准 `scaleout_batch_rcharv4tools02 / control-upload / attempt 1`。
- 只对请求第 7 节的下列 runner 命令申请了
  `sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v2.py' 'rcharv4tools02' 'control-upload'
```

- gate open 和 gate close 都在本地运行，没有提权、没有服务器连接。
- 没有为本命令申请持久化的 `prefix_rule`。
- 没有运行 batch-extract、GPU 查询、时钟重测、首个 D0 回执、全量批次、
  calib04、K、A4 或训练。

## 宿主权限与返回

- `require_escalated` 请求已发出：`是`。
- 宿主执行权限结果：`GRANTED`；依据是获批命令实际启动并返回。
- 是否向用户显示了独立的宿主确认界面：`无法确定`。
- runner 外层退出码：`0`。
- runner 标准输出：空。
- 记录中的 SSH 进程由真实 runner 以 `shell=false` 启动；没有拼接命令字符串。
- 没有重试、清理或自动重连；没有把私钥路径写入记录。

## 上锁和占用

runner 返回后，在读取执行证据前先运行 gate close。close 后 policy SHA 为
`7b38add86731b7010a10eec1a28a910bf813fcdd0d821c3b8fa789a48fb9c58b`，
全部授权开关为 false，`execution_forbidden=true`。

本记录不作释放判断。用户担保的占用继续保持，等待用户后续决定。
