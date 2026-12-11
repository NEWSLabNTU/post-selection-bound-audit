# rchar-v5 远端工具上传本地准备报告 v1

## 结论

本地准备完成，状态为 `CLAUDE_REVIEW_PENDING / SERVER_NOT_AUTHORIZED`。未连接服务器、未修改真实 `execution_policy.json`、未初始化真实条目。

目标目录固定为：

`/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v1`

上传脚本要求该目录事先不存在；若已存在立即失败。首次服务器写入前沿用四项硬门槛并最多等待 1,800 秒。上传后对 12 个文件逐个核对 SHA-256、mode 400、nlink 1，并在全部完成后将目录设为 mode 500。

## 完整依赖闭包

共 12 个文件：formula v4/v5；worker v14/v13/v12/v11；supervisor v11/v10/v9；receipt v5/v4/v3。固定路径、大小和完整 SHA 见 `plan.json` 与 `control_upload_manifest.json`。

- plan SHA-256: `6f706a1a5d0117e489848de79df630ac33e102f6cc66e411d999ee389b7836e8`
- control script SHA-256: `4026681ef402853d44f6a831973abd4903cbcea5b7e4a15db89e71c49aa65390`
- control script bytes: `173517`（低于 runner v5 的 1 MiB 上传上限）
- manifest SHA-256: `57737be5497db23105b6fb813e767fef76ab7fc96e9aedc1f77819740f0e15f1`

## 共存证据

上传请求走 `running=true`，包内逐字节保存 WK V2 决定和同目录回复原件：

- decision SHA-256: `b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58`
- reply SHA-256: `37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d`

实际执行仍需用户在批准时确认 WK/另一主线的当前状态、hold、quiet window、VPN 和本机唤醒；本地准备没有替用户作这些事实确认。

## 真实入口本地边界测试

`test_rcharv5tools01_policy_to_ssh_boundary_v1.py` 使用真实 gate v10、runner v5、真实上传控制文件与真实 policy 的副本，完成 init → open → runner → close。唯一替换的是最终 `ssh.exe` 的 `subprocess.Popen`；未创建进程、未连接服务器。结果：exit 0，真实 policy 前后 SHA 保持 `4f2ac26c513fbfb7a2b9172cc879002259df534cafb66468c4feeba3d9e3e33c`，policy 副本重新全锁。

## Claude 前次 PASS 的两个执行前条件

1. C1：本上传动作必须先经 Claude 核对和用户单独批准；成功后逐文件回读 SHA，才能准备使用新工具的真实批次。
2. C2：supervisor v11 的 POSIX 包装链尚未在本机 WSL 实跑（`Wsl/E_ACCESSDENIED`）。首个 V0 父日志将是首次真实 POSIX 运行；失败必须 fail-closed、不得重试。

## 固定请求

- request: `RCHARV5TOOLS01_UPLOAD_EXECUTION_REQUEST_V1.md`
- request SHA-256: `347e10d2237fa20341e27cc484484107ab603bafd244415563c9b3af1f810859`
- init draft: `RCHARV5TOOLS01_POLICY_INIT_DRAFT_V1.json`
- init draft SHA-256: `c2806e37275135fcf3248946fbc7e0d59f6ad95ecdac9b345ea401115784c61d`

本报告不是执行授权。
