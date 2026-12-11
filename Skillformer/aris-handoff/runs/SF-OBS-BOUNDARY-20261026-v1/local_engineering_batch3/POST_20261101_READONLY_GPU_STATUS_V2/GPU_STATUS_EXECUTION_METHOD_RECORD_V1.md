# 通用只读 GPU 状态 attempt 1 执行方式记录

记录日期：`2026-11-01`（Asia/Shanghai）。

## 授权与固定绑定

- request SHA：
  `55d6d2d362c20c1e1552d8e3add8237246ef5b668d4d4475039f9a7a52e47881`。
- runner SHA：
  `31b9d0fc52994fac2dc808a67a4f015c661ce5452375044266a64b87eb57ac13`。
- script SHA：
  `61cb6f5dcd485e0ad8c71ee8b609dbaf876203a6fdce73a56b113e092452326c`。
- review 161 response SHA：
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`。
- approval JSON SHA：
  `5feb1de70396a8630ba3ddcd4ca7858ffa1a2e259c5e071d4032bfce5bef99d4`。
- occupancy window：`rcharv4tools02-upload-hold`；用户担保有效且未释放。

固定请求文件没有修改；执行前和执行后 SHA 均为上述 request SHA。

## 唯一提权命令

只对请求第 3 节下列命令申请了
`sandbox_permissions=require_escalated`：

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\readonly_gpu_status_runner_v2.py'
```

- gate open 和 gate close 都在本地运行，没有提权或服务器连接。
- `require_escalated` 请求已发出：`是`。
- 宿主权限结果：`GRANTED`；依据是固定 runner 实际启动并返回。
- 是否向用户显示独立的宿主确认界面：`无法确定`。
- runner 外层退出码：`0`；输出状态为 `GPU_STATUS_READ_PASS`。
- runner 内 SSH 使用 `shell=false`，总连接数 `1`。
- 没有持久化 prefix rule、重试、清理或自动重连。

## 关闭顺序与边界

runner 返回后，在读取 GPU 输出前先执行 gate close。close 后 policy SHA 为
`c2b581871c3d50834d1c22e02e4c1f9a059eb79ff99573d1c0908b9873218f4a`，
三个授权开关均为 false，`execution_forbidden=true`。

本次只运行聚合 GPU 状态查询；没有查询进程明细、写服务器文件、启动 GPU 作业、训练、
提取或执行任何其他服务器动作。占用窗口继续保持，未作释放。
