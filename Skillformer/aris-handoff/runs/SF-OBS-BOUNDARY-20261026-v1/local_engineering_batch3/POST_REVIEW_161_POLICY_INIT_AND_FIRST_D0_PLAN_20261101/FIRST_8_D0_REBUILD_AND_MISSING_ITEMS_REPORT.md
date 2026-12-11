# 首批 8 个 D0 本地计划重建与缺项

合同：`SF-OBS-BOUNDARY-20261026-v1`  
状态：`PREPARED_LOCAL_ONLY_NOT_EXECUTABLE / NO SERVER ACTION AUTHORIZED`

## 1. 固定输入与执行边界

- `batch_sources_v2.json` SHA-256：
  `ac452c8913720d10a3ba168b4200e4f6666ba6cc9d2ec7bfbc6f7ff7aa3955cc`
- 当前最新 D0 ledger：`ledger_revision_000008.json`
- D0 ledger SHA-256：
  `b894caf4a47a36676eb0302b42b9717fa65d81689713b600425450022e0aad24`
- 计划生成器 `prepare_first_full_batch_plan_v1.py` SHA-256：
  `e1c8eaa32114948401b34cdc68feb4df80bc0bf2325c882b0102f953f05530fc`
- 使用解释器：
  `C:\Users\12254\AppData\Local\Programs\Python\Python39\python.exe -I -B`
- 生成时刻：`2026-11-01T09:57:25.9948956Z`；退出码 0。

只读取已保存的本地 JSON/CSV/报告和 ledger；没有连接服务器、读取 DB/地图/mini/数组、
运行 GPU 或修改 ledger。

## 2. 生成结果

- 计划 spec SHA-256：
  `1366d1af306b16ee20b7f25b08757487588afef4691ae4fbdc797ef034ae3c36`
- validation SHA-256：
  `a89948404d6393a40cf7a226e950f9da0bf43204125e49da3a240e8438f3becb`
- estimate SHA-256：
  `a2f0f484e76fb9f7a211e526b05e0049d3eb9293b44b1e849b2fdbf5402a50c9`

validator 结果：`PREPARED_LOCAL_ONLY_NOT_EXECUTABLE`；`server_action_authorized=false`；
`ledger_mutated=false`。ledger revision 8 为 4 个 `ENGINEERING_ACCEPTED`、170 个
`NOT_STARTED`、0 个 `RUNNING`、0 个 `FAILED_PRESERVED`。

拟议首批 `full_d0_batch01_proposed` 的 8 个父日志（四城各 2 个）为：

1. `2021.05.14.16.27.17_veh-35`（Las Vegas）
2. `2021.05.17.16.59.41_veh-30`（Las Vegas）
3. `2021.08.18.18.46.28_veh-40`（Boston）
4. `2021.08.18.19.08.11_veh-40`（Boston）
5. `2021.08.23.14.02.02_veh-42`（Pittsburgh）
6. `2021.09.13.21.07.09_veh-45`（Pittsburgh）
7. `2021.09.24.06.28.45_veh-51`（Singapore）
8. `2021.09.28.08.23.59_veh-50`（Singapore）

规划值合计（不是安全保证或运行授权）：

- 预计物理读：`5,808,724,062 B`（约 5.41 GiB）；
- 预计 rchar：`9,763,185,905 B`（约 9.09 GiB）；
- 预计输出：`231,604,288 B`（约 220.88 MiB）；
- 预计 active wall time：`1,142 s`（19 分 02 秒）；
- 预计峰值 RSS：`1,400,000 KiB`；
- 按每父日志 `1800 s gate + 1080 s parent` 的极端串行上界：`23,040 s`
  （6 小时 24 分）。

历史首个 D0 `2021.05.14.00.01.18_veh-30` 保持
`DEFERRED_PENDING_IMPORT`。calib04 `2021.09.13.13.20.43_veh-45` 保持
`DEFERRED_LOCKED`，没有被排进首批，也没有因本轮初始化而解锁。

## 3. 真正执行首批前仍缺的条件

1. **新工具尚未上传。** `scaleout_batch_rcharv4tools` 只是完全上锁的 policy 绑定；仍需
   用户单独批准上传，并完成回读 SHA/mode/nlink/文件集合的工程验收。
2. **新鲜时钟记录。** 现有时钟证据在 `2026-11-01 23:06:26+08:00` 过期；若实际批次
   在此后启动，必须先按单独批准重测。当前没有时钟重测授权。
3. **历史首个 D0 正式导入。** 当前只有本地 JSON readiness；仍缺服务器 metadata-only
   receipt-v2 动作和之后的本地 ledger 转换，两者均需相应的新授权。导入会改变权威 D0
   ledger head，因此完成后必须基于新 head 再生成计划；当前计划继续把它 deferred，绝不
   重复调度。
4. **真实 runtime bundle 与批次请求。** 当前三个输出只是 ledger 计划/估算/验证，不是
   driver 可执行 bundle。须在工具上传验收、新时钟和当时最新 ledger 就绪后，生成并固定
   8 个父日志的 request/control policy/worker request/runtime plan 及全部 SHA。
5. **真实批次 policy 和逐字批准。** 还没有为 `full_d0_batch01_proposed` 初始化或打开任何
   执行条目。未来批准文本必须列明 8 个父日志、预计物理读 `5,808,724,062 B`、预计 active
   耗时 `1,142 s` 及 6 小时 24 分极端上界，并重新确认另一主线占用窗口。批次提取要求
   下一次 preflight/launch 至少在 60 分钟以后；睡前整夜占用不自动到期。
6. **运行后的首次全量抽查。** 第一个全量批次完成或异常后仍需按用户决定做跨模型证据
   核对；这不是启动授权，也不能以本次工具 PASS 代替。
7. **可选 GPU 汇总不是前置门槛。** 如用户需要，只能在已批准且尚未释放的上传占用窗口
   内另行批准；它不随上传自动执行，也不证明 GPU 空闲。

若在真正生成/执行前 ledger、工具、请求或时钟任一固定输入发生变化，必须停止使用本地
计划并重新生成、重新绑定。calib04 在用户另行决定前继续锁定。
