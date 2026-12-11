# v0b04-readback-hold-v2 release record

- occupancy window：`v0b04-readback-hold-v2`
- 实际恢复时刻：`2026-11-03T23:03:11.7525650+08:00`
- runner：单次执行，returncode 0，`FAILURE_EVIDENCE_READ_PASS`
- 5个白名单文件：完整回传且远端/本地SHA一致
- policy：close完成，全部授权开关false、`execution_forbidden=true`
- 失败查因结果：直接停止触发器为rchar超限；详见工程摘要
- 结论：按用户预设条件释放，并恢复另一主线服务器批准行。

