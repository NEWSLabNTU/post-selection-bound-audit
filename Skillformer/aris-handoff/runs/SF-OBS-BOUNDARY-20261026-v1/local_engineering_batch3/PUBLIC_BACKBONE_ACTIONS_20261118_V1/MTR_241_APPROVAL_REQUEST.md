# 待批准 · 241 MTR 只读编译工具链探测

批准范围由 [MTR_ACTION.json](MTR_ACTION.json) 固定。动作 SHA-256 为 `103ac2a5c8531996c32f624ba154df98b88ad1d3f63c881c2f1761fb9e7f37f4`。可回复 `批准 241 MTR 103ac2a5c853`，同时确认目标为 `thsxw@10.4.42.241:22`。

## 范围

- 从本机 Windows OpenSSH 发起一次非交互 SSH。严格校验已存 241 主机公钥。脚本读取 SSH 连接报告的服务器 IP 和端口，必须为 `10.4.42.241:22` 才继续。远端 `nice -n 19`，硬时限 15 秒。本机 SSH 硬时限 20 秒。失败保留回执并停止。
- 只查看项目环境 `sf_server_cu128` 内 PyTorch 的静态 CUDA 版本声明和编译头文件，以及固定路径的 `nvcc`、GCC/G++、Ninja 的版本、编译目标和 CUDA 头文件位置。结果只写本机 `MTR_ATTEMPT1`。不导入 PyTorch，不建远端文件，不启动编译或 GPU，不访问数据、环境之外的项目任务目录和 b3 产物。成功回执仅说明工具链调查完成，实际扩展构建需单独授权。

## 确切命令

```powershell
& 'C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe' '-I' '-S' '-B' 'D:/Codex/Skillformer/aris-handoff/runs/SF-OBS-BOUNDARY-20261026-v1/local_engineering_batch3/PUBLIC_BACKBONE_ACTIONS_20261118_V1/mtr_probe.py' '103ac2a5c8531996c32f624ba154df98b88ad1d3f63c881c2f1761fb9e7f37f4'
```

执行先在 live policy 增加本动作专用许可，绑定上述完整 SHA，时效 30 分钟，限一次连接。直到收到明确批准才开锁。命令结束后立即关闭该项。此小型只读探测可与 241 主线正常驻留共存，本请求仅覆盖所列命令。 [连接执行器](mtr_probe.py) · [远端脚本](mtr_remote.sh)
