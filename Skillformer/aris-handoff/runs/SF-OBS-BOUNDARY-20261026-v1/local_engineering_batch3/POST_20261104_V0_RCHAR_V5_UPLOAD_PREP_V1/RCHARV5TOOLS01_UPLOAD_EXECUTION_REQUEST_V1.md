# rcharv5tools01 远端工具上传请求 v1（未批准）

状态：`LOCAL_PREPARED / PENDING_CLAUDE_REVIEW / UNAPPROVED / DO_NOT_EXECUTE`。

本请求仅覆盖未来一次 `rcharv5tools01 control-upload`。目标是新目录 `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v1`；目录已存在、符号链接或任何 partial/final 冲突都立即失败，不清理、不覆盖、不重试。

## 固定绑定

- Claude 工具链 PASS：`77a43eba6c210874faa6e53aac744c07ad2c30f42c8ae1ba2eb2a9ffcf384f12`；
- gate v10：`be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b`；
- runner v5：`a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576`；
- driver v14：`9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8`；
- plan：`6f706a1a5d0117e489848de79df630ac33e102f6cc66e411d999ee389b7836e8`；
- script：`4026681ef402853d44f6a831973abd4903cbcea5b7e4a15db89e71c49aa65390`，`173,517 B`；
- manifest：`57737be5497db23105b6fb813e767fef76ab7fc96e9aedc1f77819740f0e15f1`；
- WK V2 决定副本：`b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`；
- 同目录 WK 回复原件：`37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`。

## 文件闭包和验收

共 12 个文件：formula v4/v5；worker v14/v13/v12/v11；supervisor v11/v10/v9；receipt v5/v4/v3。脚本在首次写入前等待原四项硬门槛，最多 1,800 秒；门槛未通过不创建目标目录。通过后新建目录，逐文件 `.partial` 接收、SHA 校验、mode 400、单硬链接、原子改名；最后目标目录 mode 500。stdout 必须逐条出现 12 条精确 `FINAL path sha mode=400 nlink=1`，stderr 必须为空。

执行前 approval 必须 `running=true`，五项共存证据绑定本目录 WK V2 决定及同目录回复；占用、VPN、唤醒、安静窗口和用户批准原文另由用户确认。只对下列 runner 命令申请宿主网络权限；返回后先 close 再读证据。失败、断线、超时或状态不明均保留 hold，不重试、不清理、不自动重连。

```powershell
& 'C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe' '-I' '-B' 'D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py' 'rcharv5tools01' 'control-upload'
```

## Claude 执行前条件

- C1：必须先完成本独立上传并逐文件验收，V0 bundle 才能使用 batch_sources v4。
- C2：supervisor v11 的 POSIX 包装层尚无本机 WSL 实跑；首个 V0 父日志是首次真实运行，任何失败必须 fail-closed，不自动重试。

本请求不授权 batch-extract、真实数据、GPU、训练、K、A4 或其他服务器动作。
