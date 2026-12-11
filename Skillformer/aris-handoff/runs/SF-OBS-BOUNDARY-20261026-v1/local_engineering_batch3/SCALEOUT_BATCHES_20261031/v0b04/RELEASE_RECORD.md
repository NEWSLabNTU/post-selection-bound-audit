# v0b04 occupancy release record

- occupancy window：`v0b04-hold`
- 实际恢复时刻：`2026-11-03T22:45:02.5980622+08:00`（Asia/Taipei / UTC+08:00）
- 用户决定：前 18 个父日志照实登记为 `ENGINEERING_ACCEPTED`；第 19 个 `2021.07.22.17.54.22_veh-17` 登记为 `FAILED_PRESERVED`；后 6 个保持 `NOT_STARTED`。登记完成后释放 `v0b04-hold`。
- ledger 证据：V0 revision 134，SHA-256 `ce45322bb618f1d179919578a97e2f0a5c34827d9049fff7ed26c335128fb92e`，状态计数正好为 18 / 1 / 6。
- policy 证据：SHA-256 `12264f0aad5054a202730db148c00b6537e52b8f5110160d5a3a8c3ca299cf41`；目标条目全部开关 false，`execution_forbidden=true`，batch-extract 结果仍为 pending，未擅自调用不适配部分失败语义的 `record-result`。
- 从上述实际恢复时刻起，恢复另一主线的服务器批准行。
