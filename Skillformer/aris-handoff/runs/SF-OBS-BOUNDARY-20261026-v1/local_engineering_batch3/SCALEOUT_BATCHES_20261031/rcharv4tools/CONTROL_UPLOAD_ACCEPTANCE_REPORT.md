# rcharv4tools control-upload attempt 1 工程验收报告

结论：`ENGINEERING FAILED / PREFLIGHT LOAD LIMIT EXCEEDED / NO RETRY`。

本结论只覆盖获批的单次工具上传尝试，不是科学结论，也不授权后续动作。

## 1. 批准与固定绑定

- 用户批准的上传请求 v2 SHA：
  `cebbf994718fe31fc21c03b7070a17f8a7d291affaa5655f3f50724b5b04d0ba`。
- Claude 复审 161：`PASS`；回复 SHA：
  `fcb7ac97e3fa4df2f34ba58e06e36385b2ce707f5b27088792e3d6a7c00cff5a`。
- runner SHA：
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。
- approval JSON SHA：
  `0965e6dd02cce77040ca3d4eceaa951c9ae3835c539aeb4d4f0f901eeeb2aa9b`。
- 只运行一次；没有重试、清理或自动重连。

## 2. runner 与传输证据

- 外层 runner exit code：`1`。
- `SUMMARY.json` SHA：
  `3d528f96e3ea0687fc5ec09b11720a883bd865e8283c3dd7830e0d576fdf4e69`。
- summary schema：`skillformer_scaleout_batch_control_summary_v1`。
- summary status：`CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`。
- 唯一 SSH step：returncode `1`、`stream_complete=true`、
  `transport_error=null`、stderr `0 B`、stdout `87 B`。
- stdout SHA：
  `0e055d1f997b5b56b40d8f6d350c6cd06a0775685c5ba039507c55c07f053ce2`。
- stderr SHA：空文件标准 SHA
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- `retry_performed=false`、`automatic_cleanup_performed=false`、
  `private_key_path_recorded=false`。

## 3. 四项预检逐项结论

stdout 完整内容为：

```text
PREFLIGHT load1=26.49 mem_available_kib=24253572 io_some_avg60=0.00 io_full_avg60=0.00
```

| 门槛 | 实际值 | 判定 |
|---|---:|---|
| load1 ≤ 24.0 | 26.49 | **FAIL** |
| MemAvailable ≥ 8,388,608 KiB | 24,253,572 KiB | PASS |
| I/O PSI some avg60 ≤ 10.0 | 0.00 | PASS |
| I/O PSI full avg60 ≤ 5.0 | 0.00 | PASS |

load1 超限 `2.49`，因此固定脚本返回非零。负载来源没有调查，不作推断，也不放宽门槛。

## 4. 上传是否发生

固定脚本第 38 行先执行 `read_pressure`；只有它成功返回后，第 42 行才执行目标目录
`mkdir`，其后才进入七个 `receive_one`。本次 stdout 只有 PREFLIGHT 行，没有
`TOOL_UPLOAD_PREPARED`、`FINAL` 或 `CONTROL_UPLOAD_COMPLETE`；summary 的 result 为 null。

因此，依据已锁定脚本的控制流和本次完整 stdout，本次**没有到达目录创建或文件上传阶段**。
没有为此另行连接服务器检查目标路径，故不把远端目录现状写成一次独立实测结论。

## 5. 关闭与停止条件

- runner 返回后先 close，再读取上述证据。
- close 后 policy SHA：
  `f6e273cd7f1a71b939cab9a1880d1f5b4ccb16bcfb88d104d9304d91cff255e3`；
  条目全部授权开关为 false、`execution_forbidden=true`。
- 按批准与请求：本次失败不重试、不清理、不自动重连。
- 上传没有登记 PASS，新工具未安装，calib04 与全量批次继续锁定。
- 用户担保的占用继续保持，等待用户决定是否以及何时释放。
