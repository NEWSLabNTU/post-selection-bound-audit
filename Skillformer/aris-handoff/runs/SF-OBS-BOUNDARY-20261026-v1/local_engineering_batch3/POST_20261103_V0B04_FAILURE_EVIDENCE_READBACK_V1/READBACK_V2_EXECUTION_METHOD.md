# v0b04 failure-evidence readback v2 execution method

- 只对以下固定命令申请 `require_escalated`：

`C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\v0b04_failure_evidence_readback_runner_v2.py`

- runner SHA：`3b2298b92d22dd2b0941d0e8693bf4dd3355d14072ae5e2a7e72489351ac8093`
- request SHA：`cf8c9a82b85dd8907a1ce402ae21405a151bd2710727cdc721d9d31412ce4af5`
- approval SHA：`122de3c7a3d88fbcc1fbb0e715ee36232059cfadc0afbc8b43a25db511ce142f`
- 单次执行；不重试、不清理、不自动重连。
- runner 返回或提权被拒后先 close，再读取任何执行证据。

## 实际结果

- runner 单次执行：returncode 0，`FAILURE_EVIDENCE_READ_PASS`。
- 本机证据文件时间：约 `2026-11-03 23:02:11–23:02:12+08:00`；runner工具报告墙钟约3.14秒。
- 首次close因runner/gate记录目录名错配而拒绝；在读取证据前，同父目录原子改名完整记录目录，未读取或修改文件字节；随后原gate v2 close成功。
- 最终policy全部授权开关false、`execution_forbidden=true`。

