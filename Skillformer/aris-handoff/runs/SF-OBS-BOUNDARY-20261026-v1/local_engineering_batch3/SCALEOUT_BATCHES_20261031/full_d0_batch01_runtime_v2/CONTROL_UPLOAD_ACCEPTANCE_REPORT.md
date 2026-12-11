# 首批 8 个 D0 control-upload attempt 1 工程验收报告

结论：`ENGINEERING FAILED / PREFLIGHT LOAD LIMIT EXCEEDED / NO RETRY`。

本结论只覆盖获批的单次 control-upload 尝试，不是科学结论，也不授权
batch-extract 或任何其他动作。

## 1. 固定绑定

- 执行请求 v2 SHA-256：
  `bdf9997422fc1fbde8b42cdeccce22b75f1edf065a0808cb2103c3a4d73ca9d2`。
- plan SHA-256：
  `5862bade2e092c1444c7998bf1736d1de4ef25feb14d5f40eb5652ca53ab99dd`。
- runner v2 SHA-256：
  `e0a65a684c4c027233b2f57e1c2dee735a70ddc34f52fef7fbbf5f6d815d887f`。
- Claude 核对结论：`PASS`；回复 SHA-256：
  `4b25d28ceae06676f288bc1f5064816a89c2aef4c4f3bb032e1952f48df8a0fe`。
- approval JSON SHA-256：
  `c1e0468e33d9b8950d027ebdf300b9e2f1c2e019fff164ea25c3b85faf5a55d6`。
- 请求、plan 和控制文件均未修改。

## 2. 用户时间更改

用户更改原文为：

> 时间条件的更改由我本人决定：另一主线原定 21:00 的状态读取已提前到约 20:30 完成，所以我取消请求 v2 中“不早于 21:05 启动”的下限和 20:55 至 21:05 的禁入段，这条批准现在就可以启动。请把这项更改原文写进 approval JSON 和报告，并写明请求 v2 文件本身未修改、其中的旧文字由这条批准取代。

请求 v2 文件本身未修改；其旧的“不早于 21:05”和 `20:55–21:05` 禁入段由上述明确批准取代。
批准记录完成后约 `17.331 s` 开始唯一 SSH 步骤，早于 `21:20`，也没有覆盖仍有效的
`22:25–22:35` 禁入段。

## 3. runner 与传输证据

- 外层 runner exit code：`1`。
- `SUMMARY.json` SHA-256：
  `08f062575145cdb5d5ff813ed1d80eba73a3e642114b71b235f0a5cda0d2152a`。
- summary schema：`skillformer_scaleout_batch_control_summary_v1`。
- summary status：`CONTROL_UPLOAD_FAILED_PARTIAL_PRESERVED_NO_RETRY`。
- 唯一 SSH step：returncode `1`、`stream_complete=true`、
  `transport_error=null`、stderr `0 B`、stdout `87 B`。
- stdout SHA-256：
  `b29edfc9c7d6fcadf8e39c4d92e97e755680079552c05d7f9c40ed88fb525460`。
- stderr SHA-256：空文件标准 SHA
  `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`。
- `retry_performed=false`、`automatic_cleanup_performed=false`、
  `private_key_path_recorded=false`。
- SSH 起止时间：`2026-11-01T20:39:28.792202+08:00` 至
  `2026-11-01T20:39:29.747115+08:00`。

## 4. 四项预检

stdout 完整内容为：

```text
PREFLIGHT load1=27.39 mem_available_kib=28795120 io_some_avg60=0.00 io_full_avg60=0.00
```

| 门槛 | 实际值 | 判定 |
|---|---:|---|
| load1 <= 24.0 | 27.39 | **FAIL** |
| MemAvailable >= 8,388,608 KiB | 28,795,120 KiB | PASS |
| I/O PSI some avg60 <= 10.0 | 0.00 | PASS |
| I/O PSI full avg60 <= 5.0 | 0.00 | PASS |

load1 超限 `3.39`，固定脚本据此返回非零。负载来源未调查，不作推断，也未放宽门槛。

## 5. 上传边界

固定 `control_upload.sh` 第 38 行先调用 `read_pressure`；只有预检成功后，第 42 行才执行首个
`mkdir`，随后才打印 `CONTROL_UPLOAD_PREPARED` 并接收文件。本次完整 stdout 只有 PREFLIGHT 行，
没有 `CONTROL_UPLOAD_PREPARED`、`FINAL` 或 `CONTROL_UPLOAD_COMPLETE`。

因此，由已锁定脚本的控制流和本次完整输出可知，本次没有到达脚本中的目录创建或文件上传阶段。
没有为此另行连接服务器检查远端路径，故不把远端目录现状写成一次独立实测结论。
summary 状态名中的 `PARTIAL_PRESERVED` 是失败状态的通用名称；本次证据未显示产生上传 partial。

## 6. 关闭、后续动作和占用

- runner 返回后先 close，再读取证据；close 后 policy SHA-256：
  `d2115062d6c352be86b258d1686cc7b5630d968dfcf75db1c3b6d5c934ab7e7c`。
- close 后所有授权开关均为 false，`execution_forbidden=true`。
- control-upload 不登记 PASS；按用户批准，上传失败即停止。
- batch-extract 没有启动：没有其 approval JSON、gate open、runner、父日志 SSH 或账本推进。
- 因此没有逐父日志 SSH 起止时间；整批提取没有开始。
- 没有重试、清理、自动重连、额外服务器连接或门槛放宽。
- `first8-d0-t7-coexist-hold` 继续保持，尚未释放；等待用户决定。

